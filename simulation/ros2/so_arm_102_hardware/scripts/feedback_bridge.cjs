'use strict';

const { createInterface } = require('node:readline');
const { StsServo } = require('sts32xx-servo-driver');

const [port, mode] = process.argv.slice(2);
const ids = [1, 2, 3, 4, 5, 6];
const options = { rejectOnAlarm: true, timeoutMs: 40, maxGap: 8 };

async function main() {
  if (!port || !['legacy', 'extended'].includes(mode)) throw Error('Expected PORT and MODE');
  const servo = new StsServo({ serial: { path: port, baudRate: 1000000 } });
  const requests = createInterface({ input: process.stdin, terminal: false });
  const lines = requests[Symbol.asyncIterator]();
  try {
    const found = await servo.connect();
    if (ids.some(id => !found.ids.includes(id) || found.alarms.has(id))) {
      throw Error('Expected six responding, alarm-free servo IDs (1–6)');
    }
    for await (const request of lines) {
      const result = [];
      if (request === 'info') {
        for (const id of ids) {
          result.push(Array.from(await servo.protocol.read(id, 3, 39, options)));
          if (mode === 'extended') {
            const caps = await servo.arm.capabilities(id, options);
            if (caps?.major !== 9 || caps.minor !== 0 || caps.tickMs !== 1)
              throw Error('Expected STS extension v9.0 on ID ' + id);
          }
        }
      } else if (request === 'sample' && mode === 'legacy') {
        for (const id of ids) {
          const { presentPosition, servoStatus } = await servo.bus.read(id, ['presentPosition', 'servoStatus'], options);
          if (servoStatus) throw Error('Servo alarm on ID ' + id);
          result.push([presentPosition, 0]);
        }
      } else if (request === 'sample' && mode === 'extended') {
        for (const id of ids) {
          const feedback = await servo.arm.feedback(id, options);
          if (feedback.faults || feedback.ageMs > 150) throw Error('Invalid feedback on ID ' + id);
          result.push([feedback.measuredPositionQ8 / 256, feedback.measuredVelocityQ8PerS / 256]);
        }
      } else {
        throw Error('Unknown feedback request');
      }
      process.stdout.write(JSON.stringify(result) + '\n');
    }
  } finally {
    requests.close();
    await servo.close();
  }
}
main().catch(error => { console.error('STS feedback bridge:', error.message); process.exitCode = 1; });
