"""SO-ARM102 follower and PhysX configuration."""

import xml.etree.ElementTree as ET
from importlib.util import find_spec
from pathlib import Path

import isaaclab.sim as sim_utils
from isaaclab.actuators import ImplicitActuatorCfg
from isaaclab.assets import ArticulationCfg

__all__ = [
    "ARM",
    "HERE",
    "HOME",
    "JOINTS",
    "LIMITS",
    "OPEN",
    "SO102_CFG",
    "URDF",
    "Physics",
    "PhysxCollisionCfg",
    "PhysxRigidBodyCfg",
]

if find_spec("isaaclab_isaacsim") is not None:
    from isaaclab_isaacsim.sim.schemas import (
        PhysxArticulationCfg,
        PhysxCollisionCfg,
        PhysxRigidBodyCfg,
    )
    from isaaclab_ov.physics import OvPhysxCfg as Physics
else:  # Isaac Lab 3.0 runs PhysX in Isaac Sim.
    from isaaclab_physx.physics import PhysxCfg as Physics
    from isaaclab_physx.sim.schemas import (
        PhysxArticulationCfg,
        PhysxCollisionCfg,
        PhysxRigidBodyCfg,
    )

HERE = Path(__file__).resolve().parent
URDF = HERE.parent / "urdf/so_arm_102.urdf"
ARM = ["base_to_link1", "link1_to_link2", "link2_to_link3", "link3_to_link4", "link4_to_link5"]
JAWS = ["clamp1", "clamp2"]
JOINTS = ARM + JAWS
LIMITS = {joint.get("name"): joint.find("limit").attrib for joint in ET.parse(URDF).findall("joint")}
# The arm starts clear of the work surface. Distances are in metres.
HOME = [-0.70, -0.05, 0.60, 1.53, -0.44]
OPEN = 0.034


def drive(names, kp, kd, armature):
    return ImplicitActuatorCfg(
        joint_names_expr=names,
        joint_effort_limit={name: float(LIMITS[name]["effort"]) for name in names},
        joint_velocity_limit={name: float(LIMITS[name]["velocity"]) for name in names},
        stiffness=kp,
        damping=kd,
        armature=armature,
    )


SO102_CFG = ArticulationCfg(
    prim_path="{ENV_REGEX_NS}/Robot",
    spawn=sim_utils.UsdFileCfg(
        usd_path=str(HERE / "build/so102.usdc"),
        articulation_props=PhysxArticulationCfg(
            enabled_self_collisions=False,
            solver_position_iteration_count=16,
            solver_velocity_iteration_count=2,
        ),
        collision_props=PhysxCollisionCfg(contact_offset=0.001, rest_offset=0.0),
    ),
    init_state=ArticulationCfg.InitialStateCfg(joint_pos=dict(zip(JOINTS, HOME + [OPEN, -OPEN]))),
    # The gains and armatures are estimates. The URDF sets the effort and speed limits.
    actuators={
        "sts3235": drive([ARM[0], ARM[3]], 999.0, 9.0, 0.028),
        "sts3250": drive([ARM[1], ARM[2]], 1665.0, 13.0, 0.028),
        "sts3215": drive([ARM[4]], 666.0, 5.0, 0.00858),
        "gripper": drive(JAWS, 2000.0, 20.0, 0.05),
    },
)
