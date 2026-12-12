"""Test the installed offline importer with the SO-ARM 102 plugin's JSON layout."""

import json
import math
import subprocess
import tempfile
from pathlib import Path
from runpy import run_path
from xml.etree import ElementTree

import yaml
from ament_index_python.packages import get_package_share_path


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


def check_limits(target, settings):
    launch = get_package_share_path("so_arm_102_hardware") / "launch/follower.launch.py"
    description = run_path(str(launch))["follower_description"]
    axes = settings["joints"]
    assert all("min_count" not in a and "max_count" not in a for a in axes.values())
    servo_limits = {name: [0, 4095] for name in axes}
    servo_limits["link3_to_link4"] = [850, 3211]
    servo_limits["link1_to_link2"] = [10, 4085]
    servo_limits["clamp1"] = [210, 4090]
    axes["link3_to_link4"].update(zero_count=2042)
    axes["link1_to_link2"].update(clearance_counts=10)
    axes["clamp1"].update(clearance_counts=10)
    for axis in axes.values():
        axis["speed_counts_s"] = 100
    target.write_text(yaml.safe_dump(settings))

    def limits(command):
        args = dict(port="unused", calibration=str(target), command=command)
        xml, moveit = description(args, None if command == "true" else servo_limits)
        assert (moveit is not None) == (command == "interactive")
        robot = ElementTree.fromstring(xml)
        assert bool(robot.findall(".//command_interface")) == (command != "false")
        if moveit:
            assert moveit.robot_description["robot_description"] == xml
            for name, step in (("clamp1", 0.0415 / 3900), ("clamp2", 0.0415 / 3900),
                               ("base_to_link1", math.tau / 4096)):
                limit = robot.find(f"./joint[@name='{name}']/limit")
                assert math.isclose(float(limit.get("velocity")), 100 * step)
        for name in ("link1_1", "link3_1"):
            link = robot.find(f"./link[@name='{name}']")
            assert len(link.findall("collision")) == 1
            for tag in ("origin", "geometry/mesh"):
                assert link.find(f"collision/{tag}").attrib == link.find(f"visual/{tag}").attrib
        assert robot.find("./link[@name='link2_1']/collision/geometry/box") is not None
        return {
            joint.get("name"): tuple(float(joint.find("limit").get(k)) for k in ("lower", "upper"))
            for joint in robot.findall("./joint")
            if joint.find("limit") is not None
        }

    view = limits("false")
    powered = limits("true")
    interactive = limits("interactive")
    step = math.tau / 4096
    assert interactive["link3_to_link4"] == powered["link3_to_link4"]
    assert interactive["link1_to_link2"][1] == min(powered["link1_to_link2"][1], (1809 - 10) * step)
    jaw_step = 0.0415 / 3900
    assert interactive["clamp1"] == (10 * jaw_step, 3890 * jaw_step)
    assert interactive["clamp2"] == (-3890 * jaw_step, -10 * jaw_step)
    assert view["link3_to_link4"] == (-1192 * step, 1169 * step)
    assert view["link1_to_link2"] == ((1809 - 4095) * step, 1809 * step)
    assert view["clamp1"] == powered["clamp1"] == (0, 0.0415)
    assert view["clamp2"] == powered["clamp2"]
    for angle, degrees in zip(powered["link3_to_link4"], (-99, 97)):
        assert math.isclose(angle, math.radians(degrees))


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
        check_limits(target, settings)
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
