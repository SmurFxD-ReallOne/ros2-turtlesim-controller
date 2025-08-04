#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
import time

class TurtlePublisher(Node):
    """
    Turtle Publisher Node
    Publishes velocity commands to control turtle movement
    Demonstrates publishing to ROS2 topics
    """
    
    def __init__(self):
        super().__init__('turtle_publisher')
        
        # Publisher
        self.velocity_publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )
        
        # Timer for periodic publishing
        self.timer = self.create_timer(0.1, self.timer_callback)  # 10Hz
        
        # State variables
        self.time_elapsed = 0.0
        self.current_movement = 'circle'
        self.movements = ['circle', 'figure8', 'zigzag', 'stop']
        self.movement_index = 0
        
        self.get_logger().info('Turtle Publisher Node Started!')
        self.get_logger().info('Publishing velocity commands to /turtle1/cmd_vel')
        
    def timer_callback(self):
        """Timer callback for publishing velocity commands"""
        self.time_elapsed += 0.1
        
        # Change movement pattern every 8 seconds
        if int(self.time_elapsed) % 8 == 0 and int(self.time_elapsed) > 0:
            self.movement_index = (self.movement_index + 1) % len(self.movements)
            self.current_movement = self.movements[self.movement_index]
            self.get_logger().info(f'Switching to movement: {self.current_movement}')
        
        # Publish velocity command based on current movement
        twist = self.get_velocity_command()
        self.velocity_publisher.publish(twist)
    
    def get_velocity_command(self):
        """Generate velocity command based on current movement pattern"""
        twist = Twist()
        
        if self.current_movement == 'circle':
            twist = self.circle_movement()
        elif self.current_movement == 'figure8':
            twist = self.figure8_movement()
        elif self.current_movement == 'zigzag':
            twist = self.zigzag_movement()
        elif self.current_movement == 'stop':
            twist = self.stop_movement()
        
        return twist
    
    def circle_movement(self):
        """Generate circular movement"""
        twist = Twist()
        twist.linear.x = 1.0
        twist.angular.z = 1.0  # Constant angular velocity for circle
        return twist
    
    def figure8_movement(self):
        """Generate figure-8 movement"""
        twist = Twist()
        twist.linear.x = 1.0
        # Varying angular velocity for figure-8 pattern
        twist.angular.z = math.sin(self.time_elapsed) * 2.0
        return twist
    
    def zigzag_movement(self):
        """Generate zigzag movement"""
        twist = Twist()
        twist.linear.x = 0.8
        # Alternating angular velocity for zigzag
        if int(self.time_elapsed * 2) % 2 == 0:
            twist.angular.z = 1.5
        else:
            twist.angular.z = -1.5
        return twist
    
    def stop_movement(self):
        """Stop turtle movement"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        return twist
    
    def publish_single_command(self, linear_x=0.0, angular_z=0.0):
        """Publish a single velocity command"""
        twist = Twist()
        twist.linear.x = linear_x
        twist.angular.z = angular_z
        self.velocity_publisher.publish(twist)
        self.get_logger().info(f'Published: linear_x={linear_x}, angular_z={angular_z}')
    
    def move_forward(self, duration=1.0):
        """Move turtle forward for specified duration"""
        start_time = time.time()
        while time.time() - start_time < duration:
            self.publish_single_command(linear_x=1.0, angular_z=0.0)
            time.sleep(0.1)
    
    def turn_left(self, duration=1.0):
        """Turn turtle left for specified duration"""
        start_time = time.time()
        while time.time() - start_time < duration:
            self.publish_single_command(linear_x=0.0, angular_z=1.0)
            time.sleep(0.1)
    
    def turn_right(self, duration=1.0):
        """Turn turtle right for specified duration"""
        start_time = time.time()
        while time.time() - start_time < duration:
            self.publish_single_command(linear_x=0.0, angular_z=-1.0)
            time.sleep(0.1)

def main(args=None):
    rclpy.init(args=args)
    
    turtle_publisher = TurtlePublisher()
    
    try:
        rclpy.spin(turtle_publisher)
    except KeyboardInterrupt:
        turtle_publisher.get_logger().info('Turtle Publisher stopped by user')
        # Stop turtle before exiting
        turtle_publisher.publish_single_command(0.0, 0.0)
    finally:
        turtle_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main() 