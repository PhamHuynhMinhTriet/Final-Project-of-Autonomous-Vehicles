import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _default_waypoints_dir():
    env_dir = os.environ.get('F1TENTH_WAYPOINTS_DIR')
    if env_dir:
        return env_dir

    workspace_dir = os.path.expanduser('~/autodrive_ws/waypoints')
    if os.path.isdir(workspace_dir):
        return workspace_dir

    return os.path.expanduser('~/f1tenth_waypoints')


def generate_launch_description():
    pkg_share = get_package_share_directory('f1tenth_pid_controller')
    default_params = os.path.join(pkg_share, 'config', 'pid_track3_v5_2.yaml')
    default_csv = os.path.join(
        _default_waypoints_dir(),
        'Track3_FBX_Corrected_Velocity_Profile.csv'
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'params_file',
            default_value=default_params,
            description='PID v5.2 controller parameters YAML.',
        ),
        DeclareLaunchArgument(
            'waypoints_csv_path',
            default_value=default_csv,
            description='Track 3 corrected velocity-profile trajectory CSV.',
        ),
        DeclareLaunchArgument(
            'max_laps',
            default_value='10',
            description='Number of laps before automatic stop: 10 for endurance, 1 for fastest lap.',
        ),
        Node(
            package='f1tenth_pid_controller',
            executable='pid_controller_node',
            name='pid_controller_node',
            output='screen',
            parameters=[
                LaunchConfiguration('params_file'),
                {
                    'path_csv': LaunchConfiguration('waypoints_csv_path'),
                    'max_laps': ParameterValue(
                        LaunchConfiguration('max_laps'),
                        value_type=int
                    ),
                },
            ],
        ),
    ])
