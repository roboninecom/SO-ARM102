'use strict';
const assert = require('node:assert/strict');
const { execFileSync, spawnSync } = require('node:child_process');
const { mkdtempSync, writeFileSync, existsSync, readFileSync, rmSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { test } = require('node:test');
const { parse } = require('yaml');

test('import verified STS32XX reports using measured endpoints and saved limits', t => {
  const dir = mkdtempSync(join(tmpdir(), 'so102-report-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const ids = [1, 2, 3, 4, 5, 6];
  const report = { format: 'sts-arm-calibration', version: 1, status: 'verified', stage: 'complete', ids, joints: {} };
  for (const id of ids) {
    report.joints[id] = {
      settings: { minAngleLimit: 110, maxAngleLimit: 3990, positionCorrection: -25 },
      encoderCalibration: { positionCorrection: -25, resolution: 1, reverse: id === 2 || id === 6 },
      measuredRange: { min: 100, max: 4000 }, clearanceCounts: 10,
    };
  }
  const source = join(dir, 'report.json'), output = join(dir, 'follower.yaml');
  const args = ['run', 'so_arm_102_hardware', 'import_calibration', source, output];
  writeFileSync(source, JSON.stringify(report));
  execFileSync('ros2', args);
  const { joints } = parse(readFileSync(output, 'utf8'));
  assert.equal(joints.link1_to_link2.direction, 1);
  assert.equal(joints.link1_to_link2.encoder_reverse, true);
  assert.equal(joints.link1_to_link2.homing_offset, -25);
  assert.deepEqual([joints.clamp1.closed_count, joints.clamp1.open_count], [100, 4000]);
  assert.equal(joints.clamp1.clearance_counts, 10);
  assert.ok(!('min_count' in joints.clamp1 || 'max_count' in joints.clamp1));
  assert.equal(joints.clamp1.speed_counts_s, null);
  rmSync(output);
  for (const invalidate of [
    r => { r.status = 'failed'; },
    r => { r.ids.pop(); },
    r => { r.joints[2].encoderCalibration.positionCorrection++; },
    r => { r.joints[6].settings.minAngleLimit--; },
  ]) {
    const invalid = structuredClone(report);
    invalidate(invalid);
    writeFileSync(source, JSON.stringify(invalid));
    const result = spawnSync('ros2', args, { encoding: 'utf8' });
    assert.equal(result.status, 1, result.stderr);
    assert.equal(existsSync(output), false);
  }
});
