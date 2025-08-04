#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    """Generate launch description for turtlesim manipulation demo"""
    
    return LaunchDescription([
        # Launch argument for background color
        DeclareLaunchArgument(
            'background_r',
            default_value='69',
            description='Red component of background color'
        ),
        DeclareLaunchArgument(
            'background_g',
            default_value='86',
            description='Green component of background color'
        ),
        DeclareLaunchArgument(
            'background_b',
            default_value='255',
            description='Blue component of background color'
        ),
        
        # Turtlesim node
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim',
            parameters=[{
                'background_r': LaunchConfiguration('background_r'),
                'background_g': LaunchConfiguration('background_g'),
                'background_b': LaunchConfiguration('background_b'),
            }],
            output='screen'
        ),
        
        # Turtle controller node
        Node(
            package='turtlesim_controller',
            executable='turtle_controller',
            name='turtle_controller',
            output='screen'
        ),
        
        # Turtle subscriber node
        Node(
            package='turtlesim_controller',
            executable='turtle_subscriber',
            name='turtle_subscriber',
            output='screen'
        ),
        
        # Turtle publisher node (optional - comment out if you want manual control)
        # Node(
        #     package='turtlesim_controller',
        #     executable='turtle_publisher',
        #     name='turtle_publisher',
        #     output='screen'
        # ),
        
        # Turtle teleop node (for manual control)
        Node(
            package='turtlesim',
            executable='turtle_teleop_key',
            name='turtle_teleop',
            output='screen'
        ),
    ]) 