#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from turtlesim.msg import Color
import math

class TurtleSubscriber(Node):
    """
    Turtle Subscriber Node
    Monitors turtle pose and color sensor data
    Demonstrates subscribing to ROS2 topics
    """
    
    def __init__(self):
        super().__init__('turtle_subscriber')
        
        # Subscribers
        self.pose_subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )
        
        self.color_subscriber = self.create_subscription(
            Color,
            '/turtle1/color_sensor',
            self.color_callback,
            10
        )
        
        # State variables
        self.current_pose = Pose()
        self.current_color = Color()
        self.pose_count = 0
        self.color_count = 0
        
        self.get_logger().info('Turtle Subscriber Node Started!')
        self.get_logger().info('Monitoring turtle pose and color sensor data...')
        
    def pose_callback(self, pose):
        """Callback for turtle pose updates"""
        self.current_pose = pose
        self.pose_count += 1
        
        # Convert radians to degrees for easier reading
        theta_degrees = math.degrees(pose.theta)
        
        # Print pose information every 50 updates (5 seconds at 10Hz)
        if self.pose_count % 50 == 0:
            self.get_logger().info(
                f'Pose Update #{self.pose_count}: '
                f'Position({pose.x:.2f}, {pose.y:.2f}) '
                f'Orientation: {theta_degrees:.1f}° '
                f'Linear Velocity: {pose.linear_velocity:.2f} '
                f'Angular Velocity: {pose.angular_velocity:.2f}'
            )
    
    def color_callback(self, color):
        """Callback for turtle color sensor updates"""
        self.current_color = color
        self.color_count += 1
        
        # Print color information every 100 updates (10 seconds at 10Hz)
        if self.color_count % 100 == 0:
            self.get_logger().info(
                f'Color Update #{self.color_count}: '
                f'RGB({color.r}, {color.g}, {color.b})'
            )
    
    def get_current_pose(self):
        """Get current turtle pose"""
        return self.current_pose
    
    def get_current_color(self):
        """Get current turtle color sensor reading"""
        return self.current_color
    
    def calculate_distance_from_center(self):
        """Calculate distance from center of screen (5.5, 5.5)"""
        center_x, center_y = 5.5, 5.5
        distance = math.sqrt(
            (self.current_pose.x - center_x)**2 + 
            (self.current_pose.y - center_y)**2
        )
        return distance
    
    def is_near_center(self, threshold=1.0):
        """Check if turtle is near center of screen"""
        return self.calculate_distance_from_center() < threshold

def main(args=None):
    rclpy.init(args=args)
    
    turtle_subscriber = TurtleSubscriber()
    
    try:
        rclpy.spin(turtle_subscriber)
    except KeyboardInterrupt:
        turtle_subscriber.get_logger().info('Turtle Subscriber stopped by user')
    finally:
        turtle_subscriber.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main() 