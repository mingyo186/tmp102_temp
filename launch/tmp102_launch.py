# Copyright 2025 The tmp102_temp Authors
#
# Use of this source code is governed by an MIT-style
# license that can be found in the LICENSE file or at
# https://opensource.org/licenses/MIT.
"""Launch file for tmp102_temp package."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    """Generate launch description for TMP102 temperature sensor node."""
    pkg_dir = get_package_share_directory('tmp102_temp')
    default_params = os.path.join(pkg_dir, 'config', 'tmp102_params.yaml')

    return LaunchDescription([
        DeclareLaunchArgument(
            'params_file',
            default_value=default_params,
            description='Full path to the parameter YAML file',
        ),

        Node(
            package='tmp102_temp',
            executable='tmp102_node.py',
            name='tmp102_temp_node',
            output='screen',
            parameters=[LaunchConfiguration('params_file')],
            remappings=[
                ('tmp102/temperature', 'tmp102/temperature'),
            ],
        ),
    ])
