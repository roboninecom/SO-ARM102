'use strict';

const { createHash } = require('node:crypto');
const { readdirSync, readFileSync } = require('node:fs');
const { homedir } = require('node:os');
const { join } = require('node:path');

// In servo ID order: LeRobot motor, URDF joint, raw model and count direction.
const motors = [
  ['shoulder_pan', 'base_to_link1', 2057, 1],
  ['shoulder_lift', 'link1_to_link2', 2825, -1],
  ['elbow_flex', 'link2_to_link3', 2825, -1],
  ['wrist_flex', 'link3_to_link4', 2057, 1],
  ['wrist_roll', 'link4_to_link5', 777, 1],
  ['gripper', 'clamp1', 777, -1],
];

const ids = motors.map((_, i) => i + 1);
const readOptions = { strict: true, rejectOnAlarm: true, timeoutMs: 40, maxGap: 32 };

function requireValue(ok, message) {
  if (!ok) throw Error(message);
}

// Both serial entry points disable io_uring before Node starts. With Jazzy's
// Node 18 a pending serial read can otherwise keep the port locked after close.
async function connect(port, diagnostic = false) {
  const { StsServo } = require('sts32xx-servo-driver');
  const servo = new StsServo({ serial: { path: port, baudRate: 1000000 } });
  try {
    const found = await servo.connect();
    for (const id of ids) {
      requireValue(found.ids.includes(id), 'No response from servo ' + id);
      if (found.alarms.has(id)) {
        const message = 'Servo ' + id + ' alarm: ' + found.alarms.get(id).join(', ');
        if (!diagnostic) throw Error(message);
        console.warn(message);
      }
    }
    return servo;
  } catch (error) {
    await servo.close();
    throw error;
  }
}

// Always request all IDs. Strict collection rejects even a single missing reply.
async function readAll(servo, fields, options = readOptions) {
  return (await servo.bus.readMany(ids, fields, options)).values;
}

// LeRobot identifies these STS models by the little-endian word at register 3.
function modelNumber(state) {
  return state.modelMajor | (state.reserved4 << 8);
}

const calibrationFields = ['modelMajor', 'reserved4', 'minAngleLimit', 'maxAngleLimit',
  'positionCorrection', 'configurationFlags', 'positionScalingDivisor', 'operationMode'];

function verifyCalibration(axes, data) {
  for (const { id, name, cfg } of axes) {
    const s = data.get(id);
    const mismatch = (key, actual, expected) => {
      if (actual !== expected)
        throw Error('Calibration mismatch on ' + name + ' (ID ' + id + '): ' + key +
                    ' expected ' + expected + ', got ' + actual);
    };
    mismatch('model_number', modelNumber(s), cfg.model_number);
    mismatch('homing_offset', s.positionCorrection, cfg.homing_offset);
    mismatch('encoder_reverse', Boolean(s.configurationFlags & 0x80), cfg.encoder_reverse);
    mismatch('resolution', s.positionScalingDivisor, 1);
    mismatch('operation_mode', s.operationMode, 0);
    mismatch('min_count', s.minAngleLimit, cfg.min_count);
    mismatch('max_count', s.maxAngleLimit, cfg.max_count);
  }
}

function integer(value, low, high, label) {
  requireValue(Number.isInteger(value) && value >= low && value <= high, 'Invalid ' + label);
  return value;
}

function firmwareCalibration(record, name) {
  const { settings: s, encoderCalibration: encoder, measuredRange: range, clearanceCounts } = record;
  requireValue(record.referenceCount === 2048 && s && encoder?.resolution === 1 &&
               typeof encoder.reverse === 'boolean' && encoder.positionCorrection === s.positionCorrection,
               'Invalid firmware reference or encoder settings for ' + name);
  const clearance = integer(clearanceCounts, 0, 4095, 'clearance for ' + name);
  const low = integer(range?.min, 0, 4094, 'measured minimum for ' + name);
  const high = integer(range?.max, low + 1, 4095, 'measured maximum for ' + name);
  requireValue(s.minAngleLimit === low + clearance && s.maxAngleLimit === high - clearance,
               'Inconsistent saved limits for ' + name);
  return { min: s.minAngleLimit, max: s.maxAngleLimit, low, high,
           offset: s.positionCorrection, reverse: encoder.reverse };
}

function leRobotCalibration(record, id, name) {
  // LeRobot reverses the gripper in software, independently of the encoder bit.
  requireValue(record.id === id && record.drive_mode === Number(id === 6),
               'Unexpected ID or drive_mode for ' + name);
  const { range_min: min, range_max: max, homing_offset: offset } = record;
  return { min, max, low: min, high: max, offset, reverse: false };
}

const configDir = join(process.env.XDG_CONFIG_HOME || join(homedir(), '.config'), 'so_arm_102');

function loadAxes(writable, dir = configDir) {
  let entries;
  try {
    entries = readdirSync(dir, { withFileTypes: true });
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
    entries = [];
  }
  const localMotion = entries.some(e => e.name === 'motion.json');
  requireValue(localMotion || !entries.some(e => e.name === 'motion.yaml'),
               'Convert motion.yaml to motion.json in ' + dir + ' before launching');
  const files = entries.filter(e => (e.isFile() || e.isSymbolicLink()) &&
    e.name !== 'motion.json' && /[.]json$/i.test(e.name));
  requireValue(files.length === 1,
               'Expected exactly one STS32XX or LeRobot calibration JSON in ' + dir + ', found ' + files.length);
  const file = join(dir, files[0].name);
  const report = readFileSync(file, 'utf8');
  const data = JSON.parse(report);
  const motionDir = localMotion ? dir : join(__dirname, '..', 'config');
  const text = readFileSync(join(motionDir, 'motion.json'), 'utf8');
  const hash = createHash('sha256').update(report).update(text);
  const tuning = JSON.parse(text);
  requireValue(['legacy', 'extended'].includes(tuning?.mode) && tuning.joints &&
               Object.keys(tuning.joints).length === ids.length && !('calibration' in tuning),
               'Expected mode and six joints in motion.json. Remove any calibration path.');
  const extended = tuning.mode === 'extended';
  const firmware = data?.format === 'sts-arm-calibration';
  if (firmware) {
    requireValue(data.version === 1 && data.status === 'verified' && data.stage === 'complete',
                 'Expected a verified, complete v1 firmware calibration');
    for (const list of [data.ids, data.appliedIds?.offsets, data.appliedIds?.limits]) {
      requireValue(Array.isArray(list) && list.length === ids.length && ids.every(id => list.includes(id)),
                   'Expected verified offsets and limits for IDs 1–6');
    }
  }
  const records = firmware ? data.joints : data;
  requireValue(records && Object.keys(records).length === ids.length, 'Expected six SO-ARM102 motors');
  const axes = motors.map(([key, name, model, sign], index) => {
    const id = index + 1;
    const record = records[firmware ? id : key];
    requireValue(record, 'Missing calibration for ' + key);
    const { min, max, low, high, offset, reverse } = firmware
      ? firmwareCalibration(record, key) : leRobotCalibration(record, id, key);
    integer(min, 0, 32766, 'minimum for ' + key);
    integer(max, min + 1, 32767, 'maximum for ' + key);
    integer(offset, -2047, 2047, 'homing offset for ' + key);
    // Present position is already corrected. Firmware centers at 2048, LeRobot at 2047.
    const center = firmware ? 2048 : 2047;
    requireValue(min < center && center < max, 'Travel excludes reference pose for ' + key);
    const direction = reverse ? -sign : sign;
    const jaw = name === 'clamp1';
    const zero = jaw ? (direction < 0 ? high : low) : center;
    const scale = direction * (jaw ? 0.0415 / (high - low) : 2 * Math.PI / 4096);
    const motion = tuning.joints[name];
    requireValue(motion, 'Missing motion settings for ' + name);
    const cfg = { model_number: model, homing_offset: offset, encoder_reverse: reverse,
                  min_count: min, max_count: max, speed_counts_s: motion.speed_counts_s,
                  extension: motion.extension };
    if (writable) {
      integer(cfg.speed_counts_s, 1, 32767, 'speed_counts_s for ' + name);
      if (extended) {
        require('sts32xx-servo-driver').ArmCodec.encodeConfig(cfg.extension);
        requireValue(cfg.speed_counts_s <= cfg.extension.velocityLimit, 'Speed exceeds extension profile');
      }
    }
    return { id, name, min, max, zero, scale, cfg, low: writable ? min : low, high: writable ? max : high };
  });
  return { axes, extended, file, digest: hash.digest('hex') };
}

module.exports = { requireValue, integer, connect, ids, motors, modelNumber, readAll, readOptions, calibrationFields, verifyCalibration, loadAxes };
