from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

from launch import LaunchDescription


def generate_launch_description() -> LaunchDescription:
    package_path = Path(get_package_share_directory("laser_processing"))
    bringup_path = Path(get_package_share_directory("course_robot_bringup"))

    return LaunchDescription(
        [
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(bringup_path / "launch" / "simulation.launch.py")
                ),
                launch_arguments={"world": "obstacles"}.items(),
            ),
            Node(
                package="laser_processing",
                executable="laser_processing",
                name="laser_processing",
                output="screen",
                parameters=[str(package_path / "config" / "params.yaml")],
            ),
            Node(
                package="teleop_twist_keyboard",
                executable="teleop_twist_keyboard",
                name="teleop_twist_keyboard",
                output="screen",
            ),
            Node(
                package="rviz2",
                executable="rviz2",
                name="rviz2",
                output="screen",
                arguments=["-d", str(package_path / "rviz" / "exercise3.rviz")],
                parameters=[{"use_sim_time": True}],
            ),
        ]
    )
