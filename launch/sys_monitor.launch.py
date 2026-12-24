import launch
import launch_ros.actions


def generate_launch_description():
    sys_monitor = launch_ros.actions.Node(
        package='mypkg',
        executable='sys_monitor',
        output='screen'
    )
    return launch.LaunchDescription([sys_monitor])
