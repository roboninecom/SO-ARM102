'use strict';

const { StsServo } = require('sts32xx-servo-driver');

const ids = [1, 2, 3, 4, 5, 6];
const readOptions = { rejectOnAlarm: true, timeoutMs: 40, maxGap: 32 };

async function connect(port) {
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

module.exports = { connect, ids, identity, readOptions };
