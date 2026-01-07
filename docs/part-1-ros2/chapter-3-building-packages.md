---
sidebar_label: 'Chapter 3: Building Packages'
title: 'Chapter 3: Building ROS 2 Packages with Python'
---

# Chapter 3: Building ROS 2 Packages with Python

## Creating and Managing ROS 2 Packages

This chapter covers how to create, structure, and manage ROS 2 packages using Python. We'll explore the package ecosystem and best practices for organizing Physical AI code.

### Package Structure

A typical ROS 2 Python package follows this structure:

```
my_robot_package/
├── my_robot_package/
│   ├── __init__.py
│   ├── robot_controller.py
│   ├── perception_node.py
│   └── utils/
│       ├── __init__.py
│       └── math_helpers.py
├── launch/
│   ├── robot_launch.py
│   └── simulation_launch.py
├── config/
│   └── params.yaml
├── test/
│   ├── __init__.py
│   └── test_nodes.py
├── setup.cfg
├── setup.py
├── package.xml
└── README.md
```

### Creating a New Package

Use the `ros2 pkg create` command to create a new package:

```bash
ros2 pkg create --build-type ament_python my_physical_ai_package
```

This creates the basic package structure with necessary files.

### Package Configuration Files

#### package.xml

The `package.xml` file contains metadata about your package:

```xml
<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>my_physical_ai_package</name>
  <version>0.0.1</version>
  <description>Physical AI and Humanoid Robotics Package</description>
  <maintainer email="maintainer@example.com">Your Name</maintainer>
  <license>Apache License 2.0</license>

  <depend>rclpy</depend>
  <depend>std_msgs</depend>
  <depend>sensor_msgs</depend>
  <depend>geometry_msgs</depend>
  <depend>nav_msgs</depend>

  <exec_depend>launch_ros</exec_depend>
  <exec_depend>launch</exec_depend>

  <test_depend>ament_copyright</test_depend>
  <test_depend>ament_flake8</test_depend>
  <test_depend>ament_pep257</test_depend>
  <test_depend>python3-pytest</test_depend>

  <export>
    <build_type>ament_python</build_type>
  </export>
</package>
```

#### setup.py

The `setup.py` file defines how to build and install your package:

```python
from setuptools import setup
import os
from glob import glob

package_name = 'my_physical_ai_package'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Include all launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        # Include all config files
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='maintainer@example.com',
    description='Physical AI and Humanoid Robotics Package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'robot_controller = my_physical_ai_package.robot_controller:main',
            'perception_node = my_physical_ai_package.perception_node:main',
            'behavior_tree = my_physical_ai_package.behavior_tree:main',
        ],
    },
)
```

### Developing Nodes in Packages

#### Example: Robot Controller Node

```python
#!/usr/bin/env python3

"""
Robot Controller Node for Physical AI Applications
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import math


class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        
        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Subscribers
        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10)
        self.scan_sub = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10)
        self.command_sub = self.create_subscription(
            String, '/robot_command', self.command_callback, 10)
        
        # Internal state
        self.current_pose = None
        self.obstacle_distances = []
        self.linear_velocity = 0.0
        self.angular_velocity = 0.0
        
        # Timer for control loop
        self.control_timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Robot Controller initialized')

    def odom_callback(self, msg):
        """Handle odometry messages"""
        self.current_pose = msg.pose.pose
        self.get_logger().debug(f'Pose updated: ({msg.pose.pose.position.x:.2f}, {msg.pose.pose.position.y:.2f})')

    def scan_callback(self, msg):
        """Handle laser scan messages"""
        self.obstacle_distances = msg.ranges
        self.get_logger().debug(f'Laser scan received: {len(msg.ranges)} readings')

    def command_callback(self, msg):
        """Handle high-level commands"""
        command = msg.data.lower()
        self.get_logger().info(f'Received command: {command}')
        
        if command == 'forward':
            self.linear_velocity = 0.5
            self.angular_velocity = 0.0
        elif command == 'stop':
            self.linear_velocity = 0.0
            self.angular_velocity = 0.0
        elif command.startswith('rotate'):
            try:
                angle = float(command.split()[1])
                self.linear_velocity = 0.0
                self.angular_velocity = math.radians(angle) / 2.0  # Rotate over 2 seconds
            except (ValueError, IndexError):
                self.get_logger().error(f'Invalid rotate command: {command}')

    def control_loop(self):
        """Main control loop"""
        # Safety check: stop if obstacles are too close
        if self.obstacle_distances:
            min_distance = min([d for d in self.obstacle_distances if not math.isinf(d)])
            if min_distance < 0.5:  # Stop if obstacle within 0.5m
                self.linear_velocity = 0.0
                self.get_logger().warn(f'Stopping: obstacle at {min_distance:.2f}m')

        # Create and publish velocity command
        cmd_msg = Twist()
        cmd_msg.linear.x = self.linear_velocity
        cmd_msg.angular.z = self.angular_velocity
        self.cmd_vel_pub.publish(cmd_msg)


def main(args=None):
    rclpy.init(args=args)
    robot_controller = RobotController()
    
    try:
        rclpy.spin(robot_controller)
    except KeyboardInterrupt:
        pass
    finally:
        robot_controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Launch Files

Launch files define how to start multiple nodes together:

```python
# launch/robot_launch.py
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # Declare launch arguments
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation clock if true'),
        
        # Robot controller node
        Node(
            package='my_physical_ai_package',
            executable='robot_controller',
            name='robot_controller',
            parameters=[
                {'use_sim_time': LaunchConfiguration('use_sim_time')}
            ],
            output='screen'
        ),
        
        # Perception node
        Node(
            package='my_physical_ai_package',
            executable='perception_node',
            name='perception_node',
            parameters=[
                {'use_sim_time': LaunchConfiguration('use_sim_time')}
            ],
            output='screen'
        ),
    ])
```

### Configuration Files

YAML configuration files allow runtime parameter adjustment:

```yaml
# config/robot_config.yaml
/**:
  ros__parameters:
    # Robot physical parameters
    wheel_radius: 0.05
    wheel_separation: 0.3
    max_linear_velocity: 1.0
    max_angular_velocity: 1.5
    
    # Control parameters
    linear_kp: 1.0
    angular_kp: 2.0
    control_frequency: 10.0
    
    # Safety parameters
    obstacle_threshold: 0.5
    emergency_stop_distance: 0.2
    
    # Perception parameters
    detection_range: 5.0
    confidence_threshold: 0.7
```

### Testing Your Package

Create unit tests for your nodes:

```python
# test/test_nodes.py
import unittest
import rclpy
from rclpy.executors import SingleThreadedExecutor
from my_physical_ai_package.robot_controller import RobotController


class TestRobotController(unittest.TestCase):
    def setUp(self):
        rclpy.init()
        self.node = RobotController()
        self.executor = SingleThreadedExecutor()
        self.executor.add_node(self.node)

    def tearDown(self):
        self.node.destroy_node()
        rclpy.shutdown()

    def test_node_initialization(self):
        """Test that the node initializes properly"""
        self.assertIsNotNone(self.node)
        self.assertEqual(self.node.get_name(), 'robot_controller')

    def test_control_parameters(self):
        """Test that control parameters are set correctly"""
        # Test that the control timer was created
        self.assertIsNotNone(self.node.control_timer)


if __name__ == '__main__':
    unittest.main()
```

### Building and Running Your Package

Build your package:

```bash
cd ~/physical_ai_ws
colcon build --packages-select my_physical_ai_package
source install/setup.bash
```

Run your nodes:

```bash
# Run a single node
ros2 run my_physical_ai_package robot_controller

# Run with launch file
ros2 launch my_physical_ai_package robot_launch.py

# Run with custom parameters
ros2 launch my_physical_ai_package robot_launch.py use_sim_time:=true
```

### Best Practices for Physical AI Packages

1. **Modular Design**: Separate concerns into different nodes
2. **Parameter Configuration**: Use parameters for runtime configuration
3. **Error Handling**: Implement robust error handling
4. **Logging**: Use appropriate logging levels
5. **Documentation**: Document your code and interfaces
6. **Testing**: Write comprehensive tests
7. **Resource Management**: Clean up resources properly
8. **Performance**: Optimize for real-time performance

### Summary

Creating well-structured ROS 2 packages is essential for building maintainable Physical AI systems. Following the patterns and best practices outlined in this chapter will help you develop robust and scalable robotics applications.

In the next chapter, we'll explore advanced ROS 2 features that are particularly useful for Physical AI applications.