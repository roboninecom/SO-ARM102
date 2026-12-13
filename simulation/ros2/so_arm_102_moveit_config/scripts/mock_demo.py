#!/usr/bin/env python3
"""Run one obstacle-avoidance and mirrored-gripper cycle on mock hardware."""

from pathlib import Path
from time import monotonic
from xml.etree import ElementTree

import rclpy
from ament_index_python.packages import get_package_share_directory
from controller_manager_msgs.srv import ListHardwareComponents
from geometry_msgs.msg import Pose
from moveit_msgs.action import MoveGroup
from moveit_msgs.msg import (
    CollisionObject, Constraints, JointConstraint, MoveItErrorCodes,
    ObjectColor, PlanningScene, RobotState,
)
from moveit_msgs.srv import ApplyPlanningScene, GetPositionFK, GetStateValidity
from rclpy.action import ActionClient
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from shape_msgs.msg import SolidPrimitive
from std_msgs.msg import ColorRGBA, Header


def named_poses():
    package = get_package_share_directory('so_arm_102_moveit_config')
    model = ElementTree.parse(Path(package) / 'config' / 'so_arm_102.srdf')
    return {
        (state.attrib['group'], state.attrib['name']): {
            joint.attrib['name']: float(joint.attrib['value']) for joint in state.findall('joint')
        }
        for state in model.findall('group_state')
    }


def robot_state(positions):
    return RobotState(
        is_diff=True,
        joint_state=JointState(name=list(positions), position=list(positions.values())),
    )


class MockDemo(Node):
    def __init__(self):
        super().__init__('so102_mock_demo')
        self.positions = {}
        self.create_subscription(JointState, 'joint_states', self.update_positions, qos_profile_sensor_data)
        self.move_group = ActionClient(self, MoveGroup, 'move_action')
        self.fk = self.create_client(GetPositionFK, 'compute_fk')
        self.scene = self.create_client(ApplyPlanningScene, 'apply_planning_scene')
        self.validity = self.create_client(GetStateValidity, 'check_state_validity')

    def update_positions(self, message):
        self.positions.update(zip(message.name, message.position))

    def wait_result(self, future, label, timeout=10.0):
        rclpy.spin_until_future_complete(self, future, timeout_sec=timeout)
        if not future.done():
            raise RuntimeError(f'Timed out waiting for {label}')
        return future.result()

    def call(self, client, request):
        if not client.wait_for_service(timeout_sec=10.0):
            raise RuntimeError(f'Missing service {client.srv_name}')
        return self.wait_result(client.call_async(request), client.srv_name)

    def require_mock_hardware(self):
        service = 'controller_manager/list_hardware_components'
        client = self.create_client(ListHardwareComponents, service)
        hardware = self.call(client, ListHardwareComponents.Request()).component
        if self.count_services(service) != 1 or self.count_services('move_action/_action/send_goal') != 1:
            raise RuntimeError('Run the mock demo in its own ROS domain')
        if (len(hardware) != 1 or hardware[0].name != 'SO102Mock'
                or hardware[0].plugin_name != 'mock_components/GenericSystem'
                or hardware[0].state.label != 'active'):
            raise RuntimeError('The demo requires active SO102Mock hardware')

    def add_post(self, middle):
        header = Header(frame_id='base_link')
        wrist = self.call(self.fk, GetPositionFK.Request(
            header=header, fk_link_names=['link5_1'], robot_state=robot_state(middle)))
        if wrist.error_code.val != MoveItErrorCodes.SUCCESS:
            raise RuntimeError(f'Wrist forward kinematics failed ({wrist.error_code.val})')
        position = wrist.pose_stamped[0].pose.position
        width = 0.025
        height = position.z + width / 2
        pose = Pose()
        pose.position.x, pose.position.y, pose.position.z = position.x, position.y, height / 2
        pose.orientation.w = 1.0
        post = CollisionObject(
            id='so102_demo_obstacle', header=header, operation=CollisionObject.ADD,
            primitives=[SolidPrimitive(type=SolidPrimitive.BOX, dimensions=[width, width, height])],
            primitive_poses=[pose],
        )
        scene = PlanningScene(is_diff=True)
        scene.robot_state.is_diff = True
        scene.world.collision_objects = [post]
        scene.object_colors = [ObjectColor(id=post.id, color=ColorRGBA(r=1.0, g=0.12, b=0.04, a=1.0))]
        if not self.call(self.scene, ApplyPlanningScene.Request(scene=scene)).success:
            raise RuntimeError('Could not add obstacle')

    def valid(self, positions):
        return self.call(self.validity, GetStateValidity.Request(robot_state=robot_state(positions))).valid

    def move(self, group, target, tolerance):
        goal = MoveGroup.Goal()
        request = goal.request
        request.group_name = group
        request.start_state.is_diff = True
        request.num_planning_attempts = 5
        request.allowed_planning_time = 10.0
        request.max_velocity_scaling_factor = 0.2
        request.max_acceleration_scaling_factor = 0.2
        request.goal_constraints = [Constraints(joint_constraints=[
            JointConstraint(joint_name=name, position=value, tolerance_above=tolerance,
                            tolerance_below=tolerance, weight=1.0)
            for name, value in target.items()
        ])]
        goal.planning_options.planning_scene_diff.is_diff = True
        goal.planning_options.planning_scene_diff.robot_state.is_diff = True
        for _ in range(3):
            handle = self.wait_result(self.move_group.send_goal_async(goal), f'{group} goal')
            if not handle.accepted:
                raise RuntimeError(f'MoveIt rejected the {group} goal')
            try:
                result = self.wait_result(handle.get_result_async(), f'{group} execution', 90.0)
            except RuntimeError:
                self.wait_result(handle.cancel_goal_async(), f'{group} cancellation')
                raise
            code = result.result.error_code.val
            if code == MoveItErrorCodes.SUCCESS:
                return
            if code != MoveItErrorCodes.INVALID_MOTION_PLAN:
                break
        raise RuntimeError(f'MoveIt could not plan and execute {group} ({code})')

    def verify_feedback(self, target, tolerance):
        deadline = monotonic() + 5.0
        while monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)
            if all(abs(self.positions.get(name, float('inf')) - value) <= tolerance
                   for name, value in target.items()):
                return
        raise RuntimeError(f'Joint feedback missed target {target}')

    def run(self):
        if not self.move_group.wait_for_server(timeout_sec=15.0):
            raise RuntimeError('MoveIt action server is unavailable')
        self.require_mock_hardware()
        poses = named_poses()
        home, ready = poses['arm', 'home'], poses['arm', 'ready']
        middle = {name: (value + ready[name]) / 2 for name, value in home.items()}
        self.add_post(middle)
        if not self.valid(home) or not self.valid(ready) or self.valid(middle):
            raise RuntimeError('Expected valid endpoints and a blocked direct path')
        self.get_logger().info('Verified valid endpoints and a blocked direct path')
        self.move('arm', home, 0.001)
        self.move('arm', ready, 0.001)
        self.verify_feedback(ready, 0.01)
        self.get_logger().info('Arm reached ready around the obstacle')
        for opening in (0.020, poses['gripper', 'open']['clamp1'], poses['gripper', 'closed']['clamp1']):
            self.move('gripper', {'clamp1': opening}, 0.0001)
            self.verify_feedback({'clamp1': opening, 'clamp2': -opening}, 0.0003)
            self.get_logger().info(f'Verified jaw feedback at {opening:.4f} m per jaw')


def main():
    rclpy.init()
    demo = MockDemo()
    try:
        demo.run()
    except RuntimeError as error:
        demo.get_logger().error(str(error))
        return 1
    finally:
        demo.destroy_node()
        rclpy.try_shutdown()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
