---
sidebar_label: 'Chapter 5: Gazebo Simulation'
title: 'Chapter 5: Robot Simulation with Gazebo'
---

# Chapter 5: Robot Simulation with Gazebo

## Introduction to Robot Simulation

Simulation is a critical component of Physical AI development, allowing you to test algorithms, validate designs, and train systems before deploying on real hardware. This chapter covers robot simulation using Gazebo, a powerful physics-based simulation environment.

### Why Simulation Matters for Physical AI

Simulation offers several advantages for Physical AI development:

- **Safety**: Test dangerous scenarios without risk to hardware or humans
- **Cost-effectiveness**: Reduce hardware costs and prototyping time
- **Repeatability**: Exact reproduction of experimental conditions
- **Speed**: Accelerate learning and testing processes
- **Scalability**: Test multiple scenarios simultaneously

### Gazebo Architecture

Gazebo consists of several key components:

1. **Physics Engine**: Provides realistic physics simulation (ODE, Bullet, Simbody)
2. **Sensor Simulation**: Models various sensors (cameras, lidars, IMUs, etc.)
3. **Rendering Engine**: Provides visual rendering and GUI
4. **Plugin System**: Extensible architecture for custom behaviors
5. **Transport Layer**: Efficient inter-process communication

### Installing Gazebo

For ROS 2 Humble, install Gazebo Garden:

```bash
sudo apt update
sudo apt install ros-humble-gazebo-*
sudo apt install gazebo
```

### Creating a Simple Robot Model

Robot models in Gazebo are defined using URDF (Unified Robot Description Format) or SDF (Simulation Description Format).

#### URDF Robot Model

Here's a complete example of a differential drive robot:

```xml
<?xml version="1.0"?>
<robot name="diff_drive_robot" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <!-- Constants -->
  <xacro:property name="PI" value="3.1415926535897931" />
  
  <!-- Base Properties -->
  <xacro:property name="base_mass" value="10.0" />
  <xacro:property name="base_radius" value="0.20" />
  <xacro:property name="base_length" value="0.16" />
  
  <!-- Wheel Properties -->
  <xacro:property name="wheel_mass" value="2.0" />
  <xacro:property name="wheel_radius" value="0.08" />
  <xacro:property name="wheel_width" value="0.04" />
  <xacro:property name="wheel_offset_x" value="0.0" />
  <xacro:property name="wheel_offset_y" value="0.18" />
  <xacro:property name="wheel_offset_z" value="-0.05" />
  
  <!-- Materials -->
  <material name="blue">
    <color rgba="0.0 0.0 0.8 1.0"/>
  </material>
  <material name="black">
    <color rgba="0.0 0.0 0.0 1.0"/>
  </material>
  <material name="white">
    <color rgba="1.0 1.0 1.0 1.0"/>
  </material>
  
  <!-- Base Link -->
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder radius="${base_radius}" length="${base_length}"/>
      </geometry>
      <material name="white"/>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="${base_radius}" length="${base_length}"/>
      </geometry>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </collision>
    <inertial>
      <mass value="${base_mass}"/>
      <inertia 
        ixx="${base_mass / 12.0 * (3*base_radius*base_radius + base_length*base_length)}" 
        ixy="0.0" ixz="0.0"
        iyy="${base_mass / 12.0 * (3*base_radius*base_radius + base_length*base_length)}" 
        iyz="0.0"
        izz="${base_mass / 2.0 * (base_radius * base_radius)}"/>
    </inertial>
  </link>
  
  <!-- Left Wheel -->
  <joint name="left_wheel_joint" type="continuous">
    <parent link="base_link"/>
    <child link="left_wheel_link"/>
    <origin xyz="${wheel_offset_x} ${wheel_offset_y} ${wheel_offset_z}" rpy="${-PI/2} 0 0"/>
    <axis xyz="0 0 1"/>
  </joint>
  
  <link name="left_wheel_link">
    <visual>
      <geometry>
        <cylinder radius="${wheel_radius}" length="${wheel_width}"/>
      </geometry>
      <material name="black"/>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="${wheel_radius}" length="${wheel_width}"/>
      </geometry>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </collision>
    <inertial>
      <mass value="${wheel_mass}"/>
      <inertia 
        ixx="${wheel_mass / 12.0 * (3*wheel_radius*wheel_radius + wheel_width*wheel_width)}" 
        ixy="0.0" ixz="0.0"
        iyy="${wheel_mass / 12.0 * (3*wheel_radius*wheel_radius + wheel_width*wheel_width)}" 
        iyz="0.0"
        izz="${wheel_mass / 2.0 * (wheel_radius * wheel_radius)}"/>
    </inertial>
  </link>
  
  <!-- Right Wheel -->
  <joint name="right_wheel_joint" type="continuous">
    <parent link="base_link"/>
    <child link="right_wheel_link"/>
    <origin xyz="${wheel_offset_x} ${-wheel_offset_y} ${wheel_offset_z}" rpy="${-PI/2} 0 0"/>
    <axis xyz="0 0 1"/>
  </joint>
  
  <link name="right_wheel_link">
    <visual>
      <geometry>
        <cylinder radius="${wheel_radius}" length="${wheel_width}"/>
      </geometry>
      <material name="black"/>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="${wheel_radius}" length="${wheel_width}"/>
      </geometry>
      <origin xyz="0 0 0" rpy="0 0 0"/>
    </collision>
    <inertial>
      <mass value="${wheel_mass}"/>
      <inertia 
        ixx="${wheel_mass / 12.0 * (3*wheel_radius*wheel_radius + wheel_width*wheel_width)}" 
        ixy="0.0" ixz="0.0"
        iyy="${wheel_mass / 12.0 * (3*wheel_radius*wheel_radius + wheel_width*wheel_width)}" 
        iyz="0.0"
        izz="${wheel_mass / 2.0 * (wheel_radius * wheel_radius)}"/>
    </inertial>
  </link>
  
  <!-- Gazebo Plugins -->
  <gazebo>
    <plugin name="diff_drive" filename="libgazebo_ros_diff_drive.so">
      <ros>
        <namespace>/diff_drive_robot</namespace>
        <remapping>cmd_vel:=cmd_vel</remapping>
        <remapping>odom:=odom</remapping>
      </ros>
      <update_rate>30</update_rate>
      <left_joint>left_wheel_joint</left_joint>
      <right_joint>right_wheel_joint</right_joint>
      <wheel_separation>0.36</wheel_separation>
      <wheel_diameter>0.16</wheel_diameter>
      <max_wheel_torque>20</max_wheel_torque>
      <max_wheel_acceleration>1.0</max_wheel_acceleration>
      <publish_odom>true</publish_odom>
      <publish_odom_tf>true</publish_odom_tf>
      <publish_wheel_tf>true</publish_wheel_tf>
      <odometry_frame>odom</odometry_frame>
      <robot_base_frame>base_link</robot_base_frame>
    </plugin>
  </gazebo>
  
  <!-- Camera Sensor -->
  <gazebo reference="base_link">
    <sensor name="camera" type="camera">
      <always_on>true</always_on>
      <update_rate>30</update_rate>
      <camera name="head_camera">
        <horizontal_fov>1.047</horizontal_fov>
        <image>
          <width>640</width>
          <height>480</height>
          <format>R8G8B8</format>
        </image>
        <clip>
          <near>0.1</near>
          <far>100</far>
        </clip>
      </camera>
      <plugin name="camera_plugin" filename="libgazebo_ros_camera.so">
        <ros>
          <namespace>/diff_drive_robot</namespace>
          <remapping>~/image_raw:=camera/image_raw</remapping>
          <remapping>~/camera_info:=camera/camera_info</remapping>
        </ros>
        <camera_name>camera</camera_name>
        <frame_name>camera_link</frame_name>
        <hack_baseline>0.07</hack_baseline>
        <distortion_k1>0.0</distortion_k1>
        <distortion_k2>0.0</distortion_k2>
        <distortion_k3>0.0</distortion_k3>
        <distortion_t1>0.0</distortion_t1>
        <distortion_t2>0.0</distortion_t2>
      </plugin>
    </sensor>
  </gazebo>
  
  <!-- IMU Sensor -->
  <gazebo reference="base_link">
    <sensor name="imu_sensor" type="imu">
      <always_on>true</always_on>
      <update_rate>100</update_rate>
      <imu>
        <angular_velocity>
          <x>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>2e-4</stddev>
            </noise>
          </x>
          <y>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>2e-4</stddev>
            </noise>
          </y>
          <z>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>2e-4</stddev>
            </noise>
          </z>
        </angular_velocity>
        <linear_acceleration>
          <x>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>1.7e-2</stddev>
            </noise>
          </x>
          <y>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>1.7e-2</stddev>
            </noise>
          </y>
          <z>
            <noise type="gaussian">
              <mean>0.0</mean>
              <stddev>1.7e-2</stddev>
            </noise>
          </z>
        </linear_acceleration>
      </imu>
      <plugin name="imu_plugin" filename="libgazebo_ros_imu.so">
        <ros>
          <namespace>/diff_drive_robot</namespace>
          <remapping>~/out:=imu/data</remapping>
        </ros>
        <frame_name>base_link</frame_name>
        <initial_orientation_as_reference>false</initial_orientation_as_reference>
      </plugin>
    </sensor>
  </gazebo>
</robot>
```

### Creating a Gazebo World

Create a world file to define the simulation environment:

```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <world name="physical_ai_world">
    <!-- Physics -->
    <physics name="1ms" type="ode">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1.0</real_time_factor>
      <real_time_update_rate>1000.0</real_time_update_rate>
      <gravity>0 0 -9.8</gravity>
    </physics>
    
    <!-- Lighting -->
    <light name="sun" type="directional">
      <cast_shadows>true</cast_shadows>
      <pose>0 0 10 0 0 0</pose>
      <diffuse>0.8 0.8 0.8 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
      <attenuation>
        <range>1000</range>
        <constant>0.9</constant>
        <linear>0.01</linear>
        <quadratic>0.001</quadratic>
      </attenuation>
      <direction>-0.6 0.4 -0.8</direction>
    </light>
    
    <!-- Ground Plane -->
    <include>
      <uri>model://ground_plane</uri>
    </include>
    
    <!-- Sky -->
    <include>
      <uri>model://sun</uri>
    </include>
    
    <!-- Objects in the environment -->
    <model name="table">
      <pose>2 0 0.5 0 0 0</pose>
      <link name="link">
        <collision name="collision">
          <geometry>
            <box>
              <size>1 0.8 0.8</size>
            </box>
          </geometry>
        </collision>
        <visual name="visual">
          <geometry>
            <box>
              <size>1 0.8 0.8</size>
            </box>
          </geometry>
          <material>
            <ambient>0.8 0.6 0.4 1</ambient>
            <diffuse>0.8 0.6 0.4 1</diffuse>
            <specular>0.1 0.1 0.1 1</specular>
          </material>
        </visual>
        <inertial>
          <mass>10</mass>
          <inertia>
            <ixx>1</ixx>
            <ixy>0</ixy>
            <ixz>0</ixz>
            <iyy>1</iyy>
            <iyz>0</iyz>
            <izz>1</izz>
          </inertia>
        </inertial>
      </link>
    </model>
    
    <!-- Place our robot in the world -->
    <include>
      <uri>model://diff_drive_robot</uri>
      <pose>0 0 0.1 0 0 0</pose>
    </include>
  </world>
</sdf>
```

### Launching Simulation

Create a launch file to start Gazebo with your robot:

```python
# launch/gazebo_simulation.launch.py
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare launch arguments
    world_arg = DeclareLaunchArgument(
        'world',
        default_value='physical_ai_world.sdf',
        description='Choose one of the world files from `/my_robot_gazebo/worlds`'
    )
    
    # Launch Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            ])
        ]),
        launch_arguments={
            'world': PathJoinSubstitution([
                FindPackageShare('my_robot_gazebo'),
                'worlds',
                LaunchConfiguration('world')
            ])
        }.items()
    )
    
    # Spawn robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'diff_drive_robot',
            '-x', '0',
            '-y', '0',
            '-z', '0.1'
        ],
        output='screen'
    )
    
    # Robot state publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='both',
        parameters=[
            {'use_sim_time': True}
        ]
    )
    
    return LaunchDescription([
        world_arg,
        gazebo,
        spawn_entity,
        robot_state_publisher
    ])
```

### Controlling the Robot in Simulation

Create a controller to drive the robot:

```python
#!/usr/bin/env python3

"""
Simple teleoperation node for simulated robot
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys, termios, tty, select, os


class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_node')
        
        # Publisher for velocity commands
        self.cmd_vel_pub = self.create_publisher(Twist, '/diff_drive_robot/cmd_vel', 10)
        
        # Timer for keyboard polling
        self.poll_timer = self.create_timer(0.1, self.poll_keyboard)
        
        # Movement parameters
        self.linear_speed = 0.5  # m/s
        self.angular_speed = 1.0  # rad/s
        
        self.get_logger().info('Teleoperation node started')
        self.get_logger().info('Use WASD keys to control the robot:')
        self.get_logger().info('W: forward, S: backward, A: turn left, D: turn right')
        self.get_logger().info('Q: quit')

    def poll_keyboard(self):
        """Poll keyboard input and send commands."""
        if select.select([sys.stdin], [], [], 0)[0] == [sys.stdin]:
            key = sys.stdin.read(1)
            
            twist = Twist()
            
            if key == 'w':
                twist.linear.x = self.linear_speed
                twist.angular.z = 0.0
            elif key == 's':
                twist.linear.x = -self.linear_speed
                twist.angular.z = 0.0
            elif key == 'a':
                twist.linear.x = 0.0
                twist.angular.z = self.angular_speed
            elif key == 'd':
                twist.linear.x = 0.0
                twist.angular.z = -self.angular_speed
            elif key == 'q':
                self.get_logger().info('Quitting...')
                raise KeyboardInterrupt
            else:
                # Stop if no valid key pressed
                twist.linear.x = 0.0
                twist.angular.z = 0.0
            
            # Publish command
            self.cmd_vel_pub.publish(twist)
            
            # Echo the command
            self.get_logger().info(f'Linear: {twist.linear.x:.2f}, Angular: {twist.angular.z:.2f}', throttle_duration_sec=0.5)

    def setup_term(self):
        """Setup terminal for non-blocking input."""
        self.old_settings = termios.tcgetattr(sys.stdin)
        tty.cbreak(sys.stdin.fileno())

    def restore_term(self):
        """Restore terminal settings."""
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.old_settings)


def main(args=None):
    # Setup terminal
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    tty.cbreak(sys.stdin.fileno())
    
    try:
        rclpy.init(args=args)
        node = TeleopNode()
        
        try:
            rclpy.spin(node)
        except KeyboardInterrupt:
            pass
        finally:
            node.destroy_node()
    finally:
        # Restore terminal settings
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Advanced Simulation Techniques

#### Domain Randomization

Domain randomization helps improve sim-to-real transfer by varying simulation parameters:

```python
import random
from gazebo_msgs.srv import SetPhysicsProperties
from std_srvs.srv import Empty


class DomainRandomizer:
    def __init__(self, node):
        self.node = node
        self.set_physics_client = node.create_client(SetPhysicsProperties, '/gazebo/set_physics_properties')
        self.pause_physics_client = node.create_client(Empty, '/gazebo/pause_physics')
        self.unpause_physics_client = node.create_client(Empty, '/gazebo/unpause_physics')
        
    def randomize_environment(self):
        """Randomize physics properties for domain randomization."""
        # Pause physics
        self.pause_physics_client.call_async(Empty.Request())
        
        # Randomize physics properties
        gravity = [0, 0, -random.uniform(9.5, 10.1)]  # Random gravity
        ode_config = {
            'auto_disable_bodies': False,
            'sor_pgs_precon_iters': random.randint(1, 3),
            'sor_pgs_iters': random.randint(20, 100),
            'sor_pgs_w': random.uniform(1.0, 1.5),
            'contact_surface_layer': random.uniform(0.001, 0.01),
            'contact_max_correcting_vel': random.uniform(1.0, 10.0),
            'cfm': random.uniform(0.0, 0.01),
            'erp': random.uniform(0.1, 0.9),
            'max_contacts': random.randint(10, 20)
        }
        
        # Set new physics properties
        req = SetPhysicsProperties.Request()
        req.time_step = random.uniform(0.001, 0.01)
        req.max_step_size = req.time_step
        req.ode_config = ode_config
        
        # Resume physics
        self.unpause_physics_client.call_async(Empty.Request())
```

#### Sensor Noise Modeling

Accurately modeling sensor noise is crucial for realistic simulation:

```python
import numpy as np
from sensor_msgs.msg import LaserScan, Image
import cv2
from cv_bridge import CvBridge


class SensorNoiseModel:
    def __init__(self):
        self.cv_bridge = CvBridge()
    
    def add_noise_to_laserscan(self, scan_msg):
        """Add realistic noise to laser scan data."""
        # Convert to numpy array
        ranges = np.array(scan_msg.ranges)
        
        # Add Gaussian noise
        noise_std = 0.02  # 2cm standard deviation
        noise = np.random.normal(0, noise_std, ranges.shape)
        
        # Apply noise only to valid measurements (not inf/nan)
        valid_mask = np.isfinite(ranges)
        ranges[valid_mask] += noise[valid_mask]
        
        # Ensure ranges are positive
        ranges = np.maximum(ranges, scan_msg.range_min)
        
        # Update message
        scan_msg.ranges = ranges.tolist()
        return scan_msg
    
    def add_noise_to_image(self, image_msg):
        """Add realistic noise to camera image."""
        # Convert ROS image to OpenCV
        cv_image = self.cv_bridge.imgmsg_to_cv2(image_msg, desired_encoding='bgr8')
        
        # Add Gaussian noise
        gaussian_noise = np.random.normal(0, 25, cv_image.shape).astype(np.uint8)
        cv_image_with_noise = cv2.add(cv_image, gaussian_noise)
        
        # Add salt and pepper noise
        prob = 0.005  # 0.5% probability
        mask = np.random.rand(*cv_image.shape[:2]) < prob
        cv_image_with_noise[mask] = 0 if np.random.rand() < 0.5 else 255
        
        # Convert back to ROS image
        noisy_image_msg = self.cv_bridge.cv2_to_imgmsg(cv_image_with_noise, encoding='bgr8')
        noisy_image_msg.header = image_msg.header
        
        return noisy_image_msg
```

### Best Practices for Simulation

1. **Validate Against Reality**: Regularly compare simulation results with real-world data
2. **Model Uncertainty**: Include realistic noise and uncertainty in sensors
3. **Efficient Physics**: Balance accuracy with computational efficiency
4. **Scenario Variation**: Test across diverse environments and conditions
5. **Debugging Tools**: Use visualization and logging to understand system behavior

### Summary

Gazebo provides a powerful platform for simulating Physical AI systems, allowing you to develop and test complex robotics applications in a safe and controlled environment. By mastering simulation techniques, you can accelerate your development process and improve the robustness of your Physical AI systems.

In the next chapter, we'll explore more advanced modeling techniques and visualization tools.