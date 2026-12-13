"""Six STS motors on a pseudo-terminal, with injectable bus and motor faults."""

import os
import pty
import select
import struct
import threading
import time
import tty

# SO-ARM 102 model IDs. The test uses synthetic limits, offsets and gains.
MODELS = [2057, 2825, 2825, 2057, 777, 777]


class ServoBus:
    def __init__(self, mode, scenario):
        self.master, self.slave = pty.openpty()
        tty.setraw(self.slave)
        self.port = os.ttyname(self.slave)
        self.mode = mode
        self.scenario = scenario
        self.table = {}
        self.profile = {}
        self.sessions = dict.fromkeys(range(1, 7), 0)
        self.sequences = dict(self.sessions)
        self.frames = []
        self.writes = []
        self.expected_holds = {}
        self.disconnected = False
        self.drop_replies = 0
        self.delay_tail = False
        self.corrupt_next = False
        self.drop_after_enable = False
        self.drop_c1 = False
        self.torque_writes = []
        self.reject_next = False
        self.failure = None
        self.stop = threading.Event()
        for i, model in enumerate(MODELS, 1):
            regs = self.table[i] = bytearray(87)
            struct.pack_into("<H", regs, 3, model)
            struct.pack_into(
                "<HH", regs, 9, 200 if i == 6 else 0, 4100 if i == 6 else 4095
            )
            self.set_position(i, 4100 if i == 6 else 2048)
            if i == 2:
                struct.pack_into(
                    "<H",
                    regs,
                    31,
                    0x800 | (26 if scenario == "calibration" else 25),
                )
            regs[18] = 0 if mode == "extended" and i == 2 else 0x10
            regs[30] = 1  # Calibrated encoders have unit position resolution.
            regs[55] = 1
            regs[82:85] = bytes((1, 1, 100))
            if scenario == "model" and i == 6:
                regs[3] ^= 1
        self.thread = threading.Thread(target=self.serve, daemon=True)
        self.thread.start()

    def position(self, motor):
        return struct.unpack_from("<H", self.table[motor], 56)[0]

    def set_position(self, motor, count):
        struct.pack_into("<H", self.table[motor], 56, count)

    def close(self):
        self.stop.set()
        self.thread.join(2)
        os.close(self.master)
        os.close(self.slave)
        if self.failure:
            raise self.failure

    def process(self, motor, op, data):
        assert op != 2, "Expected synchronized register reads"
        if op != 0x90:
            self.writes.append(op)
        if op == 0x83:
            start, width = data[:2]
            assert motor == 0xFE and start in (40, 42)
            if start == 40:
                assert width == 1 and len(set(data[3::2])) == 1
                self.torque_writes.append(data[3])
                if data[3] and self.drop_after_enable:
                    self.drop_replies = 1
                    self.drop_after_enable = False
            else:
                assert self.mode == "legacy"
                assert width == (2 if any(r[40] for r in self.table.values()) else 6)
            assert len(data) == 2 + len(self.table) * (width + 1)
            assert set(data[2::width + 1]) == set(self.table), "Incomplete SYNC_WRITE"
            for offset in range(2, len(data), width + 1):
                i = data[offset]
                if self.reject_next and start == 42 and i == 3:
                    continue
                regs = self.table[i]
                regs[start : start + width] = data[offset + 1 : offset + 1 + width]
                if start == 42 and regs[40]:
                    regs[56:58] = regs[42:44]
                if start == 40 and regs[40]:
                    if self.mode == "legacy":
                        assert struct.unpack_from("<H", regs, 46)[0] == 1000
                        present = self.position(i)
                        assert struct.unpack_from("<H", regs, 42)[0] == self.expected_holds.get(i, present)
                    else:
                        assert i in self.profile and self.sessions[i] != 0
                if start == 40 and not regs[40]:
                    self.sessions[i] = self.sequences[i] = 0
            return
        if self.mode == "legacy":
            raise AssertionError("Unexpected extension request to a factory servo")
        if op == 0x91:
            assert motor in self.table and not any(r[40] for r in self.table.values())
            assert data[0] in (0xA0, 0xB8), "Only v9 setup may use individual writes"
            if data[0] == 0xA0:
                assert len(data) == 25
                self.profile[motor] = data[1:]
            else:
                assert data[1] == 1 and len(data) == 4
                self.sessions[motor] = struct.unpack_from("<H", data, 2)[0]
            return b"\0"
        if op == 0x90:
            selector, length = data
            if selector == 0x90:
                payload = b"ARMC\x09\x00\x00\x01"
            elif selector == 0xA0:
                payload = self.profile[motor]
            elif selector == 0xC1:
                payload = bytearray(32)
                struct.pack_into(
                    "<HH", payload, 6, self.sessions[motor], self.sequences[motor]
                )
                struct.pack_into(
                    "<Hi",
                    payload,
                    12,
                    0xB3 if self.table[motor][40] else 0,
                    self.position(motor) * 256,
                )
                if self.position(motor) > 4095:
                    struct.pack_into("<i", payload, 18, 2560)
                payload[26:28] = bytes((120, 25))
            else:
                raise AssertionError(selector)
            if self.scenario == "version" and selector == 0x90 and motor == 6:
                payload = b"ARMC\x08\x00\x00\x01"
            assert len(payload) == length
            return b"\0" + payload
        assert op == 0x9A and motor == 0xFE
        targets = list(struct.iter_unpack("<BHiH", data[2:]))
        assert sorted(row[0] for row in targets) == list(self.table), "Incomplete ARM_TARGETS"
        assert len({row[1] for row in targets}) == 1, "Expected a shared sequence"
        for i, seq, q8, speed in targets:
            assert (
                self.table[i][40]
                and self.sessions[i] == struct.unpack_from("<H", data)[0]
                and speed > 0
            )
            if self.reject_next and i == 3:
                continue
            self.sequences[i] = seq
            self.set_position(i, round(q8 / 256))

    def serve(self):
        buf = bytearray()
        try:
            while not self.stop.is_set():
                if not select.select([self.master], [], [], 0.1)[0]:
                    continue
                buf.extend(os.read(self.master, 4096))
                while len(buf) >= 4 and len(buf) >= buf[3] + 4:
                    size = buf[3] + 4
                    packet = bytes(buf[:size])
                    del buf[:size]
                    assert packet[:2] == b"\xff\xff" and sum(packet[2:]) % 256 == 255
                    if self.disconnected:
                        continue
                    prefix = b""
                    motor = packet[2]
                    op, params = packet[4], packet[5:-1]
                    if motor == 254 and op == 1:
                        responses = [(i, b"") for i in self.table]
                    elif motor == 254 and op == 0x82:
                        start, length, *ids = params
                        assert ids == list(self.table)
                        if start <= 56 < start + length:
                            self.frames.append(time.monotonic())
                            if self.corrupt_next:
                                # Replay a malformed prefix followed by valid replies from IDs 2–5.
                                prefix = bytes(64)
                                ids = ids[1:-1]
                                self.corrupt_next = False
                            elif self.drop_replies:
                                ids.remove(4)
                                self.drop_replies -= 1
                        responses = []
                        for i in reversed(ids):
                            data = self.table[i][start:start + length]
                            if start <= 56 and start + length >= 58 and not self.table[i][18] & 0x10:
                                data[57 - start] &= 0x0F  # Single-turn register, continuous v9 feedback.
                            responses.append((i, data))
                    elif op == 0x90 and params[0] == 0xC1 and motor == 4 and self.drop_c1:
                        self.drop_c1 = False
                        continue
                    else:
                        result = self.process(motor, op, params)
                        responses = [(motor, result)] if motor != 254 else []
                    for motor, result in responses:
                        if self.delay_tail and op == 0x82 and motor == 2:
                            # The adapter can deliver the last two packets in a late USB batch.
                            self.delay_tail = False
                            time.sleep(0.021)
                        body = bytes((motor, len(result) + 2, 0)) + result
                        os.write(
                            self.master, prefix + b"\xff\xff" + body + bytes((~sum(body) & 255,))
                        )
                        prefix = b""
        except Exception as error:
            self.failure = error
