"""Test the installed offline importer with the SO-ARM 102 plugin's JSON layout."""

import json
import subprocess
import tempfile
from pathlib import Path

import yaml


def lerobot_fixture():
    names = (
        "shoulder_pan",
        "shoulder_lift",
        "elbow_flex",
        "wrist_flex",
        "wrist_roll",
        "gripper",
    )
    return {
        name: dict(
            id=i,
            drive_mode=int(i == 6),
            homing_offset=-25 if i == 2 else 0,
            range_min=200 if i == 6 else 0,
            range_max=4100 if i == 6 else 4095,
        )
        for i, name in enumerate(names, 1)
    }


def import_command(source, target):
    return ["ros2", "run", "so_arm_102_hardware", "import_calibration", str(source), str(target)]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        source, target = Path(tmp) / "arm.json", Path(tmp) / "follower.yaml"
        data = lerobot_fixture()
        source.write_text(json.dumps(data))
        command = import_command(source, target)
        subprocess.run(command, check=True)
        original = target.read_bytes()
        settings = yaml.safe_load(original)
        assert settings["mode"] == "legacy"
        joints = settings["joints"]
        # CAD zero lies on opposite sides of LeRobot mid-travel for lift and elbow.
        assert [
            joints[k]["zero_count"]
            for k in (
                "base_to_link1",
                "link1_to_link2",
                "link2_to_link3",
                "link4_to_link5",
            )
        ] == [2048, 1809, 2406, 2048]
        assert (
            joints["clamp1"]["closed_count"] == 4100
            and joints["clamp1"]["open_count"] == 200
        )
        assert subprocess.run(command, capture_output=True).returncode != 0
        assert target.read_bytes() == original
        assert all("min_count" not in a and "max_count" not in a for a in joints.values())
        target.unlink()
        for key, value in (
            ("id", 5),
            ("drive_mode", 0),
            ("range_max", 200),
            ("homing_offset", 2048),
        ):
            invalid = lerobot_fixture()
            invalid["gripper"][key] = value
            source.write_text(json.dumps(invalid))
            result = subprocess.run(command, capture_output=True, text=True)
            assert (
                result.returncode and "gripper" in result.stderr and not target.exists()
            )


if __name__ == "__main__":
    main()
