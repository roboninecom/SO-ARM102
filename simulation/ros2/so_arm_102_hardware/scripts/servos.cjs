'use strict';

// In servo ID order: LeRobot motor, URDF joint, raw model number, encoder direction.
const motors = [
  ['shoulder_pan', 'base_to_link1', 2057, 1],
  ['shoulder_lift', 'link1_to_link2', 2825, -1],
  ['elbow_flex', 'link2_to_link3', 2825, -1],
  ['wrist_flex', 'link3_to_link4', 2057, 1],
  ['wrist_roll', 'link4_to_link5', 777, 1],
  ['gripper', 'clamp1', 777, -1],
];

const ids = motors.map((_, i) => i + 1);
const readOptions = { rejectOnAlarm: true, timeoutMs: 40, maxGap: 32 };

function requireValue(ok, message) {
  if (!ok) throw Error(message);
}

async function connect(port) {
  const { StsServo } = require('sts32xx-servo-driver');
  const servo = new StsServo({ serial: { path: port, baudRate: 1000000 } });
  try {
    const found = await servo.connect();
    if (ids.some(id => !found.ids.includes(id) || found.alarms.has(id)))
      throw Error('Expected six responding, alarm-free servo IDs (1–6)');
    return servo;
  } catch (error) {
    await servo.close();
    throw error;
  }
}

async function identity(servo, id) {
  // LeRobot identifies these STS models by the little-endian word at register 3.
  const bytes = await servo.protocol.read(id, 3, 2, readOptions);
  return bytes.readUInt16LE(0);
}

async function readLimits(servo) {
  const limits = {};
  for (const id of ids) {
    const { minAngleLimit: min, maxAngleLimit: max } =
      await servo.bus.read(id, ['minAngleLimit', 'maxAngleLimit'], readOptions);
    if (!Number.isInteger(min) || !Number.isInteger(max) || min < 0 || min >= max || max > 32767)
      throw Error(`Invalid or disabled travel limits on ID ${id}: ${min}..${max}`);
    limits[motors[id - 1][1]] = [min, max];
  }
  return limits;
}

module.exports = { requireValue, connect, ids, motors, identity, readLimits, readOptions };
