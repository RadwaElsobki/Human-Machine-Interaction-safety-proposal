from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='pick_control',
            executable='door_node',
            name='door_node',
            output='screen'
        ),
        Node(
            package='pick_control',
            executable='ebutton_node',
            name='ebutton_node',
            output='screen'
        ),
        Node(
            package='pick_control',
            executable='scanner_node',
            name='scanner_node',
            output='screen'
        ),
        Node(
            package='pick_control',
            executable='stacklight_node',
            name='stacklight_node',
            output='screen'
        ),

    ])
