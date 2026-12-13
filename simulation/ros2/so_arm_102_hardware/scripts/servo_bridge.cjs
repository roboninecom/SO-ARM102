#!/usr/bin/env -S UV_USE_IO_URING=0 node
'use strict';

const { randomInt } = require('node:crypto');
const { createInterface } = require('node:readline');
const { setTimeout: delay } = require('node:timers/promises');
const { RegisterLayout, RequestTimeoutError, ServoStatusError, decodeServoStatus } = require('sts32xx-servo-driver');
const { requireValue, integer, connect, ids, calibrationFields, verifyCalibration, readAll, readOptions, loadAxes } = require('./servos.cjs');

const feedbackToleranceCounts = 10;
// A full six-servo USB burst can arrive late in the 33 ms cycle.
// Keep retries and individual v9 reads short within the 100 ms ROS deadline.
const scanOptions = { ...readOptions, timeoutMs: 28 };
const shortReadOptions = { ...readOptions, timeoutMs: 16 };

function checkAlarm(id, status) {
  if (status) throw new ServoStatusError(id, status, decodeServoStatus(status));
}

// Startup adds health and speed checks to the same six-servo position scan.
const feedbackFields = [...calibrationFields, 'torqueEnable', 'targetPosition', 'presentPosition', 'servoStatus'];
const startupFields = [...feedbackFields, 'lock', 'asyncWritePending'];
const feedbackLayout = RegisterLayout.compileRead(feedbackFields, readOptions);
const extendedStartup = RegisterLayout.compileRead(startupFields, readOptions);
const legacyStartup = RegisterLayout.compileRead(
  [...startupFields, 'motionRateScale', 'minimumVelocity', 'maximumVelocity'], readOptions);

function legacyVelocity(axis, state) {
  const rate = Math.max(1, state.motionRateScale);
  const divisor = (state.configurationFlags & 4) ? 1 : rate;
  const speed = axis.motion.speed_counts_s;
  requireValue(speed >= Math.max(divisor, state.minimumVelocity * rate) && speed <= state.maximumVelocity * 50,
               'Speed outside saved legacy limits on ' + axis.name);
  return Math.floor(speed / divisor);
}

// The firmware report already includes endstop clearance. Count play once,
// from the saved limits, even when the preview shows the full measured travel.
function checkFeedback(axis, count) {
  const low = Math.max(axis.savedMin, axis.low);
  const high = Math.min(axis.savedMax, axis.high);
  requireValue(Number.isFinite(count) && count >= low - feedbackToleranceCounts &&
               count <= high + feedbackToleranceCounts,
               `Feedback outside calibrated travel on ${axis.name}: ${count} counts, expected ${low}..${high}`);
}

function setCommandLimits(axis, [lower, upper]) {
  // Round inward so the nearest hold remains inside both limits for either sign.
  const x = axis.zero + lower / axis.scale;
  const y = axis.zero + upper / axis.scale;
  const low = Math.max(axis.savedMin, Math.ceil(Math.min(x, y) - 1e-8));
  const high = Math.min(axis.savedMax, Math.floor(Math.max(x, y) + 1e-8));
  requireValue(Number.isFinite(lower) && Number.isFinite(upper) && lower < upper && low <= high,
               'Invalid URDF travel on ' + axis.name);
  Object.assign(axis, { lower, upper, low, high });
}

class Follower {
  constructor(servo, axes, writable, extended) {
    Object.assign(this, { servo, axes, writable, extended });
    this.ownsTorque = false;
    this.stopping = false;
    servo.on('diagnostic', issue => { this.packetIssue = issue; });
  }

  ensureConnected() {
    requireValue(!this.stopping, "ROS connection closed");
  }

  async confirmAlarm(error) {
    // Diagnostic only. A clean second scan cannot restart a failed trajectory.
    try {
      await this.sample();
    } catch (next) {
      const confirmed = next instanceof ServoStatusError && next.details.id === error.details.id &&
        next.details.status === error.details.status;
      throw Error(error.message + (confirmed ? ' (confirmed)' : '. Recheck failed: ' + next.message));
    }
    throw Error(error.message + ' (clear on recheck)');
  }

  async readFeedback({ startup = false } = {}) {
    if (startup && this.extended) {
      for (const { id, name } of this.axes) {
        const caps = await this.servo.arm.capabilities(id, readOptions);
        requireValue(caps?.major === 9 && caps.minor === 0 && caps.tickMs === 1, 'Expected STS extension v9.0 on ' + name);
      }
    }
    let layout = feedbackLayout;
    if (startup && this.writable) layout = this.extended ? extendedStartup : legacyStartup;
    // Retry only reads. Never publish partial feedback or replay a write.
    for (let attempt = 1; ; ++attempt) {
      this.packetIssue = null;
      try {
        return await this.sample(attempt === 1 ? scanOptions : shortReadOptions, layout, startup);
      } catch (error) {
        if (error instanceof ServoStatusError) return this.confirmAlarm(error);
        if (!(error instanceof RequestTimeoutError)) throw error;
        if (this.packetIssue) console.warn('STS serial packet error:', this.packetIssue);
        // Strict SYNC_READ reports missing IDs before checking device alarms.
        for (const packet of error.details.responses?.values() ?? []) {
          const state = RegisterLayout.decodeRange(layout.ranges[0], packet.parameters, {});
          const status = packet.error || state.servoStatus;
          if (status) return this.confirmAlarm(new ServoStatusError(packet.id, status, decodeServoStatus(status)));
        }
        if (attempt >= 3) throw error;
        this.ensureConnected();
        console.warn('Retrying feedback:', error.message);
      }
    }
  }

  async sample(options = scanOptions, layout = feedbackLayout, startup = false) {
    const data = await readAll(this.servo, layout, options);
    verifyCalibration(this.axes, data);
    const now = performance.now();
    const elapsed = now - this.sampleTime;
    const states = [];
    const counts = [];
    for (const a of this.axes) {
      const s = data.get(a.id);
      checkAlarm(a.id, s.servoStatus);
      if (startup && this.writable) {
        requireValue(s.torqueEnable === 0, 'Disable existing torque before activation');
        requireValue(s.lock === 1 && !s.asyncWritePending, 'Expected locked EEPROM and no pending writes');
        if (!this.extended) a.goalVelocity = legacyVelocity(a, s);
      }
      if (this.ownsTorque) {
        requireValue(s.torqueEnable === 1 && (this.extended || s.targetPosition === a.lastTarget),
                     'Torque or goal readback mismatch on ' + a.name);
      }
      let count = s.presentPosition;
      let velocity;
      if (this.extended) {
        // v9 exposes session checks and the continuous turn only through individual C1 reads.
        const f = await this.servo.arm.feedback(a.id, shortReadOptions);
        checkAlarm(a.id, f.faults);
        requireValue(f.ageMs <= (this.ownsTorque ? 2 : 150), 'Stale measurement on ' + a.name);
        if (this.ownsTorque)
          requireValue(f.fresh && f.driveEnabled && f.armed && f.outputReady && f.session === this.session &&
                       f.acceptedSequence === this.sequence, 'Unready session or rejected extension target on ' + a.name);
        const continuous = f.measuredPositionQ8 / 256;
        if (!(s.configurationFlags & 0x10)) count += Math.round((continuous - count) / 4096) * 4096;
        checkFeedback(a, continuous);
        velocity = f.measuredVelocityQ8PerS / 256 * a.scale;
      } else {
        velocity = elapsed > 0 ? (count - a.count) * a.scale * 1000 / elapsed : 0;
      }
      checkFeedback(a, count);
      const measured = count;
      const { low, high } = a;
      if (count < low || count > high) {
        count = Math.min(high, Math.max(low, count));
        velocity = 0;
      }
      counts.push({ measured, count });
      states.push([(count - a.zero) * a.scale, velocity]);
    }
    this.axes.forEach((axis, i) => Object.assign(axis, counts[i]));
    this.sampleTime = now;
    return states;
  }

  torque(enabled) {
    return this.servo.bus.syncWrite(ids.map(id => ({ id, values: { torqueEnable: Number(enabled) } })));
  }

  async release() {
    if (!this.ownsTorque) return;
    await this.torque(false);
    const data = await readAll(this.servo, ['torqueEnable']);
    for (const id of ids) {
      requireValue(data.get(id).torqueEnable === 0, 'Torque-off unconfirmed on ID ' + id);
    }
    this.ownsTorque = false;
  }

  async activate(limits) {
    requireValue(!this.ownsTorque, 'Already active');
    if (!this.writable) return this.readFeedback({ startup: true });
    requireValue(Array.isArray(limits) && limits.length === ids.length, 'Missing URDF limits');
    this.axes.forEach((a, i) => setCommandLimits(a, limits[i]));
    await this.readFeedback({ startup: true });
    for (const a of this.axes) {
      // v9 captures the raw position itself and refuses arming outside its saved range.
      // Avoid enabling only part of the arm when a rejection is already known.
      if (this.extended)
        requireValue(a.measured >= a.savedMin && a.measured <= a.savedMax,
                     'v9 cannot arm outside the saved servo limits on ' + a.name);
      a.lastTarget = integer(a.count, a.low, a.high, a.name + ' hold position');
    }
    this.sequence = 0;
    this.session = randomInt(1, 65536);
    this.ownsTorque = true; // Legacy goal writes may enable torque on some servo configurations.
    if (this.extended) {
      for (const a of this.axes) {
        this.ensureConnected();
        await this.servo.arm.configure(a.id, a.motion.extension, readOptions);
        this.ensureConnected();
        await this.servo.arm.select(a.id, true, this.session, readOptions);
      }
    } else {
      // A goal can engage torque immediately. Send all bounded holds in one frame.
      const holds = this.axes.map(a => ({ id: a.id, values: {
        targetPosition: a.lastTarget, goalPWM: 0, goalVelocity: a.goalVelocity,
      } }));
      this.ensureConnected();
      await this.servo.bus.syncWrite(holds);
      await delay(5);
      this.ensureConnected();
      const fields = Object.keys(holds[0].values);
      const readback = await readAll(this.servo, fields);
      for (const { id, values } of holds) {
        const actual = readback.get(id);
        requireValue(fields.every(k => values[k] === actual[k]), 'Legacy hold readback mismatch on ID ' + id);
      }
    }
    this.ensureConnected();
    await this.torque(true);
    await delay(5);
    return this.readFeedback();
  }

  async targets(positions) {
    requireValue(this.writable && this.ownsTorque && Array.isArray(positions) &&
                 positions.length === ids.length, 'Expected six commands for an active follower');
    this.ensureConnected();
    const ticks = this.axes.map((a, i) => {
      const q = positions[i];
      requireValue(Number.isFinite(q) && q >= a.lower - 1e-8 && q <= a.upper + 1e-8, 'Command outside URDF limits on ' + a.name);
      const tick = integer(Math.round(a.zero + q / a.scale), a.savedMin, a.savedMax, 'target count on ' + a.name);
      return Math.min(a.high, Math.max(a.low, tick));
    });
    if (this.axes.every((a, i) => ticks[i] === a.lastTarget)) return;
    if (this.extended) {
      this.sequence = (this.sequence + 1) & 0xffff;
      await this.servo.arm.setTargets(this.axes.map((a,i) => ({ id: a.id, target: {
        sequence: this.sequence, positionQ8: ticks[i] * 256, speedLimit: a.motion.speed_counts_s
      } })), this.session, readOptions);
    } else {
      await this.servo.bus.syncWrite(ids.map((id,i) => ({ id, values: { targetPosition: ticks[i] } })));
    }
    this.axes.forEach((a,i) => { a.lastTarget = ticks[i]; });
  }
}

async function main() {
  const [port, access] = process.argv.slice(2);
  requireValue(port && process.argv.length === 4 && ['read-only', 'command'].includes(access), 'Expected PORT read-only|command');
  const writable = access === 'command';
  const { axes, extended, digest } = loadAxes(writable);
  const servo = await connect(port);
  const arm = new Follower(servo, axes, writable, extended);
  const input = createInterface({ input: process.stdin, terminal: false });
  const stop = () => {
    arm.stopping = true;
    input.close();
    process.stdin.pause();
  };
  input.once('close', () => { arm.stopping = true; });
  input.on('error', stop);
  process.stdin.on('error', stop);
  // An explicit stop is different from a broken socket or a failed read.
  let shutdown = false;
  const requestShutdown = () => {
    if (!arm.stopping) shutdown = true;
    stop();
  };
  process.on('SIGTERM', requestShutdown);
  process.on('SIGINT', requestShutdown);
  process.stdout.on('error', stop);
  try {
    for await (const line of input) {
      if (arm.stopping) break;
      const [verb] = line.split(' ', 1);
      let response = true;
      switch (verb) {
        case 'check':
          requireValue(line === 'check ' + digest, 'Calibration file changed during startup');
          response = { names: axes.map(a => a.name), states: await arm.readFeedback({ startup: true }) };
          break;
        case 'activate': response = await arm.activate(JSON.parse(line.slice(verb.length))); break;
        case 'sample': response = await arm.readFeedback(); break;
        case 'targets': await arm.targets(JSON.parse(line.slice(verb.length))); break;
        case 'release': await arm.release(); break;
        default: throw Error('Unknown bridge request');
      }
      await new Promise((resolve,reject) => process.stdout.write(JSON.stringify(response) + '\n', error => error ? reject(error) : resolve()));
    }
  } catch (error) {
    shutdown = false;
    console.error('STS servo bridge:', error.message);
    process.exitCode = 1;
  } finally {
    stop();
    try {
      if (shutdown) await arm.release();
      else if (arm.ownsTorque) console.warn('Control lost. Motors may still be powered and tracking their last targets.');
    } catch (error) {
      console.error('Torque-off unconfirmed:', error.message);
      process.exitCode = 1;
    } finally { await servo.close(); }
  }
}

main().catch(error => { console.error('STS servo bridge:', error.message); process.exitCode = 1; });
