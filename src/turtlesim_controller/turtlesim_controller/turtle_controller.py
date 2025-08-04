#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import SetPen, TeleportAbsolute, TeleportRelative
from std_srvs.srv import Empty
import math
import random
import time

class TurtleController(Node):
    """
    Turtle Controller Node
    Demonstrates various turtlesim manipulations:
    - Velocity control
    - Service calls
    - Movement patterns
    - Color changes
    """
    
    def __init__(self):
        super().__init__('turtle_controller')
        
        # Publishers
        self.velocity_publisher = self.create_publisher(
            Twist, 
            '/turtle1/cmd_vel', 
            10
        )
        
        # Subscribers
        self.pose_subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )
        
        # Service clients
        self.set_pen_client = self.create_client(SetPen, '/turtle1/set_pen')
        self.teleport_absolute_client = self.create_client(TeleportAbsolute, '/turtle1/teleport_absolute')
        self.teleport_relative_client = self.create_client(TeleportRelative, '/turtle1/teleport_relative')
        self.clear_client = self.create_client(Empty, '/clear')
        
        # Timer for periodic actions
        self.timer = self.create_timer(0.1, self.timer_callback)
        
        # State variables
        self.current_pose = Pose()
        self.pattern_step = 0
        self.pattern_timer = 0
        self.current_pattern = 'square'
        self.patterns = ['square', 'circle', 'spiral', 'random']
        self.pattern_index = 0
        
        self.get_logger().info('Turtle Controller Node Started!')
        self.get_logger().info('Available patterns: square, circle, spiral, random')
        
    def pose_callback(self, pose):
        """Callback for turtle pose updates"""
        self.current_pose = pose
        
    def timer_callback(self):
        """Main timer callback for controlling turtle movement"""
        self.pattern_timer += 0.1
        
        # Change pattern every 10 seconds
        if self.pattern_timer > 10.0:
            self.pattern_timer = 0.0
            self.pattern_index = (self.pattern_index + 1) % len(self.patterns)
            self.current_pattern = self.patterns[self.pattern_index]
            self.pattern_step = 0
            self.change_color()
            self.get_logger().info(f'Switching to pattern: {self.current_pattern}')
        
        # Execute current pattern
        if self.current_pattern == 'square':
            self.move_square()
        elif self.current_pattern == 'circle':
            self.move_circle()
        elif self.current_pattern == 'spiral':
            self.move_spiral()
        elif self.current_pattern == 'random':
            self.move_random()
    
    def move_square(self):
        """Move turtle in a square pattern"""
        twist = Twist()
        
        # Square movement: forward, turn 90 degrees, repeat
        if self.pattern_step < 50:  # Move forward
            twist.linear.x = 1.0
            twist.angular.z = 0.0
        elif self.pattern_step < 60:  # Turn
            twist.linear.x = 0.0
            twist.angular.z = 1.57  # 90 degrees in radians
        else:
            self.pattern_step = -1  # Reset for next side
            
        self.pattern_step += 1
        self.velocity_publisher.publish(twist)
    
    def move_circle(self):
        """Move turtle in a circular pattern"""
        twist = Twist()
        twist.linear.x = 1.0
        twist.angular.z = 1.0  # Constant angular velocity for circle
        self.velocity_publisher.publish(twist)
    
    def move_spiral(self):
        """Move turtle in a spiral pattern"""
        twist = Twist()
        # Increase angular velocity over time for spiral effect
        twist.linear.x = 1.0
        twist.angular.z = 0.5 + (self.pattern_timer * 0.1)
        self.velocity_publisher.publish(twist)
    
    def move_random(self):
        """Move turtle in random directions"""
        twist = Twist()
        
        # Change direction every 2 seconds
        if int(self.pattern_timer * 10) % 20 == 0:
            twist.linear.x = random.uniform(-1.0, 1.0)
            twist.angular.z = random.uniform(-2.0, 2.0)
        else:
            # Continue current movement
            twist.linear.x = 0.5
            twist.angular.z = 0.0
            
        self.velocity_publisher.publish(twist)
    
    def change_color(self):
        """Change turtle pen color randomly"""
        if self.set_pen_client.service_is_ready():
            request = SetPen.Request()
            request.r = random.randint(0, 255)
            request.g = random.randint(0, 255)
            request.b = random.randint(0, 255)
            request.width = random.randint(1, 10)
            request.off = 0
            
            future = self.set_pen_client.call_async(request)
            self.get_logger().info(f'Changed pen color to RGB({request.r}, {request.g}, {request.b})')
    
    def teleport_to_center(self):
        """Teleport turtle to center of screen"""
        if self.teleport_absolute_client.service_is_ready():
            request = TeleportAbsolute.Request()
            request.x = 5.5
            request.y = 5.5
            request.theta = 0.0
            
            future = self.teleport_absolute_client.call_async(request)
            self.get_logger().info('Teleported turtle to center')
    
    def clear_screen(self):
        """Clear the turtlesim screen"""
        if self.clear_client.service_is_ready():
            request = Empty.Request()
            future = self.clear_client.call_async(request)
            self.get_logger().info('Cleared screen')

def main(args=None):
    rclpy.init(args=args)
    
    turtle_controller = TurtleController()
    
    try:
        # Teleport to center initially
        time.sleep(1)
        turtle_controller.teleport_to_center()
        
        rclpy.spin(turtle_controller)
    except KeyboardInterrupt:
        turtle_controller.get_logger().info('Turtle Controller stopped by user')
    finally:
        turtle_controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main() 