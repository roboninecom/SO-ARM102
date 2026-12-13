'use strict';

const assert = require('node:assert/strict');
const { mkdtempSync, readFileSync, writeFileSync, rmSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { test } = require('node:test');
const { loadAxes, motors, ids } = require('../scripts/servos.cjs');

function calibration(t, data, name = 'my arm.json') {
  const dir = mkdtempSync(join(tmpdir(), 'so102-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const file = join(dir, name);
  writeFileSync(file, JSON.stringify(data));
  return dir;
}

function firmware() {
  const joints = {};
  for (const id of ids) {
    joints[id] = {
      referenceCount: 2048,
      settings: { minAngleLimit: 110, maxAngleLimit: 3990, positionCorrection: -25 },
      encoderCalibration: { positionCorrection: -25, resolution: 1, reverse: id === 2 || id === 6 },
      measuredRange: { min: 100, max: 4000 }, clearanceCounts: 10,
    };
  }
  return { format: 'sts-arm-calibration', version: 1, status: 'verified', stage: 'complete',
           ids, appliedIds: { offsets: ids, limits: ids }, joints };
}

test('firmware JSON uses corrected counts, hardware direction and measured jaw endpoints', t => {
  const dir = calibration(t, firmware());
  const { axes, extended } = loadAxes(false, dir);
  assert.equal(extended, false);
  assert.deepEqual(axes.slice(0, 5).map(a => a.zero), Array(5).fill(2048));
  assert.deepEqual(axes.map(a => Math.sign(a.scale)), [1, 1, -1, 1, 1, 1]);
  assert.equal(axes[1].cfg.homing_offset, -25);
  assert.equal(axes[1].cfg.encoder_reverse, true);
  assert.equal(axes[5].zero, 100);
  assert.equal(axes[5].scale, 0.0415 / 3900);
  for (const a of axes) assert.deepEqual([a.low, a.high], [100, 4000]);
  for (const a of loadAxes(true, dir).axes) assert.deepEqual([a.low, a.high], [110, 3990]);
});

test('missing, partial and inconsistent calibrations fail closed', t => {
  for (const invalidate of [
    r => { r.status = 'failed'; },
    r => { r.stage = 'offsets'; },
    r => { r.ids = [1, 2, 3, 4, 5, 5]; },
    r => { r.appliedIds.limits = [1, 2, 3, 4, 5]; },
    r => { delete r.joints[1]; },
    r => { r.joints[2].referenceCount = 0; },
    r => { r.joints[2].encoderCalibration.positionCorrection++; },
    r => { r.joints[3].encoderCalibration.resolution = 2; },
    r => { r.joints[6].settings.minAngleLimit--; },
  ]) {
    const report = firmware();
    invalidate(report);
    const dir = calibration(t, report);
    for (const writable of [false, true]) assert.throws(() => loadAxes(writable, dir));
  }
});

test('LeRobot uses its own center and software gripper reversal', t => {
  const data = Object.fromEntries(motors.map(([name], i) => [name, {
    id: i + 1, drive_mode: Number(i === 5), homing_offset: -25, range_min: 200, range_max: 4100,
  }]));
  const { axes } = loadAxes(true, calibration(t, data));
  assert.deepEqual(axes.slice(0, 5).map(a => a.zero), Array(5).fill(2047));
  assert.deepEqual(axes.map(a => Math.sign(a.scale)), [1, -1, -1, 1, 1, -1]);
  assert.equal(axes[5].zero, 4100);
  assert.equal(axes[5].cfg.encoder_reverse, false);
  for (const bad of [{ id: 5 }, { drive_mode: 0 }, { range_max: 200 }, { range_min: 2050 }, { homing_offset: 2048 }]) {
    const dir = calibration(t, { ...data, gripper: { ...data.gripper, ...bad } });
    assert.throws(() => loadAxes(true, dir), /gripper/);
  }
});

test('exclude motion.json and reject missing or ambiguous calibration files', t => {
  const defaults = JSON.parse(readFileSync(join(__dirname, '../config/motion.json'), 'utf8'));
  const dir = calibration(t, defaults, 'motion.json');
  assert.throws(() => loadAxes(false, join(dir, 'missing')), /found 0/);
  assert.throws(() => loadAxes(true, dir), /found 0/);
  const file = join(dir, 'test arm.JSON');
  writeFileSync(file, JSON.stringify(firmware()));
  assert.equal(loadAxes(true, dir).file, file);
  writeFileSync(join(dir, 'second.json'), JSON.stringify(firmware()));
  for (const writable of [false, true]) assert.throws(() => loadAxes(writable, dir), /found 2/);
});

test('a legacy motion.yaml cannot silently revert to package defaults', t => {
  const dir = calibration(t, firmware());
  writeFileSync(join(dir, 'motion.yaml'), 'mode: extended');
  assert.throws(() => loadAxes(true, dir), /Convert motion.yaml to motion.json/);
});

test('local motion.json replaces package defaults and is covered by the startup digest', t => {
  const dir = calibration(t, firmware());
  const { file, digest, axes } = loadAxes(true, dir);
  assert.ok(axes.every(a => a.cfg.speed_counts_s === 1000));
  const joints = Object.fromEntries(motors.map(([, name]) => [name, { speed_counts_s: 75 }]));
  const tuning = join(dir, 'motion.json');
  writeFileSync(tuning, JSON.stringify({ mode: 'legacy', joints }));
  const tuned = loadAxes(true, dir);
  assert.ok(tuned.axes.every(a => a.cfg.speed_counts_s === 75));
  assert.notEqual(tuned.digest, digest);
  writeFileSync(tuning, '{}');
  assert.throws(() => loadAxes(true, dir), /motion.json/);
  writeFileSync(tuning, JSON.stringify({ mode: 'legacy', joints }));
  writeFileSync(file, JSON.stringify(firmware()) + '\n');
  assert.notEqual(loadAxes(true, dir).digest, tuned.digest);
  writeFileSync(tuning, JSON.stringify({ mode: 'legacy', joints, calibration: 'old.json' }));
  assert.throws(() => loadAxes(true, dir), /motion.json/);
});
