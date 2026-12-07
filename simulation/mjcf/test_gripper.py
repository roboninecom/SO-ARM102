"""Run with MuJoCo installed: python simulation/mjcf/test_gripper.py."""

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

import mujoco

import build_mjcf


class GripperTest(unittest.TestCase):
    def test_full_stroke_in_both_directions(self):
        model = mujoco.MjModel.from_xml_path(str(build_mjcf.HERE / "scene.xml"))
        data = mujoco.MjData(model)
        jaws = [data.joint(name) for name in ("jaw_left", "jaw_right")]
        actuator = model.actuator("gripper")
        limit = ET.parse(build_mjcf.URDF).find(".//joint[@name='clamp1']/limit")
        for target in reversed(actuator.ctrlrange):
            data.ctrl[actuator.id] = target
            peak = 0.0
            for _ in range(round(5 / model.opt.timestep)):
                mujoco.mj_step(model, data)
                peak = max(peak, *(abs(jaw.qvel[0]) for jaw in jaws))
            self.assertLessEqual(peak, float(limit.get("velocity")) + 1e-6)
            self.assertAlmostEqual(jaws[0].qpos[0], target / 2, delta=1e-5)
            self.assertAlmostEqual(jaws[1].qpos[0], -target / 2, delta=1e-5)

    def test_regeneration_uses_individual_urdf_efforts(self):
        with tempfile.TemporaryDirectory() as folder:
            here = Path(folder) / "simulation/mjcf"
            here.mkdir(parents=True)
            urdf = here.parent / "urdf/so_arm_102.urdf"
            urdf.parent.mkdir()
            (urdf.parent / "meshes").symlink_to(build_mjcf.URDF.parent / "meshes", target_is_directory=True)
            tree = ET.parse(build_mjcf.URDF)
            for joint, effort in [("link1_to_link2", "2"), ("clamp1", "90")]:
                tree.find(f".//joint[@name='{joint}']/limit").set("effort", effort)
            tree.write(urdf)
            out = here / "model.xml"
            with patch.multiple(build_mjcf, HERE=here, URDF=urdf, OUT=out):
                build_mjcf.build()
            model = mujoco.MjModel.from_xml_path(str(out))
            self.assertEqual(list(model.actuator("shoulder_lift").forcerange), [-2, 2])
            self.assertEqual(list(model.actuator("elbow_flex").forcerange), [-4.903, 4.903])
            self.assertEqual(list(model.actuator("gripper").forcerange), [-45, 45])


if __name__ == "__main__":
    unittest.main()
