#!/usr/bin/env python3
"""Convert the SO-ARM 102 LeRobot follower calibration to ROS driver settings."""

import argparse
import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from ament_index_python.packages import get_package_share_directory

# In motor ID order. Signs map increasing encoder counts to the CAD joint axes
# using the same convention as simulation/mjcf/build_mjcf.py.
MOTORS = (
    ("shoulder_pan", "base_to_link1", 2057, 1),
    ("shoulder_lift", "link1_to_link2", 2825, -1),
    ("elbow_flex", "link2_to_link3", 2825, -1),
    ("wrist_flex", "link3_to_link4", 2057, 1),
    ("wrist_roll", "link4_to_link5", 777, 1),
    ("gripper", "clamp1", 777, -1),
)


def convert(data, urdf):
    if not isinstance(data, dict) or set(data) != {motor[0] for motor in MOTORS}:
        raise ValueError(
            "Expected all six named motors from a so_arm102_follower calibration"
        )
    joints = {}
    for motor_id, (name, joint_name, model, direction) in enumerate(MOTORS, 1):
        motor = data[name]
        fields = ("id", "drive_mode", "homing_offset", "range_min", "range_max")
        if not isinstance(motor, dict) or any(
            type(motor.get(k)) is not int for k in fields
        ):
            raise ValueError(
                f"{name}: expected integer calibration fields {', '.join(fields)}"
            )
        gripper = name == "gripper"
        if motor["id"] != motor_id or motor["drive_mode"] != int(gripper):
            raise ValueError(
                f"{name}: unexpected ID or drive_mode for an SO-ARM 102 follower"
            )
        low, high = motor["range_min"], motor["range_max"]
        if not 0 <= low < high <= 32767 or abs(motor["homing_offset"]) > 2047:
            raise ValueError(f"{name}: invalid range or homing offset")
        axis = {
            "model_number": model,
            "homing_offset": motor["homing_offset"],
            "min_count": low,
            "max_count": high,
            "speed_counts_s": None,
        }
        if gripper:
            axis.update(closed_count=high, open_count=low)
        else:
            # LeRobot zero is mid-travel. Wrist roll is homed at the CAD pose.
            limit = urdf.find(f"./joint[@name='{joint_name}']/limit")
            mid_angle = (
                float(limit.attrib["lower"]) + float(limit.attrib["upper"])
            ) / 2
            zero = (low + high) / 2
            if name != "wrist_roll":
                zero -= direction * mid_angle * 4096 / math.tau
            if not low <= round(zero) <= high:
                raise ValueError(f"{name}: recorded travel does not cover URDF zero")
            axis.update(zero_count=round(zero), direction=direction)
        joints[joint_name] = axis
    return {"mode": "legacy", "joints": joints}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="LeRobot follower calibration JSON")
    parser.add_argument("output", type=Path, help="new ROS driver YAML file")
    args = parser.parse_args()
    description = Path(get_package_share_directory("so_arm_102_description"))
    try:
        urdf = ET.parse(description / "urdf/so_arm_102.urdf")
        settings = convert(json.loads(args.source.read_text()), urdf)
        encoded = yaml.safe_dump(settings, sort_keys=False)
        with args.output.open("x") as output:
            output.write(encoded)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Saved {args.output}. Check the reported joint poses in read-only mode.")


if __name__ == "__main__":
    main()
