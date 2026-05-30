from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='warehouse_robot',
            executable='robot_controller',
            name='robot_controller',
            output='screen'
        )
    ])