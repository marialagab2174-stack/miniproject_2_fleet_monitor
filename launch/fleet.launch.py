from launch import LaunchDescription
from launch_ros.actions import LifecycleNode
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('num_robots', default_value='3'),
        LifecycleNode(
            package='miniproject_2_fleet_monitor',
            executable='robot_simulator',
            name='robot_simulator_1',
            namespace='',
            output='screen'
        )
    ])
