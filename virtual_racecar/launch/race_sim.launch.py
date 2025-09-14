from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
import os

def generate_launch_description():
    # 找到 package 安裝路徑
    pkg_share = os.path.join(
        os.path.expanduser('~'),
        'ros2_ws/install/virtual_racecar/share/virtual_racecar'
    )

    return LaunchDescription([
        Node(package='virtual_racecar', executable='track_publisher', output='screen'),
        Node(package='virtual_racecar', executable='car_controller', output='screen'),
        Node(package='virtual_racecar', executable='offtrack_detector', output='screen'),
        Node(package='virtual_racecar', executable='penalty_manager', output='screen'),

        # 自動載入 rviz config
        ExecuteProcess(
            cmd=['rviz2', '-d', os.path.join(pkg_share, 'rviz', 'race_track.rviz')],
            output='screen'
        )
    ])

