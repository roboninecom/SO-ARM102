'use strict';

const { randomInt } = require('node:crypto');
const { readFileSync } = require('node:fs');
const { createInterface } = require('node:readline');
const { setTimeout: delay } = require('node:timers/promises');
const { parse } = require('yaml');
const { ArmCodec } = require('sts32xx-servo-driver');
const { connect, ids, identity, readOptions } = require('./servos.cjs');

const names = ['base_to_link1', 'link1_to_link2', 'link2_to_link3', 'link3_to_link4', 'link4_to_link5', 'clamp1'];

function requireValue(ok, message) {
  if (!ok) throw Error(message);
}

function integer(value, low, high, label) {
  requireValue(Number.isInteger(value) && value >= low && value <= high, 'Invalid ' + label);
  return value;
}

function loadAxes(joints, writable, extended) {
  return names.map((name, index) => {
    const cfg = joints[name];
    requireValue(cfg, 'Missing calibration for ' + name);
    const min = integer(cfg.min_count, 0, 32766, 'min_count');
    const max = integer(cfg.max_count, min + 1, 32767, 'max_count');
    const jaw = name === 'clamp1';
    const zero = integer(jaw ? cfg.closed_count : cfg.zero_count, min, max, 'zero count');
    const direction = jaw ? integer(cfg.open_count, min, max, 'open_count') - zero
                          : integer(cfg.direction, -1, 1, 'direction');
    requireValue(direction !== 0, 'Invalid calibration direction on ' + name);
    const model = integer(cfg.model_number, 0, 65535, 'model_number');
    if (cfg.homing_offset !== undefined) integer(cfg.homing_offset, -2047, 2047, 'homing_offset');
    if (writable) {
      integer(cfg.speed_counts_s, 1, 32767, 'speed_counts_s');
      if (extended) {
        ArmCodec.encodeConfig(cfg.extension); // Validate all six before any setup writes.
        requireValue(cfg.speed_counts_s <= cfg.extension.velocityLimit, 'Speed exceeds extension profile');
      }
    }
    return { id: index + 1, name, min, max, zero, model, cfg,
             scale: jaw ? 0.0415 / direction : direction * 2 * Math.PI / 4096 };
  });
}

class Follower {
  constructor(servo, axes, writable, extended) {
    Object.assign(this, { servo, axes, writable, extended });
    this.ownsTorque = false;
    this.stopping = false;
  }

  ensureConnected() {
    requireValue(!this.stopping, "ROS connection closed");
  }

  async check() {
    for (const a of this.axes) {
      const { id, cfg } = a;
      requireValue(await identity(this.servo, id) === a.model, 'Unexpected servo model on ' + a.name);
      const fields = ['configurationFlags', 'minAngleLimit', 'maxAngleLimit', 'positionScalingDivisor',
                      'positionCorrection', 'operationMode', 'torqueEnable'];
      const s = await this.servo.bus.read(id, fields, readOptions);
      requireValue(s.operationMode === 0 && s.positionScalingDivisor <= 1, 'Expected absolute position mode and unit resolution');
      if (cfg.homing_offset !== undefined)
        requireValue(s.positionCorrection === cfg.homing_offset && s.minAngleLimit === a.min && s.maxAngleLimit === a.max,
                     'LeRobot calibration differs from servo on ' + a.name);
      if (this.extended) {
        const caps = await this.servo.arm.capabilities(id, readOptions);
        requireValue(caps?.major === 9 && caps.minor === 0 && caps.tickMs === 1, 'Expected STS extension v9.0 on ' + a.name);
      }
      if (!this.writable) continue;
      requireValue(s.torqueEnable === 0, 'Disable existing torque before activation');
      requireValue(s.minAngleLimit === s.maxAngleLimit || (a.min >= s.minAngleLimit && a.max <= s.maxAngleLimit),
                   'Calibration exceeds servo limits on ' + a.name);
      const h = await this.servo.bus.read(id, ['lock', 'asyncWritePending', 'servoStatus'], readOptions);
      requireValue(h.lock === 1 && !h.asyncWritePending && !h.servoStatus, 'Expected locked EEPROM, no pending writes or alarms');
      if (!this.extended) {
        const m = await this.servo.bus.read(id, ['motionRateScale', 'minimumVelocity', 'maximumVelocity'], readOptions);
        const rate = Math.max(1, m.motionRateScale);
        const divisor = (s.configurationFlags & 4) ? 1 : rate;
        requireValue(cfg.speed_counts_s >= Math.max(divisor, m.minimumVelocity * rate) &&
                     cfg.speed_counts_s <= m.maximumVelocity * 50, 'Speed outside saved legacy limits on ' + a.name);
        a.goalVelocity = Math.floor(cfg.speed_counts_s / divisor);
      }
    }
  }

  async sample() {
    const states = [];
    for (const a of this.axes) {
      let count, velocity;
      if (this.extended) {
        const f = await this.servo.arm.feedback(a.id, readOptions);
        requireValue(!f.faults && f.ageMs <= (this.ownsTorque ? 2 : 150), 'Stale measurement or servo alarm on ' + a.name);
        if (this.ownsTorque)
          requireValue(f.fresh && f.driveEnabled && f.armed && f.outputReady && f.session === this.session &&
                       f.acceptedSequence === this.sequence, 'Unready session or rejected extension target on ' + a.name);
        count = f.measuredPositionQ8 / 256;
        velocity = f.measuredVelocityQ8PerS / 256 * a.scale;
      } else {
        const fields = this.ownsTorque ? ['torqueEnable', 'targetPosition', 'presentPosition', 'servoStatus']
                                       : ['presentPosition', 'servoStatus'];
        const s = await this.servo.bus.read(a.id, fields, readOptions);
        requireValue(!s.servoStatus, 'Servo alarm on ' + a.name);
        requireValue(!this.ownsTorque || (s.torqueEnable === 1 && s.targetPosition === a.lastTarget),
                     'Legacy torque or goal readback mismatch on ' + a.name);
        count = s.presentPosition;
        const now = performance.now();
        velocity = a.sampleTime === undefined ? 0 : (count - a.count) * a.scale * 1000 / (now - a.sampleTime);
        a.sampleTime = now;
      }
      requireValue(Number.isFinite(count) && count >= a.min - 0.5 && count <= a.max + 0.5,
                   'Feedback outside calibrated travel on ' + a.name);
      a.count = count;
      states.push([(count - a.zero) * a.scale, velocity]);
    }
    return states;
  }

  torque(enabled) {
    return this.servo.bus.syncWrite(ids.map(id => ({ id, values: { torqueEnable: Number(enabled) } })));
  }

  async release() {
    if (!this.ownsTorque) return;
    await this.torque(false);
    for (const id of ids) {
      const { torqueEnable } = await this.servo.bus.read(id, ['torqueEnable'], readOptions);
      requireValue(torqueEnable === 0, 'Torque-off unconfirmed on ID ' + id);
    }
    this.ownsTorque = false;
  }

  async activate(limits) {
    requireValue(!this.ownsTorque, 'Already active');
    await this.check();
    const states = await this.sample();
    if (!this.writable) return states;
    requireValue(Array.isArray(limits) && limits.length === ids.length, 'Missing URDF limits');
    for (const [i, a] of this.axes.entries()) {
      const [lower, upper] = limits[i];
      requireValue(Number.isFinite(lower) && Number.isFinite(upper) &&
                   states[i][0] >= lower - 1e-8 && states[i][0] <= upper + 1e-8, 'Startup position outside URDF limits on ' + a.name);
      Object.assign(a, { lower, upper, lastTarget: Math.round(a.count) });
    }
    this.sequence = 0;
    this.session = randomInt(1, 65536);
    this.ownsTorque = true; // Legacy goal writes may enable torque on some servo configurations.
    for (const a of this.axes) {
      this.ensureConnected();
      if (this.extended) {
        await this.servo.arm.configure(a.id, a.cfg.extension, readOptions);
        this.ensureConnected();
        await this.servo.arm.select(a.id, true, this.session, readOptions);
      } else {
        const hold = { targetPosition: a.lastTarget, goalPWM: 0, goalVelocity: a.goalVelocity };
        await this.servo.bus.syncWrite([{ id: a.id, values: hold }]);
        const actual = await this.servo.bus.read(a.id, Object.keys(hold), readOptions);
        requireValue(Object.keys(hold).every(k => hold[k] === actual[k]), 'Legacy hold readback mismatch');
      }
    }
    this.ensureConnected();
    await this.torque(true);
    await delay(5);
    return this.sample();
  }

  async targets(positions) {
    requireValue(this.writable && this.ownsTorque && Array.isArray(positions) &&
                 positions.length === ids.length, 'Expected six commands for an active follower');
    this.ensureConnected();
    const ticks = this.axes.map((a, i) => {
      const q = positions[i];
      requireValue(Number.isFinite(q) && q >= a.lower - 1e-8 && q <= a.upper + 1e-8, 'Command outside URDF limits on ' + a.name);
      return integer(Math.round(a.zero + q / a.scale), a.min, a.max, 'target count on ' + a.name);
    });
    if (this.axes.every((a, i) => ticks[i] === a.lastTarget)) return;
    if (this.extended) {
      this.sequence = (this.sequence + 1) & 0xffff;
      await this.servo.arm.setTargets(this.axes.map((a,i) => ({ id: a.id, target: {
        sequence: this.sequence, positionQ8: ticks[i] * 256, speedLimit: a.cfg.speed_counts_s
      } })), this.session, readOptions);
    } else {
      await this.servo.bus.syncWrite(ids.map((id,i) => ({ id, values: { targetPosition: ticks[i] } })));
    }
    this.axes.forEach((a,i) => { a.lastTarget = ticks[i]; });
  }
}

async function main() {
  const [port, access, file] = process.argv.slice(2);
  const { mode = 'legacy', joints } = parse(readFileSync(file, 'utf8'));
  requireValue(['legacy', 'extended'].includes(mode) && ['read-only', 'command'].includes(access), 'Expected legacy or extended mode and read-only or command access');
  const axes = loadAxes(joints, access === 'command', mode === 'extended');
  const servo = await connect(port);
  const arm = new Follower(servo, axes, access === 'command', mode === 'extended');
  const input = createInterface({ input: process.stdin, terminal: false });
  const stop = () => {
    arm.stopping = true;
    input.close();
    process.stdin.pause();
  };
  input.once('close', () => { arm.stopping = true; });
  input.on('error', stop);
  process.stdin.on('error', stop);
  process.on('SIGTERM', stop);
  process.on('SIGINT', stop);
  process.stdout.on('error', stop);
  try {
    for await (const line of input) {
      if (arm.stopping) break;
      const [verb] = line.split(' ', 1);
      let response = true;
      switch (verb) {
        case 'check': await arm.check(); response = await arm.sample(); break;
        case 'activate': response = await arm.activate(JSON.parse(line.slice(verb.length))); break;
        case 'sample': response = await arm.sample(); break;
        case 'targets': await arm.targets(JSON.parse(line.slice(verb.length))); break;
        case 'release': await arm.release(); break;
        default: throw Error('Unknown bridge request');
      }
      await new Promise((resolve,reject) => process.stdout.write(JSON.stringify(response) + '\n', error => error ? reject(error) : resolve()));
    }
  } catch (error) {
    console.error('STS servo bridge:', error.message);
    process.exitCode = 1;
  } finally {
    stop();
    try { await arm.release(); }
    catch (error) {
      console.error('Torque-off unconfirmed:', error.message);
      process.exitCode = 1;
    } finally { await servo.close(); }
  }
}

main().catch(error => { console.error('STS servo bridge:', error.message); process.exitCode = 1; });
