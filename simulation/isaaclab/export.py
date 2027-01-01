"""Build a fixed-base PhysX asset from the repository URDF."""

from math import radians
from pathlib import Path
from tempfile import TemporaryDirectory

from isaaclab.sim.converters import UrdfConverter, UrdfConverterCfg

from robot import ARM, SO102_CFG, URDF


def export_robot():
    # Kit must start before its USD bindings load.
    from pxr import Sdf, Usd, UsdPhysics

    # A mesh can change without a URDF edit. Rebuild both from the same checkout.
    with TemporaryDirectory() as work:
        source = UrdfConverter(
            UrdfConverterCfg(
                asset_path=str(URDF),
                usd_dir=work,
                fix_base=True,
                run_multi_physics_conversion=False,
            )
        )
        stage = Usd.Stage.Open(source.usd_path)
        stage.GetDefaultPrim().GetVariantSets().SetSelection("Physics", "physx")

        # PhysX needs the articulation root on the world joint to anchor each clone separately.
        (fixed,) = (UsdPhysics.Joint(p) for p in stage.Traverse() if p.IsA(UsdPhysics.FixedJoint))
        (base,) = fixed.GetBody1Rel().GetTargets()
        base = stage.GetPrimAtPath(base)
        fixed.GetBody0Rel().SetTargets([])
        base.RemoveAPI(UsdPhysics.ArticulationRootAPI)
        base.RemoveAppliedSchema("NewtonArticulationRootAPI")
        UsdPhysics.ArticulationRootAPI.Apply(fixed.GetPrim())

        # The USD drive uses degrees. Isaac Lab specifies arm gains per radian.
        joints = {p.GetName(): p for p in stage.Traverse() if p.IsA(UsdPhysics.Joint)}
        for motor in SO102_CFG.actuators.values():
            for name in motor.joint_names_expr:
                unit = radians(1) if name in ARM else 1.0
                drive = UsdPhysics.DriveAPI.Apply(joints[name], "angular" if name in ARM else "linear")
                drive.CreateStiffnessAttr().Set(motor.stiffness * unit)
                drive.CreateDampingAttr().Set(motor.damping * unit)
                drive.CreateMaxForceAttr().Set(motor.joint_effort_limit[name])
                # The importer already writes the URDF speed limit to newton:velocityLimit.
                joint = joints[name]
                joint.AddAppliedSchema("PhysxJointAPI")
                joint.CreateAttribute("physxJoint:armature", Sdf.ValueTypeNames.Float).Set(motor.armature)

        output = SO102_CFG.spawn.usd_path
        Path(output).parent.mkdir(exist_ok=True)
        if not stage.Flatten().Export(output):
            raise RuntimeError(f"Could not export {output}")
        print(f"Generated {output}")


def export_props(task):
    """Keep the visual markers and collision shapes under one root for PhysX cloning."""
    from pxr import Gf, Usd, UsdGeom, UsdPhysics

    from layouts import DRAWER, TASKS, TEAL, Box
    from robot import HERE

    def write(name, boxes, moving=False):
        stage = Usd.Stage.CreateInMemory()
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        UsdGeom.SetStageMetersPerUnit(stage, 1.0)
        root = UsdGeom.Xform.Define(stage, "/Root").GetPrim()
        stage.SetDefaultPrim(root)
        if moving:
            UsdPhysics.RigidBodyAPI.Apply(root)
            UsdPhysics.MassAPI.Apply(root).CreateMassAttr(0.085)
        for i, box in enumerate(boxes):
            prim = UsdGeom.Cube.Define(stage, f"/Root/Part{i}")
            prim.CreateSizeAttr(1.0)
            prim.AddTranslateOp().Set(Gf.Vec3d(*box.pos))
            prim.AddScaleOp().Set(Gf.Vec3f(*box.size))
            prim.CreateDisplayColorAttr([box.color])
            if box.collision:
                UsdPhysics.CollisionAPI.Apply(prim.GetPrim())
        if task == "reach":
            target = UsdGeom.Sphere.Define(stage, "/Root/Target")
            target.CreateRadiusAttr(0.010)
            target.AddTranslateOp().Set(Gf.Vec3d(*TASKS[task].goals[0]))
            target.CreateDisplayColorAttr([TEAL])
        stage.GetRootLayer().Export(str(HERE / f"build/{name}.usdc"))

    table = Box((0.15, 0.0, -0.02), (0.8, 0.7, 0.04), (0.16, 0.22, 0.27))
    write(task, (table, *TASKS[task].fixtures))
    if task == "open-drawer":
        write("drawer", DRAWER, moving=True)
