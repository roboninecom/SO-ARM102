"""Six STS motors on a pseudo-terminal. Only the registers used by the follower are modeled."""

import os
import pty
import select
import struct
import threading
import time
import tty

MODELS = [2057, 2825, 2825, 2057, 777, 777]
BROADCAST = 0xFE
PING, SYNC_READ, SYNC_WRITE = 0x01, 0x82, 0x83
ARM_READ, ARM_WRITE, ARM_TARGETS = 0x90, 0x91, 0x9A


class ServoBus:
    def __init__(self, mode, scenario):
        self.master, self.slave = pty.openpty()
        tty.setraw(self.slave)
        self.port = os.ttyname(self.slave)
        self.mode, self.scenario = mode, scenario
        self.table = {}
        self.profile, self.expected_holds = {}, {}
        self.sessions = dict.fromkeys(range(1, 7), 0)
        self.sequences = self.sessions.copy()
        self.frames, self.writes, self.torque_writes = [], [], []
        self.capability_reads = []
        self.disconnected = self.reject_next = False
        self.delay_tail = self.corrupt_next = self.drop_c1 = False
        self.drop_replies = 0
        self.failure = None
        self.stop = threading.Event()
        for i, model in enumerate(MODELS, 1):
            regs = self.table[i] = bytearray(87)
            struct.pack_into("<H", regs, 3, model)
            struct.pack_into("<HH", regs, 9, 200 if i == 6 else 0, 4100 if i == 6 else 4095)
            self.set_position(i, 4100 if i == 6 else 2048)
            regs[18] = 0 if mode == "extended" and i == 2 else 0x10
            regs[30] = regs[55] = 1  # Unit encoder resolution, EEPROM locked.
            regs[82:85] = bytes((1, 1, 100))
        struct.pack_into("<H", self.table[2], 31, 0x800 | (26 if scenario == "calibration" else 25))
        if scenario == "model":
            self.table[6][3] ^= 1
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

    def sync_write(self, data):
        start, width = data[:2]
        entries = list(struct.iter_unpack(f"<B{width}s", data[2:]))
        assert sorted(i for i, _ in entries) == list(self.table), "Incomplete SYNC_WRITE"
        if start == 40:
            assert width == 1 and len(set(data[3::2])) == 1
            self.torque_writes.append(data[3])
            if data[3] and self.scenario == "partial":
                self.drop_replies = 1
        else:
            assert start == 42 and self.mode == "legacy"
            assert width == (2 if any(r[40] for r in self.table.values()) else 6)

        for i, value in entries:
            if self.reject_next and start == 42 and i == 3:
                continue
            regs = self.table[i]
            regs[start:start + width] = value
            if start == 42:
                if regs[40]:
                    regs[56:58] = regs[42:44]
            elif not regs[40]:
                self.sessions[i] = self.sequences[i] = 0
            elif self.mode == "legacy":
                assert struct.unpack_from("<H", regs, 46)[0] == 1000
                assert struct.unpack_from("<H", regs, 42)[0] == self.expected_holds.get(i, self.position(i))
            else:
                assert i in self.profile and self.sessions[i] != 0

    def extension(self, motor, op, data):
        assert self.mode == "extended", "Unexpected extension request to a factory servo"
        if op == ARM_WRITE:
            assert motor in self.table and not any(r[40] for r in self.table.values())
            if data[0] == 0xA0:
                assert len(data) == 25
                self.profile[motor] = data[1:]
            else:
                assert data[:2] == b"\xb8\x01" and len(data) == 4
                self.sessions[motor] = struct.unpack_from("<H", data, 2)[0]
            return b"\0"
        if op == ARM_READ:
            selector, length = data
            if selector == 0x90:
                self.capability_reads.append(motor)
                version = 8 if self.scenario == "version" and motor == 6 else 9
                payload = b"ARMC" + bytes((version, 0, 0, 1))
            elif selector == 0xA0:
                payload = self.profile[motor]
            else:
                assert selector == 0xC1
                payload = bytearray(32)
                flags = 0xB3 if self.table[motor][40] else 0
                count = self.position(motor)
                struct.pack_into("<HH", payload, 6, self.sessions[motor], self.sequences[motor])
                struct.pack_into("<Hii", payload, 12, flags, count * 256, 2560 if count > 4095 else 0)
                payload[26:28] = bytes((120, 25))
            assert len(payload) == length
            return b"\0" + payload

        assert op == ARM_TARGETS and motor == BROADCAST
        session = struct.unpack_from("<H", data)[0]
        targets = list(struct.iter_unpack("<BHiH", data[2:]))
        assert sorted(row[0] for row in targets) == list(self.table), "Incomplete ARM_TARGETS"
        assert len({row[1] for row in targets}) == 1, "Expected a shared sequence"
        for i, seq, q8, speed in targets:
            assert self.table[i][40] and self.sessions[i] == session and speed == 400
            if self.reject_next and i == 3:
                continue
            self.sequences[i] = seq
            self.set_position(i, round(q8 / 256))

    def respond(self, motor, data):
        body = bytes((motor, len(data) + 2, 0)) + data
        os.write(self.master, b"\xff\xff" + body + bytes((~sum(body) & 255,)))

    def sync_read(self, data):
        start, length, *ids = data
        assert ids == list(self.table)
        position = start <= 56 and start + length >= 58
        if position:
            self.frames.append(time.monotonic())
            if self.corrupt_next:
                os.write(self.master, bytes(64))
                ids = ids[1:-1]
                self.corrupt_next = False
            elif self.drop_replies:
                ids.remove(4)
                self.drop_replies -= 1
        for i in reversed(ids):
            if self.delay_tail and i == 2:
                self.delay_tail = False
                time.sleep(0.021)  # Last two replies arrive in a late USB batch.
            regs = self.table[i]
            reply = regs[start:start + length]
            if position and not regs[18] & 0x10:
                reply[57 - start] &= 0x0F  # Single-turn register, continuous v9 feedback.
            self.respond(i, reply)

    def dispatch(self, packet):
        assert packet[:2] == b"\xff\xff" and sum(packet[2:]) % 256 == 255
        motor, op, data = packet[2], packet[4], packet[5:-1]
        if op in (SYNC_WRITE, ARM_WRITE, ARM_TARGETS):
            self.writes.append(op)
        if self.disconnected:
            return
        if op in (PING, SYNC_READ, SYNC_WRITE):
            assert motor == BROADCAST
        if op == PING:
            for i in self.table:
                self.respond(i, b"")
        elif op == SYNC_READ:
            self.sync_read(data)
        elif op == SYNC_WRITE:
            self.sync_write(data)
        elif op == ARM_READ and data[0] == 0xC1 and motor == 4 and self.drop_c1:
            self.drop_c1 = False
        else:
            reply = self.extension(motor, op, data)
            if reply is not None:
                self.respond(motor, reply)

    def serve(self):
        buf = bytearray()
        try:
            while not self.stop.is_set():
                if not select.select([self.master], [], [], 0.1)[0]:
                    continue
                buf.extend(os.read(self.master, 4096))
                while len(buf) >= 4 and len(buf) >= buf[3] + 4:
                    size = buf[3] + 4
                    self.dispatch(bytes(buf[:size]))
                    del buf[:size]
        except Exception as error:
            self.failure = error
