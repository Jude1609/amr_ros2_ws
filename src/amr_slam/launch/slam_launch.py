#!/usr/bin/env python3
"""
AMR SLAM Launch File
Launches YDLiDAR driver and SLAM Toolbox for mapping
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    # Launch arguments
    lidar_port_arg = DeclareLaunchArgument(
        'lidar_port',
        default_value='/dev/ttyUSB0',
        description='YDLiDAR serial port'
    )

    use_sim_time = LaunchConfiguration('use_sim_time', default='false')

    # YDLiDAR Node
    ydlidar_node = Node(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_ros2_driver_node',
        output='screen',
        emulate_tty=True,
        remappings=[('scan', 'scan')],
        parameters=[{
            'port': LaunchConfiguration('lidar_port'),
            'frame_id': 'laser_frame',
            'ignore_array': '',
            'baudrate': 230400,
            'lidar_type': 1,  # TYPE_TRIANGLE
            'device_type': 0,  # YDLIDAR_TYPE_SERIAL
            'isSingleChannel': False,
            'intensity': False,
            'intensity_bit': 0,
            'sample_rate': 9,
            'abnormal_check_count': 4,
            'fixed_resolution': True,
            'reversion': False,
            'inverted': False,
            'auto_reconnect': True,
            'support_motor_dtr': False,
            'angle_max': 3.14159,
            'angle_min': -3.14159,
            'range_max': 10.0,
            'range_min': 0.1,
            'frequency': 10.0,
            'invalid_range_is_inf': False,
            'debug': False,
            'use_sim_time': use_sim_time
        }]
    )

    # SLAM Toolbox Node (Async for mapping)
    slam_toolbox_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        remappings=[('scan', 'scan')],
        parameters=[{
            'use_sim_time': use_sim_time,
            # Plugin params
            'solver_plugin': 'solver_plugins::CeresSolver',
            'ceres_linear_solver': 'SPARSE_NORMAL_CHOLESKY',
            'ceres_dense_linear_solver': 'SPARSE_SCHUR',
            'use_robust_cost_function': False,
            # Robot Parameters
            'use_scan_matching': True,
            'use_scan_barycenter': True,
            'minimum_travel_distance': 0.5,
            'minimum_travel_heading': 0.5,
            'scan_buffer_size': 10,
            'scan_buffer_maximum_scan_distance': 10.0,
            'link_match_minimum_response_fine': 0.1,
            'link_scan_maximum_distance': 1.5,
            'do_loop_closing': True,
            'loop_match_minimum_chain_size': 10,
            'loop_match_maximum_variance_coarse': 3.0,
            'loop_match_minimum_response_coarse': 0.35,
            'loop_match_minimum_response_fine': 0.45,
            # Correlation Parameters
            'correlation_search_space_dimension': 0.5,
            'correlation_search_space_resolution': 0.01,
            'correlation_search_space_smear_deviation': 0.1,
            # Loop Closure Parameters
            'loop_search_space_dimension': 8.0,
            'loop_search_space_resolution': 0.05,
            'loop_search_space_smear_deviation': 0.03,
            # Laser Configuration
            'laser_min_angle': -3.14159,
            'laser_max_angle': 3.14159,
            'laser_max_range': 10.0,
            'laser_min_range': 0.1,
            # Map Settings
            'resolution': 0.05,
            'max_laser_range': 10.0,
            'map_update_interval': 5.0,
            'transform_publish_period': 0.05,
            'throttle_scans': 1,
            # Frame
            'base_frame': 'base_link',
            'map_frame': 'map',
            'odom_frame': 'odom',
        }]
    )

    return LaunchDescription([
        lidar_port_arg,
        ydlidar_node,
        slam_toolbox_node
    ])
