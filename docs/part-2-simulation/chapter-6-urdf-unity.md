---
sidebar_label: 'Chapter 6: URDF/SDF & Unity'
title: 'Chapter 6: URDF/SDF & Unity Visualization'
---

# Chapter 6: URDF/SDF & Unity Visualization

## Robot Modeling and Visualization

This chapter covers robot modeling using URDF (Unified Robot Description Format) and SDF (Simulation Description Format), along with advanced visualization techniques. We'll explore how to create detailed robot models and visualize them in Unity for enhanced development and presentation.

### URDF vs SDF: Understanding the Differences

Both URDF and SDF are used to describe robots, but they serve different purposes:

#### URDF (Unified Robot Description Format)
- Primarily used in ROS ecosystem
- XML-based format
- Focuses on robot structure and kinematics
- Limited physics properties
- Good for kinematic chains and basic dynamics

#### SDF (Simulation Description Format)
- Used by Gazebo and Ignition
- XML-based format
- Comprehensive physics and simulation properties
- Supports multiple worlds and complex environments
- Better for detailed simulation scenarios

### Advanced URDF Modeling

#### Using Xacro for Complex Models

Xacro (XML Macros) allows you to create more maintainable and reusable URDF models:

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="humanoid_robot">
  <!-- Properties -->
  <xacro:property name="PI" value="3.1415926535897931" />
  <xacro:property name="mass_torso" value="10.0" />
  <xacro:property name="mass_head" value="2.0" />
  <xacro:property name="mass_arm" value="1.5" />
  <xacro:property name="mass_leg" value="3.0" />
  
  <!-- Materials -->
  <material name="white">
    <color rgba="1 1 1 1"/>
  </material>
  <material name="black">
    <color rgba="0 0 0 1"/>
  </material>
  <material name="gray">
    <color rgba="0.5 0.5 0.5 1"/>
  </material>
  
  <!-- Macro for creating links -->
  <xacro:macro name="simple_link" params="name mass geometry_type *geometry_origin *geometry_dimensions">
    <link name="${name}">
      <visual>
        <xacro:insert_block name="geometry_origin" />
        <geometry>
          <xacro:insert_block name="geometry_dimensions" />
        </geometry>
        <material name="white"/>
      </visual>
      <collision>
        <xacro:insert_block name="geometry_origin" />
        <geometry>
          <xacro:insert_block name="geometry_dimensions" />
        </geometry>
      </collision>
      <inertial>
        <mass value="${mass}" />
        <inertia ixx="0.1" ixy="0" ixz="0" iyy="0.1" iyz="0" izz="0.1" />
      </inertial>
    </link>
  </xacro:macro>
  
  <!-- Macro for creating joints -->
  <xacro:macro name="simple_joint" params="name type parent child xyz rpy axis">
    <joint name="${name}" type="${type}">
      <parent link="${parent}" />
      <child link="${child}" />
      <origin xyz="${xyz}" rpy="${rpy}" />
      <xacro:if value="${type != 'fixed'}">
        <axis xyz="${axis}" />
        <limit lower="${-PI/2}" upper="${PI/2}" effort="100" velocity="1.0" />
      </xacro:if>
    </joint>
  </xacro:macro>
  
  <!-- Torso -->
  <xacro:simple_link name="torso" mass="${mass_torso}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.15" length="0.5" />
  </xacro:simple_link>
  
  <!-- Head -->
  <xacro:simple_link name="head" mass="${mass_head}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <sphere radius="0.1" />
  </xacro:simple_link>
  
  <!-- Neck joint -->
  <xacro:simple_joint name="neck_joint" type="revolute" 
                      parent="torso" child="head" 
                      xyz="0 0 0.3" rpy="0 0 0" 
                      axis="0 0 1" />
  
  <!-- Left Arm -->
  <xacro:simple_link name="left_upper_arm" mass="${mass_arm}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.05" length="0.3" />
  </xacro:simple_link>
  
  <xacro:simple_link name="left_lower_arm" mass="${mass_arm}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.04" length="0.25" />
  </xacro:simple_link>
  
  <!-- Left Arm Joints -->
  <xacro:simple_joint name="left_shoulder_joint" type="revolute"
                      parent="torso" child="left_upper_arm"
                      xyz="0 0.15 0.2" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="left_elbow_joint" type="revolute"
                      parent="left_upper_arm" child="left_lower_arm"
                      xyz="0 0 -0.3" rpy="0 0 0"
                      axis="0 1 0" />
  
  <!-- Right Arm (using symmetry) -->
  <xacro:simple_link name="right_upper_arm" mass="${mass_arm}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.05" length="0.3" />
  </xacro:simple_link>
  
  <xacro:simple_link name="right_lower_arm" mass="${mass_arm}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.04" length="0.25" />
  </xacro:simple_link>
  
  <xacro:simple_joint name="right_shoulder_joint" type="revolute"
                      parent="torso" child="right_upper_arm"
                      xyz="0 -0.15 0.2" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="right_elbow_joint" type="revolute"
                      parent="right_upper_arm" child="right_lower_arm"
                      xyz="0 0 -0.3" rpy="0 0 0"
                      axis="0 1 0" />
  
  <!-- Left Leg -->
  <xacro:simple_link name="left_thigh" mass="${mass_leg}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.06" length="0.4" />
  </xacro:simple_link>
  
  <xacro:simple_link name="left_shin" mass="${mass_leg}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.05" length="0.4" />
  </xacro:simple_link>
  
  <xacro:simple_link name="left_foot" mass="0.5">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <box size="0.15 0.08 0.05" />
  </xacro:simple_link>
  
  <!-- Left Leg Joints -->
  <xacro:simple_joint name="left_hip_joint" type="revolute"
                      parent="torso" child="left_thigh"
                      xyz="0 0.08 -0.25" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="left_knee_joint" type="revolute"
                      parent="left_thigh" child="left_shin"
                      xyz="0 0 -0.4" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="left_ankle_joint" type="revolute"
                      parent="left_shin" child="left_foot"
                      xyz="0 0 -0.4" rpy="0 0 0"
                      axis="0 0 1" />
  
  <!-- Right Leg -->
  <xacro:simple_link name="right_thigh" mass="${mass_leg}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.06" length="0.4" />
  </xacro:simple_link>
  
  <xacro:simple_link name="right_shin" mass="${mass_leg}">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <cylinder radius="0.05" length="0.4" />
  </xacro:simple_link>
  
  <xacro:simple_link name="right_foot" mass="0.5">
    <origin xyz="0 0 0" rpy="0 0 0" />
    <box size="0.15 0.08 0.05" />
  </xacro:simple_link>
  
  <xacro:simple_joint name="right_hip_joint" type="revolute"
                      parent="torso" child="right_thigh"
                      xyz="0 -0.08 -0.25" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="right_knee_joint" type="revolute"
                      parent="right_thigh" child="right_shin"
                      xyz="0 0 -0.4" rpy="0 0 0"
                      axis="0 1 0" />
  
  <xacro:simple_joint name="right_ankle_joint" type="revolute"
                      parent="right_shin" child="right_foot"
                      xyz="0 0 -0.4" rpy="0 0 0"
                      axis="0 0 1" />
  
  <!-- Gazebo plugins for simulation -->
  <gazebo>
    <plugin name="gazebo_ros_control" filename="libgazebo_ros_control.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
    </plugin>
  </gazebo>
  
  <!-- Transmission definitions for actuators -->
  <transmission name="left_shoulder_trans">
    <type>transmission_interface/SimpleTransmission</type>
    <joint name="left_shoulder_joint">
      <hardwareInterface>hardware_interface/PositionJointInterface</hardwareInterface>
    </joint>
    <actuator name="left_shoulder_motor">
      <mechanicalReduction>1</mechanicalReduction>
    </actuator>
  </transmission>
  
  <transmission name="right_shoulder_trans">
    <type>transmission_interface/SimpleTransmission</type>
    <joint name="right_shoulder_joint">
      <hardwareInterface>hardware_interface/PositionJointInterface</hardwareInterface>
    </joint>
    <actuator name="right_shoulder_motor">
      <mechanicalReduction>1</mechanicalReduction>
    </actuator>
  </transmission>
  
  <!-- Add transmissions for other joints similarly -->
</robot>
```

### SDF Modeling for Simulation

SDF provides more comprehensive simulation capabilities:

```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <model name="humanoid_robot">
    <!-- Links -->
    <link name="torso">
      <pose>0 0 0.8 0 0 0</pose>
      <inertial>
        <mass>10.0</mass>
        <inertia>
          <ixx>0.3</ixx>
          <ixy>0.0</ixy>
          <ixz>0.0</ixz>
          <iyy>0.3</iyy>
          <iyz>0.0</iyz>
          <izz>0.2</izz>
        </inertia>
      </inertial>
      <visual name="torso_visual">
        <geometry>
          <box>
            <size>0.3 0.2 0.5</size>
          </box>
        </geometry>
        <material>
          <ambient>0.8 0.8 0.8 1</ambient>
          <diffuse>0.8 0.8 0.8 1</diffuse>
          <specular>0.1 0.1 0.1 1</specular>
        </material>
      </visual>
      <collision name="torso_collision">
        <geometry>
          <box>
            <size>0.3 0.2 0.5</size>
          </box>
        </geometry>
      </collision>
    </link>
    
    <!-- Sensors -->
    <link name="head">
      <pose>0 0 0.25 0 0 0</pose>
      <inertial>
        <mass>2.0</mass>
        <inertia>
          <ixx>0.01</ixx>
          <ixy>0.0</ixy>
          <ixz>0.0</ixz>
          <iyy>0.01</iyy>
          <iyz>0.0</iyz>
          <izz>0.01</izz>
        </inertia>
      </inertial>
      <visual name="head_visual">
        <geometry>
          <sphere>
            <radius>0.1</radius>
          </sphere>
        </geometry>
      </visual>
      <collision name="head_collision">
        <geometry>
          <sphere>
            <radius>0.1</radius>
          </sphere>
        </geometry>
      </collision>
      
      <!-- Camera sensor -->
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
        <plugin name="camera_controller" filename="libgazebo_ros_camera.so">
          <frame_name>head</frame_name>
          <min_depth>0.1</min_depth>
          <max_depth>100</max_depth>
        </plugin>
      </sensor>
      
      <!-- IMU sensor -->
      <sensor name="imu" type="imu">
        <always_on>true</always_on>
        <update_rate>100</update_rate>
        <plugin name="imu_controller" filename="libgazebo_ros_imu.so">
          <frame_name>head</frame_name>
        </plugin>
      </sensor>
    </link>
    
    <!-- Joints -->
    <joint name="neck_joint" type="revolute">
      <parent>torso</parent>
      <child>head</child>
      <axis>
        <xyz>0 0 1</xyz>
        <limit>
          <lower>-1.57</lower>
          <upper>1.57</upper>
          <effort>100</effort>
          <velocity>1.0</velocity>
        </limit>
      </axis>
      <pose>0 0 0.25 0 0 0</pose>
    </joint>
    
    <!-- Physics properties -->
    <static>false</static>
    
    <!-- Plugins -->
    <plugin name="humanoid_controller" filename="libhumanoid_controller.so">
      <robot_namespace>/humanoid_robot</robot_namespace>
    </plugin>
  </model>
</sdf>
```

### Unity Visualization for Robotics

Unity provides advanced visualization capabilities for robotics applications. Here's how to integrate your robot models with Unity:

#### Exporting URDF to Unity

While Unity doesn't directly support URDF, you can use tools like URDF-Importer for Unity:

1. Export your robot as COLLADA or FBX from CAD software
2. Import into Unity
3. Create a script to control the robot based on ROS messages

#### Unity Robot Controller Script

```csharp
using UnityEngine;
using System.Collections.Generic;
using RosSharp.RosBridgeClient;
using RosSharp.Messages.Std;
using RosSharp.Messages.Sensor;
using RosSharp.Messages.Geometry;

public class UnityRobotController : MonoBehaviour
{
    [Header("ROS Connection")]
    public RosSocket rosSocket;
    public string robotNamespace = "/humanoid_robot";

    [Header("Robot Joints")]
    public Transform torso;
    public Transform head;
    public Transform leftUpperArm;
    public Transform leftLowerArm;
    public Transform rightUpperArm;
    public Transform rightLowerArm;
    public Transform leftThigh;
    public Transform leftShin;
    public Transform rightThigh;
    public Transform rightShin;

    [Header("Joint Limits")]
    public float neckMinAngle = -45f;
    public float neckMaxAngle = 45f;
    public float shoulderMinAngle = -90f;
    public float shoulderMaxAngle = 90f;
    public float elbowMinAngle = 0f;
    public float elbowMaxAngle = 120f;

    private Dictionary<string, float> jointPositions = new Dictionary<string, float>();
    private bool isConnected = false;

    void Start()
    {
        // Subscribe to joint states
        rosSocket.Subscribe<JointStateMessage>(
            robotNamespace + "/joint_states",
            ReceiveJointStates
        );

        isConnected = true;
    }

    void Update()
    {
        if (isConnected)
        {
            UpdateRobotVisualization();
        }
    }

    void ReceiveJointStates(JointStateMessage jointState)
    {
        // Update joint positions from ROS message
        for (int i = 0; i < jointState.name.Length; i++)
        {
            if (i < jointState.position.Length)
            {
                jointPositions[jointState.name[i]] = Mathf.Rad2Deg * (float)jointState.position[i];
            }
        }
    }

    void UpdateRobotVisualization()
    {
        // Update each joint based on received positions
        if (jointPositions.ContainsKey("neck_joint"))
        {
            head.localRotation = Quaternion.Euler(0, 0, 
                Mathf.Clamp(jointPositions["neck_joint"], neckMinAngle, neckMaxAngle));
        }

        if (jointPositions.ContainsKey("left_shoulder_joint"))
        {
            leftUpperArm.localRotation = Quaternion.Euler(
                0, 
                Mathf.Clamp(jointPositions["left_shoulder_joint"], shoulderMinAngle, shoulderMaxAngle), 
                0);
        }

        if (jointPositions.ContainsKey("left_elbow_joint"))
        {
            leftLowerArm.localRotation = Quaternion.Euler(
                0, 
                Mathf.Clamp(jointPositions["left_elbow_joint"], elbowMinAngle, elbowMaxAngle), 
                0);
        }

        if (jointPositions.ContainsKey("right_shoulder_joint"))
        {
            rightUpperArm.localRotation = Quaternion.Euler(
                0, 
                Mathf.Clamp(jointPositions["right_shoulder_joint"], shoulderMinAngle, shoulderMaxAngle), 
                0);
        }

        if (jointPositions.ContainsKey("right_elbow_joint"))
        {
            rightLowerArm.localRotation = Quaternion.Euler(
                0, 
                Mathf.Clamp(jointPositions["right_elbow_joint"], elbowMinAngle, elbowMaxAngle), 
                0);
        }

        // Update leg joints similarly...
    }

    // Method to send commands to robot
    public void SendJointCommand(string jointName, float position)
    {
        JointTrajectoryPointMessage point = new JointTrajectoryPointMessage();
        point.positions = new double[] { position };
        point.velocities = new double[] { 0.0 };
        point.accelerations = new double[] { 0.0 };
        point.effort = new double[] { 0.0 };
        point.time_from_start = new DurationMessage(1, 0); // 1 second

        JointTrajectoryMessage trajectory = new JointTrajectoryMessage();
        trajectory.joint_names = new string[] { jointName };
        trajectory.points = new JointTrajectoryPointMessage[] { point };

        rosSocket.Publish(robotNamespace + "/joint_trajectory", trajectory);
    }
}
```

### Advanced Visualization Techniques

#### Real-time Sensor Data Visualization

```csharp
using UnityEngine;
using System.Collections.Generic;

public class SensorDataVisualizer : MonoBehaviour
{
    [Header("Visualization Settings")]
    public GameObject laserRayPrefab;
    public Color laserColor = Color.red;
    public float maxRange = 10.0f;

    private LineRenderer lineRenderer;
    private List<GameObject> laserRays = new List<GameObject>();

    void Start()
    {
        lineRenderer = GetComponent<LineRenderer>();
        if (lineRenderer == null)
        {
            lineRenderer = gameObject.AddComponent<LineRenderer>();
            lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
            lineRenderer.color = laserColor;
            lineRenderer.widthMultiplier = 0.02f;
        }
    }

    public void UpdateLaserScan(double[] ranges, double angleMin, double angleIncrement)
    {
        // Clear previous rays
        foreach (GameObject ray in laserRays)
        {
            Destroy(ray);
        }
        laserRays.Clear();

        // Create new visualization
        int numPoints = ranges.Length;
        Vector3[] points = new Vector3[numPoints + 1];
        points[0] = transform.position; // Robot position

        for (int i = 0; i < ranges.Length; i++)
        {
            double angle = angleMin + i * angleIncrement;
            float distance = (float)ranges[i];

            if (distance > maxRange || double.IsInfinity(distance))
            {
                distance = maxRange;
            }

            Vector3 point = transform.position + new Vector3(
                Mathf.Cos((float)angle) * distance,
                0,
                Mathf.Sin((float)angle) * distance
            );

            points[i + 1] = point;

            // Optionally create individual rays for better visualization
            if (i % 10 == 0) // Create every 10th ray as a separate object
            {
                GameObject ray = Instantiate(laserRayPrefab, transform.position, Quaternion.identity);
                LineRenderer rayRenderer = ray.GetComponent<LineRenderer>();
                if (rayRenderer != null)
                {
                    rayRenderer.SetPosition(0, transform.position);
                    rayRenderer.SetPosition(1, point);
                    laserRays.Add(ray);
                }
            }
        }

        lineRenderer.positionCount = points.Length;
        lineRenderer.SetPositions(points);
    }

    public void UpdateCameraFeed(Texture2D cameraImage)
    {
        // Update a material or UI element with camera feed
        Renderer renderer = GetComponent<Renderer>();
        if (renderer != null && renderer.material != null)
        {
            renderer.material.mainTexture = cameraImage;
        }
    }
}
```

### RViz Visualization

RViz remains the primary visualization tool for ROS-based robotics. Here's how to create custom RViz configurations:

```yaml
# config/humanoid_robot.rviz
Panels:
  - Class: rviz_common/Displays
    Help Height: 78
    Name: Displays
    Property Tree Widget:
      Expanded:
        - /Global Options1
        - /Status1
        - /RobotModel1
        - /TF1
        - /LaserScan1
        - /PointCloud21
        - /Camera1
      Splitter Ratio: 0.5
    Tree Height: 777
  - Class: rviz_common/Selection
    Name: Selection
  - Class: rviz_common/Tool Properties
    Expanded:
      - /2D Goal Pose1
      - /Publish Point1
    Name: Tool Properties
    Splitter Ratio: 0.5886790156364441
  - Class: rviz_common/Views
    Expanded:
      - /Current View1
    Name: Views
    Splitter Ratio: 0.5
Visualization Manager:
  Class: ""
  Displays:
    - Alpha: 0.5
      Cell Size: 1
      Class: rviz_default_plugins/Grid
      Color: 160; 160; 164
      Enabled: true
      Line Style:
        Line Width: 0.029999999329447746
        Value: Lines
      Name: Grid
      Normal Cell Count: 0
      Offset:
        X: 0
        Y: 0
        Z: 0
      Plane: XY
      Plane Cell Count: 10
      Reference Frame: <Fixed Frame>
      Value: true
    - Alpha: 1
      Class: rviz_default_plugins/RobotModel
      Collision Enabled: false
      Description File: ""
      Description Source: Topic
      Description Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Reliable
        Value: /robot_description
      Enabled: true
      Links:
        All Links Enabled: true
        Expand Joint Details: false
        Expand Link Details: false
        Expand Tree: false
        Link Tree Style: Links in Alphabetic Order
        head:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        left_foot:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        left_lower_arm:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        left_shin:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        left_thigh:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        left_upper_arm:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        right_foot:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        right_lower_arm:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        right_shin:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        right_thigh:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        right_upper_arm:
          Alpha: 1
          Show Axes: false
          Show Trail: false
        torso:
          Alpha: 1
          Show Axes: false
          Show Trail: false
      Name: RobotModel
      TF Prefix: ""
      Update Interval: 0
      Value: true
      Visual Enabled: true
    - Class: rviz_default_plugins/TF
      Enabled: true
      Frame Timeout: 15
      Frames:
        All Enabled: true
        head:
          Value: true
        left_foot:
          Value: true
        left_lower_arm:
          Value: true
        left_shin:
          Value: true
        left_thigh:
          Value: true
        left_upper_arm:
          Value: true
        right_foot:
          Value: true
        right_lower_arm:
          Value: true
        right_shin:
          Value: true
        right_thigh:
          Value: true
        right_upper_arm:
          Value: true
        right_upper_arm:
          Value: true
        torso:
          Value: true
      Marker Scale: 1
      Name: TF
      Show Arrows: true
      Show Axes: true
      Show Names: false
      Tree:
        torso:
          head:
            {}
          left_lower_arm:
            {}
          left_thigh:
            left_shin:
              left_foot:
                {}
          left_upper_arm:
            {}
          right_lower_arm:
            {}
          right_thigh:
            right_shin:
              right_foot:
                {}
          right_upper_arm:
            {}
      Update Interval: 0
      Value: true
    - Alpha: 1
      Autocompute Intensity Bounds: true
      Autocompute Value Bounds:
        Max Value: 10
        Min Value: -10
        Value: true
      Axis: Z
      Channel Name: intensity
      Class: rviz_default_plugins/LaserScan
      Color: 255; 255; 255
      Color Transformer: Intensity
      Decay Time: 0
      Enabled: true
      Invert Rainbow: false
      Max Color: 255; 255; 255
      Max Intensity: 0
      Min Color: 0; 0; 0
      Min Intensity: 0
      Name: LaserScan
      Position Transformer: XYZ
      Queue Size: 10
      Selectable: true
      Size (Pixels): 3
      Size (m): 0.009999999776482582
      Style: Flat Squares
      Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Best Effort
        Value: /scan
      Use Fixed Frame: true
      Use rainbow: true
      Value: true
    - Class: rviz_default_plugins/Camera
      Enabled: true
      Image Rendering: background and overlay
      Name: Camera
      Overlay Alpha: 0.5
      Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Best Effort
        Value: /camera/image_raw
      Value: true
      Visibility:
        Grid: true
        LaserScan: true
        RobotModel: true
        TF: true
        Value: true
      Zoom Factor: 1
  Enabled: true
  Global Options:
    Background Color: 48; 48; 48
    Fixed Frame: torso
    Frame Rate: 30
  Name: root
  Tools:
    - Class: rviz_default_plugins/Interact
      Hide Inactive Objects: true
    - Class: rviz_default_plugins/MoveCamera
    - Class: rviz_default_plugins/Select
    - Class: rviz_default_plugins/FocusCamera
    - Class: rviz_default_plugins/Measure
    - Class: rviz_default_plugins/SetInitialPose
      Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Reliable
        Value: /initialpose
    - Class: rviz_default_plugins/SetGoal
      Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Reliable
        Value: /goal_pose
    - Class: rviz_default_plugins/PublishPoint
      Single click: true
      Topic:
        Depth: 5
        Durability Policy: Volatile
        History Policy: Keep Last
        Reliability Policy: Reliable
        Value: /clicked_point
  Transformation:
    Current:
      Class: rviz_default_plugins/TF
  Value: true
  Views:
    Current:
      Class: rviz_default_plugins/Orbit
      Distance: 10
      Enable Stereo Rendering:
        Stereo Eye Separation: 0.05999999865889549
        Stereo Focal Distance: 1
        Swap Stereo Eyes: false
        Value: false
      Focal Point:
        X: 0
        Y: 0
        Z: 0
      Focal Shape Fixed Size: true
      Focal Shape Size: 0.05000000074505806
      Invert Z Axis: false
      Name: Current View
      Near Clip Distance: 0.009999999776482582
      Pitch: 0.5
      Target Frame: <Fixed Frame>
      Value: Orbit (rviz)
      Yaw: 0.5
    Saved: ~
Window Geometry:
  Camera:
    collapsed: false
  Displays:
    collapsed: false
  Height: 1025
  Hide Left Dock: false
  Hide Right Dock: false
  QMainWindow State: 000000ff00000000fd000000040000000000000156000003a7fc0200000008fb0000001200530065006c0065006300740069006f006e00000001e10000009b0000005c00fffffffb0000001e0054006f006f006c002000500072006f007000650072007400690065007302000001ed000001df00000185000000a3fb000000120056006900650077007300200054006f006f02000001df000002110000018500000122fb000000200054006f006f006c002000500072006f0070006500720074006900650073003203000002880000011d000002210000017afb000000100044006900730070006c006100790073010000003d000003a7000000c900fffffffb0000002000730065006c0065006300740069006f006e00200062007500660066006500720200000138000000aa0000023a00000294fb00000014005700690064006500530074006500720065006f02000000e6000000d2000003ee0000030bfb0000000c004b0069006e0065006300740200000186000001060000030c00000261000000010000010f000003a7fc0200000003fb0000001e0054006f006f006c002000500072006f00700065007200740069006500730100000041000000780000000000000000fb0000000a00560069006500770073010000003d000003a7000000a400fffffffb0000001200530065006c0065006300740069006f006e010000025a000000b200000000000000000000000200000490000000a9fc0100000001fb0000000a00560069006500770073030000004e00000080000002e10000019700000003000004420000003efc0100000002fb0000000800540069006d00650100000000000004420000000000000000fb0000000800540069006d00650100000000000004500000000000000000000003a3000003a700000004000000040000000800000008fc0000000100000002000000010000000a0054006f006f006c00730100000000ffffffff0000000000000000
  Selection:
    collapsed: false
  Tool Properties:
    collapsed: false
  Views:
    collapsed: false
  Width: 1853
  X: 67
  Y: 27
```

### Best Practices for Visualization

1. **Consistent Coordinate Frames**: Ensure all visualization tools use the same coordinate system
2. **Real-time Performance**: Optimize visualization for real-time display
3. **Multi-Sensor Fusion**: Combine different sensor data for comprehensive visualization
4. **Interactive Controls**: Allow users to manipulate views and parameters
5. **Documentation**: Maintain clear documentation of visualization configurations

### Summary

Robot modeling and visualization are essential for developing and debugging Physical AI systems. Whether using URDF/SDF for simulation or Unity for advanced visualization, proper modeling ensures accurate representation of your robot's capabilities and limitations. Effective visualization tools help you understand system behavior and communicate results to others.

In the next chapter, we'll explore the NVIDIA Isaac Sim platform for advanced robotics simulation.