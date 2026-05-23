"""
robot_demo.launch.py
--------------------
Launch file that starts all three nodes together.

Usage:
    ros2 launch ros2_beginner_bot robot_demo.launch.py
    ros2 launch ros2_beginner_bot robot_demo.launch.py publish_rate_hz:=2.0
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    # ── Declare overridable arguments ──────────────────────────────────── #
    rate_arg = DeclareLaunchArgument(
        'publish_rate_hz',
        default_value='1.0',
        description='How many telemetry messages per second the publisher emits'
    )

    # ── Node definitions ───────────────────────────────────────────────── #
    publisher_node = Node(
        package    = 'ros2_beginner_bot',
        executable = 'telemetry_publisher',
        name       = 'telemetry_publisher',
        output     = 'screen',
        parameters = [
            {'publish_rate_hz': LaunchConfiguration('publish_rate_hz')}
        ]
    )

    subscriber_node = Node(
        package    = 'ros2_beginner_bot',
        executable = 'telemetry_subscriber',
        name       = 'telemetry_subscriber',
        output     = 'screen',
    )

    service_node = Node(
        package    = 'ros2_beginner_bot',
        executable = 'battery_check_service',
        name       = 'battery_check_service',
        output     = 'screen',
    )

    return LaunchDescription([
        rate_arg,
        LogInfo(msg='--- Launching ros2_beginner_bot demo ---'),
        publisher_node,
        subscriber_node,
        service_node,
        LogInfo(msg='--- All nodes started. Press Ctrl-C to stop. ---'),
    ])
