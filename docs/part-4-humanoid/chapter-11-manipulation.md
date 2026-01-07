---
sidebar_label: 'Chapter 11: Manipulation & Natural Interaction'
title: 'Chapter 11: Manipulation & Natural Interaction'
---

# Chapter 11: Manipulation & Natural Interaction

## Humanoid Robot Manipulation

Humanoid robots excel at manipulation tasks due to their anthropomorphic design. This chapter covers advanced manipulation techniques and natural human-robot interaction methods.

### Anthropomorphic Manipulation

Humanoid robots have arms and hands designed to mimic human manipulation capabilities:

- **Dexterous Hands**: Multi-fingered hands for fine manipulation
- **Flexible Arms**: Multiple DOF arms for reaching and positioning
- **Bimanual Coordination**: Using both hands together
- **Whole-Body Manipulation**: Coordinating arms with torso and legs

### Grasp Planning and Execution

Grasp planning involves determining how to grasp an object considering its geometry, properties, and task requirements.

```python
#!/usr/bin/env python3

"""
Grasp Planning for Humanoid Robots
"""

import numpy as np
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose, Point, Vector3
from visualization_msgs.msg import Marker, MarkerArray
from sensor_msgs.msg import PointCloud2
from std_msgs.msg import ColorRGBA
import open3d as o3d
from scipy.spatial.transform import Rotation as R


class GraspPlanner(Node):
    def __init__(self):
        super().__init__('grasp_planner')
        
        # Create subscribers
        self.pointcloud_sub = self.create_subscription(
            PointCloud2,
            '/camera/depth/color/points',
            self.pointcloud_callback,
            10
        )
        
        # Create publishers
        self.grasp_poses_pub = self.create_publisher(Pose, '/grasp_pose', 10)
        self.visualization_pub = self.create_publisher(MarkerArray, '/grasp_visualization', 10)
        
        # Initialize parameters
        self.hand_approach_distance = 0.1  # meters
        self.grasp_width_range = (0.02, 0.15)  # meters
        self.finger_length = 0.08  # meters
        
        # Store point cloud data
        self.point_cloud = None
        self.object_mesh = None
        
        self.get_logger().info('Grasp Planner initialized')

    def pointcloud_callback(self, msg):
        """Process incoming point cloud data."""
        try:
            # Convert PointCloud2 to numpy array
            points = self.pointcloud2_to_array(msg)
            
            # Process point cloud to identify objects
            objects = self.identify_objects(points)
            
            # Plan grasps for each object
            for obj in objects:
                grasp_poses = self.plan_grasps(obj)
                
                # Visualize grasps
                self.visualize_grasps(grasp_poses, obj['centroid'])
                
                # Select best grasp
                best_grasp = self.select_best_grasp(grasp_poses, obj)
                
                if best_grasp:
                    # Publish the best grasp
                    self.grasp_poses_pub.publish(best_grasp)
                    self.get_logger().info(f'Published grasp pose for object at {obj["centroid"]}')
        
        except Exception as e:
            self.get_logger().error(f'Error in point cloud processing: {e}')

    def pointcloud2_to_array(self, cloud_msg):
        """Convert PointCloud2 message to numpy array."""
        import sensor_msgs.point_cloud2 as pc2
        
        points_list = []
        for point in pc2.read_points(cloud_msg, skip_nans=True, field_names=("x", "y", "z")):
            points_list.append([point[0], point[1], point[2]])
        
        return np.array(points_list)

    def identify_objects(self, points):
        """Identify objects in the point cloud."""
        # Use clustering to identify separate objects
        from sklearn.cluster import DBSCAN
        
        # Perform clustering
        clustering = DBSCAN(eps=0.05, min_samples=50).fit(points)
        labels = clustering.labels_
        
        objects = []
        unique_labels = set(labels)
        
        for label in unique_labels:
            if label == -1:  # Noise points
                continue
            
            # Get points belonging to this cluster
            obj_points = points[labels == label]
            
            # Calculate object properties
            centroid = np.mean(obj_points, axis=0)
            size = np.std(obj_points, axis=0)
            
            # Create object representation
            obj = {
                'points': obj_points,
                'centroid': centroid,
                'size': size,
                'mesh': self.create_mesh_from_points(obj_points)
            }
            
            objects.append(obj)
        
        return objects

    def create_mesh_from_points(self, points):
        """Create a mesh representation from point cloud."""
        # Convert to Open3D point cloud
        pcd = o3d.geometry.PointCloud()
        pcd.points = o3d.utility.Vector3dVector(points)
        
        # Estimate normals
        pcd.estimate_normals()
        
        # Create mesh using Poisson reconstruction
        try:
            mesh, densities = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd, depth=8)
            return mesh
        except:
            # If Poisson fails, create a convex hull
            return pcd.compute_convex_hull()[0]

    def plan_grasps(self, obj):
        """Plan potential grasps for an object."""
        grasps = []
        
        # Get object properties
        mesh = obj['mesh']
        centroid = obj['centroid']
        
        # Get surface points for grasp candidates
        surface_points = np.asarray(mesh.vertices)
        
        # Sample points on the surface
        step = max(1, len(surface_points) // 100)  # Limit to 100 points
        for i in range(0, len(surface_points), step):
            point = surface_points[i]
            
            # Calculate normal at this point
            normal = self.calculate_surface_normal(mesh, point)
            
            # Generate grasp poses
            grasp_poses = self.generate_grasp_poses(point, normal, centroid)
            
            # Evaluate each grasp
            for grasp_pose in grasp_poses:
                quality = self.evaluate_grasp_quality(grasp_pose, obj)
                
                if quality > 0.5:  # Threshold for acceptable grasp
                    grasps.append({
                        'pose': grasp_pose,
                        'quality': quality,
                        'contact_points': self.calculate_contact_points(grasp_pose, obj)
                    })
        
        # Sort grasps by quality
        grasps.sort(key=lambda x: x['quality'], reverse=True)
        
        return grasps

    def calculate_surface_normal(self, mesh, point):
        """Calculate surface normal at a given point."""
        # Find nearest vertex in mesh
        vertices = np.asarray(mesh.vertices)
        distances = np.linalg.norm(vertices - point, axis=1)
        nearest_idx = np.argmin(distances)
        
        # Get normal from mesh
        normals = np.asarray(mesh.vertex_normals)
        return normals[nearest_idx]

    def generate_grasp_poses(self, contact_point, surface_normal, object_centroid):
        """Generate potential grasp poses."""
        poses = []
        
        # Approach direction (opposite to surface normal)
        approach_dir = -surface_normal
        approach_dir = approach_dir / np.linalg.norm(approach_dir)
        
        # Calculate grasp position (slightly away from surface)
        grasp_pos = contact_point + approach_dir * self.hand_approach_distance
        
        # Generate orientations for grasp
        # Try multiple orientations around the approach axis
        for angle in np.linspace(0, 2*np.pi, 8):  # 8 orientations
            # Create rotation matrix
            # Use Gram-Schmidt to create orthogonal basis
            u = approach_dir
            if abs(u[2]) < 0.9:
                v = np.cross(u, np.array([0, 0, 1]))
            else:
                v = np.cross(u, np.array([1, 0, 0]))
            v = v / np.linalg.norm(v)
            w = np.cross(u, v)
            
            # Rotate around approach axis
            rotation_matrix = np.eye(3)
            rotation_matrix[:, 0] = u
            rotation_matrix[:, 1] = v * np.cos(angle) + w * np.sin(angle)
            rotation_matrix[:, 2] = -v * np.sin(angle) + w * np.cos(angle)
            
            # Convert to quaternion
            rotation = R.from_matrix(rotation_matrix)
            quat = rotation.as_quat()  # [x, y, z, w]
            
            # Create pose
            pose = Pose()
            pose.position.x = float(grasp_pos[0])
            pose.position.y = float(grasp_pos[1])
            pose.position.z = float(grasp_pos[2])
            pose.orientation.x = float(quat[0])
            pose.orientation.y = float(quat[1])
            pose.orientation.z = float(quat[2])
            pose.orientation.w = float(quat[3])
            
            poses.append(pose)
        
        return poses

    def evaluate_grasp_quality(self, grasp_pose, obj):
        """Evaluate the quality of a grasp."""
        # This is a simplified quality evaluation
        # In practice, this would involve physics simulation
        
        # Factors affecting grasp quality:
        # 1. Force closure (ability to resist forces)
        # 2. Grasp stability
        # 3. Accessibility
        # 4. Object properties
        
        quality = 0.0
        
        # Check if grasp is near object centroid (more stable)
        grasp_pos = np.array([
            grasp_pose.position.x,
            grasp_pose.position.y,
            grasp_pose.position.z
        ])
        centroid = obj['centroid']
        
        dist_to_centroid = np.linalg.norm(grasp_pos - centroid)
        if dist_to_centroid < np.linalg.norm(obj['size']):
            quality += 0.3
        
        # Check if grasp orientation is favorable
        # Prefer grasps aligned with object's principal axes
        size = obj['size']
        if size[2] > size[0] and size[2] > size[1]:
            # Tall object - prefer vertical grasp
            grasp_orientation = R.from_quat([
                grasp_pose.orientation.x,
                grasp_pose.orientation.y,
                grasp_pose.orientation.z,
                grasp_pose.orientation.w
            ])
            z_axis = grasp_orientation.apply(np.array([0, 0, 1]))
            if abs(z_axis[2]) > 0.8:  # Aligned with vertical
                quality += 0.3
        
        # Check accessibility (simplified)
        quality += 0.2  # Base accessibility score
        
        # Check object size vs hand capacity
        obj_size = np.max(obj['size'])
        if self.grasp_width_range[0] <= obj_size <= self.grasp_width_range[1]:
            quality += 0.2
        
        return min(quality, 1.0)  # Clamp to [0, 1]

    def calculate_contact_points(self, grasp_pose, obj):
        """Calculate contact points for a grasp."""
        # Simplified contact point calculation
        # In reality, this would involve hand-object intersection
        grasp_pos = np.array([
            grasp_pose.position.x,
            grasp_pose.position.y,
            grasp_pose.position.z
        ])
        
        # Find nearest points to grasp position
        points = obj['points']
        distances = np.linalg.norm(points - grasp_pos, axis=1)
        nearest_indices = np.argsort(distances)[:4]  # Top 4 nearest points
        
        return points[nearest_indices]

    def select_best_grasp(self, grasps, obj):
        """Select the best grasp from candidates."""
        if not grasps:
            return None
        
        # For now, return the highest quality grasp
        # In practice, you might consider multiple factors
        best_grasp = max(grasps, key=lambda x: x['quality'])
        
        return best_grasp['pose']

    def visualize_grasps(self, grasps, object_centroid):
        """Visualize grasp candidates."""
        marker_array = MarkerArray()
        
        for i, grasp in enumerate(grasps[:5]):  # Visualize top 5 grasps
            # Create arrow marker for grasp pose
            marker = Marker()
            marker.header.frame_id = 'camera_link'  # or appropriate frame
            marker.header.stamp = self.get_clock().now().to_msg()
            marker.ns = 'grasps'
            marker.id = i
            marker.type = Marker.ARROW
            marker.action = Marker.ADD
            
            # Set position
            marker.pose.position.x = grasp['pose'].position.x
            marker.pose.position.y = grasp['pose'].position.y
            marker.pose.position.z = grasp['pose'].position.z
            marker.pose.orientation = grasp['pose'].orientation
            
            # Set scale (shaft diameter, head diameter, head length)
            marker.scale.x = 0.02  # Shaft diameter
            marker.scale.y = 0.04  # Head diameter
            marker.scale.z = 0.06  # Head length
            
            # Set color based on quality
            quality = grasp['quality']
            marker.color.r = 1.0 - quality  # Red for low quality
            marker.color.g = quality      # Green for high quality
            marker.color.b = 0.0
            marker.color.a = 0.8
            
            marker_array.markers.append(marker)
        
        # Also visualize object centroid
        centroid_marker = Marker()
        centroid_marker.header.frame_id = 'camera_link'
        centroid_marker.header.stamp = self.get_clock().now().to_msg()
        centroid_marker.ns = 'object_centroids'
        centroid_marker.id = 0
        centroid_marker.type = Marker.SPHERE
        centroid_marker.action = Marker.ADD
        
        centroid_marker.pose.position.x = float(object_centroid[0])
        centroid_marker.pose.position.y = float(object_centroid[1])
        centroid_marker.pose.position.z = float(object_centroid[2])
        centroid_marker.pose.orientation.w = 1.0
        
        centroid_marker.scale.x = 0.05
        centroid_marker.scale.y = 0.05
        centroid_marker.scale.z = 0.05
        
        centroid_marker.color.r = 1.0
        centroid_marker.color.g = 1.0
        centroid_marker.color.b = 0.0
        centroid_marker.color.a = 0.8
        
        marker_array.markers.append(centroid_marker)
        
        self.visualization_pub.publish(marker_array)


def main(args=None):
    rclpy.init(args=args)
    grasp_planner = GraspPlanner()
    
    try:
        rclpy.spin(grasp_planner)
    except KeyboardInterrupt:
        pass
    finally:
        grasp_planner.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Bimanual Manipulation

Using both hands for complex manipulation tasks:

```python
#!/usr/bin/env python3

"""
Bimanual Manipulation Controller
"""

import numpy as np
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose, Twist
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from std_msgs.msg import String


class BimanualController(Node):
    def __init__(self):
        super().__init__('bimanual_controller')
        
        # Create publishers
        self.left_arm_pub = self.create_publisher(JointTrajectory, '/left_arm_controller/joint_trajectory', 10)
        self.right_arm_pub = self.create_publisher(JointTrajectory, '/right_arm_controller/joint_trajectory', 10)
        self.manipulation_status_pub = self.create_publisher(String, '/manipulation_status', 10)
        
        # Create subscribers
        self.left_joint_sub = self.create_subscription(
            JointState,
            '/left_arm/joint_states',
            self.left_joint_callback,
            10
        )
        
        self.right_joint_sub = self.create_subscription(
            JointState,
            '/right_arm/joint_states',
            self.right_joint_callback,
            10
        )
        
        # Initialize arm states
        self.left_arm_joints = []
        self.right_arm_joints = []
        self.left_arm_positions = []
        self.right_arm_positions = []
        
        # Bimanual manipulation parameters
        self.workspace_bounds = {
            'left': {'x': (-0.5, 0.2), 'y': (-0.3, 0.3), 'z': (0.1, 0.8)},
            'right': {'x': (-0.2, 0.5), 'y': (-0.3, 0.3), 'z': (0.1, 0.8)}
        }
        
        # Task-specific parameters
        self.active_task = None
        self.task_params = {}
        
        self.get_logger().info('Bimanual Controller initialized')

    def left_joint_callback(self, msg):
        """Update left arm joint states."""
        self.left_arm_joints = msg.name
        self.left_arm_positions = msg.position

    def right_joint_callback(self, msg):
        """Update right arm joint states."""
        self.right_arm_joints = msg.name
        self.right_arm_positions = msg.position

    def execute_bimanual_task(self, task_type, params):
        """Execute a bimanual manipulation task."""
        self.active_task = task_type
        self.task_params = params
        
        if task_type == 'lifting':
            self.execute_lift_task(params)
        elif task_type == 'assembly':
            self.execute_assembly_task(params)
        elif task_type == 'handover':
            self.execute_handover_task(params)
        elif task_type == 'tool_use':
            self.execute_tool_use_task(params)
        else:
            self.get_logger().warn(f'Unknown task type: {task_type}')
        
        self.active_task = None
        self.task_params = {}

    def execute_lift_task(self, params):
        """Execute a coordinated lifting task."""
        # Parameters: object_pose, object_weight, lift_height
        object_pose = params.get('object_pose')
        lift_height = params.get('lift_height', 0.2)
        
        # Calculate target poses for both hands
        left_target, right_target = self.calculate_lift_poses(object_pose, lift_height)
        
        # Execute coordinated movement
        self.move_both_arms_to_poses(left_target, right_target)
        
        # Close grippers
        self.close_grippers()
        
        # Lift object
        lift_offset = np.array([0, 0, lift_height])
        new_left_pose = self.pose_add_offset(left_target, lift_offset)
        new_right_pose = self.pose_add_offset(right_target, lift_offset)
        
        self.move_both_arms_to_poses(new_left_pose, new_right_pose)
        
        self.get_logger().info('Lifting task completed')

    def execute_assembly_task(self, params):
        """Execute an assembly task requiring both hands."""
        # Parameters: part1_pose, part2_pose, assembly_pose
        part1_pose = params.get('part1_pose')
        part2_pose = params.get('part2_pose')
        assembly_pose = params.get('assembly_pose')
        
        # Pick up first part with left hand
        self.move_arm_to_pose('left', part1_pose)
        self.close_gripper('left')
        
        # Pick up second part with right hand
        self.move_arm_to_pose('right', part2_pose)
        self.close_gripper('right')
        
        # Move both parts to assembly location
        assembly_offset = np.array([0, 0, 0.1])  # Slightly above assembly point
        left_assembly = self.pose_add_offset(assembly_pose, assembly_offset)
        right_assembly = self.pose_add_offset(assembly_pose, assembly_offset)
        
        self.move_both_arms_to_poses(left_assembly, right_assembly)
        
        # Perform assembly motion
        self.perform_assembly_motion()
        
        # Release parts
        self.open_grippers()
        
        self.get_logger().info('Assembly task completed')

    def execute_handover_task(self, params):
        """Execute a handover task."""
        # Parameters: giver_pose, receiver_pose, object_pose
        giver_pose = params.get('giver_pose')
        receiver_pose = params.get('receiver_pose')
        
        # Giver picks up object
        self.move_arm_to_pose('left', giver_pose)
        self.close_gripper('left')
        
        # Receiver moves to receive position
        self.move_arm_to_pose('right', receiver_pose)
        
        # Coordinated handover motion
        self.coordinated_handover()
        
        # Release object
        self.open_gripper('left')
        
        self.get_logger().info('Handover task completed')

    def execute_tool_use_task(self, params):
        """Execute a task using a tool with both hands."""
        # Parameters: tool_pose, target_pose, tool_type
        tool_pose = params.get('tool_pose')
        target_pose = params.get('target_pose')
        tool_type = params.get('tool_type', 'screwdriver')
        
        # Pick up tool with dominant hand (right)
        self.move_arm_to_pose('right', tool_pose)
        self.close_gripper('right')
        
        # Position non-dominant hand for support
        support_pose = self.calculate_support_pose(target_pose)
        self.move_arm_to_pose('left', support_pose)
        
        # Execute tool-specific motion
        if tool_type == 'screwdriver':
            self.execute_screwing_motion(target_pose)
        elif tool_type == 'hammer':
            self.execute_hammering_motion(target_pose)
        elif tool_type == 'pliers':
            self.execute_gripping_motion(target_pose)
        
        # Return to neutral position
        self.return_to_neutral()
        
        self.get_logger().info('Tool use task completed')

    def calculate_lift_poses(self, object_pose, lift_height):
        """Calculate appropriate grasp poses for lifting."""
        # Calculate symmetric grasp positions on either side of object
        obj_pos = np.array([object_pose.position.x, object_pose.position.y, object_pose.position.z])
        
        # Calculate grasp positions (left and right of object)
        grasp_distance = 0.1  # 10cm from object center
        left_grasp = obj_pos + np.array([-grasp_distance, 0, 0])
        right_grasp = obj_pos + np.array([grasp_distance, 0, 0])
        
        # Calculate approach orientations
        left_approach = Pose()
        left_approach.position.x = float(left_grasp[0])
        left_approach.position.y = float(left_grasp[1])
        left_approach.position.z = float(left_grasp[2])
        # Orient gripper to grasp from sides
        left_approach.orientation.x = 0.0
        left_approach.orientation.y = 0.707
        left_approach.orientation.z = 0.0
        left_approach.orientation.w = 0.707
        
        right_approach = Pose()
        right_approach.position.x = float(right_grasp[0])
        right_approach.position.y = float(right_grasp[1])
        right_approach.position.z = float(right_grasp[2])
        # Orient gripper to grasp from sides
        right_approach.orientation.x = 0.0
        right_approach.orientation.y = 0.707
        right_approach.orientation.z = 0.0
        right_approach.orientation.w = 0.707
        
        return left_approach, right_approach

    def move_both_arms_to_poses(self, left_pose, right_pose):
        """Move both arms to specified poses simultaneously."""
        # Convert poses to joint trajectories
        left_traj = self.pose_to_joint_trajectory('left', left_pose)
        right_traj = self.pose_to_joint_trajectory('right', right_pose)
        
        # Publish trajectories
        self.left_arm_pub.publish(left_traj)
        self.right_arm_pub.publish(right_traj)
        
        # Wait for execution (simplified - in reality, monitor feedback)
        import time
        time.sleep(2.0)

    def close_grippers(self):
        """Close both grippers."""
        self.close_gripper('left')
        self.close_gripper('right')

    def open_grippers(self):
        """Open both grippers."""
        self.open_gripper('left')
        self.open_gripper('right')

    def close_gripper(self, arm):
        """Close gripper on specified arm."""
        # Implementation depends on gripper type
        # This is a placeholder
        self.get_logger().info(f'Closing {arm} gripper')

    def open_gripper(self, arm):
        """Open gripper on specified arm."""
        # Implementation depends on gripper type
        # This is a placeholder
        self.get_logger().info(f'Opening {arm} gripper')

    def pose_add_offset(self, pose, offset):
        """Add offset to a pose."""
        new_pose = Pose()
        new_pose.position.x = pose.position.x + offset[0]
        new_pose.position.y = pose.position.y + offset[1]
        new_pose.position.z = pose.position.z + offset[2]
        new_pose.orientation = pose.orientation  # Keep orientation
        return new_pose

    def coordinated_handover(self):
        """Execute coordinated handover motion."""
        # Move hands closer together
        # Giver releases, receiver grasps
        # Move apart
        self.get_logger().info('Executing coordinated handover')

    def calculate_support_pose(self, target_pose):
        """Calculate support pose for non-dominant hand."""
        # Calculate pose to support the work
        support_offset = np.array([0.1, 0.1, 0])  # Offset from target
        support_pos = np.array([
            target_pose.position.x + support_offset[0],
            target_pose.position.y + support_offset[1],
            target_pose.position.z + support_offset[2]
        ])
        
        support_pose = Pose()
        support_pose.position.x = float(support_pos[0])
        support_pose.position.y = float(support_pos[1])
        support_pose.position.z = float(support_pos[2])
        # Keep same orientation as target for now
        support_pose.orientation = target_pose.orientation
        
        return support_pose

    def execute_screwing_motion(self, target_pose):
        """Execute screwing motion with tool."""
        # Move to target
        self.move_arm_to_pose('right', target_pose)
        
        # Apply rotational motion while maintaining position
        self.apply_angular_velocity('right', np.array([0, 0, 1.0]), duration=2.0)
        
        self.get_logger().info('Screwing motion completed')

    def execute_hammering_motion(self, target_pose):
        """Execute hammering motion with tool."""
        # Position above target
        above_pose = self.pose_add_offset(target_pose, np.array([0, 0, 0.05]))
        self.move_arm_to_pose('right', above_pose)
        
        # Rapid downward motion
        self.apply_linear_velocity('right', np.array([0, 0, -0.5]), duration=0.1)
        
        # Return to position
        self.move_arm_to_pose('right', above_pose)
        
        self.get_logger().info('Hammering motion completed')

    def return_to_neutral(self):
        """Return both arms to neutral position."""
        neutral_left = self.get_neutral_pose('left')
        neutral_right = self.get_neutral_pose('right')
        
        self.move_both_arms_to_poses(neutral_left, neutral_right)

    def get_neutral_pose(self, arm):
        """Get neutral pose for specified arm."""
        # Return to a safe, neutral configuration
        neutral_pose = Pose()
        if arm == 'left':
            neutral_pose.position.x = -0.3
            neutral_pose.position.y = 0.2
            neutral_pose.position.z = 0.5
        else:  # right
            neutral_pose.position.x = 0.3
            neutral_pose.position.y = 0.2
            neutral_pose.position.z = 0.5
        
        # Neutral orientation (facing forward, gripper down)
        neutral_pose.orientation.x = 0.0
        neutral_pose.orientation.y = 0.707
        neutral_pose.orientation.z = 0.0
        neutral_pose.orientation.w = 0.707
        
        return neutral_pose

    def move_arm_to_pose(self, arm, target_pose):
        """Move specified arm to target pose."""
        if arm == 'left':
            traj = self.pose_to_joint_trajectory(arm, target_pose)
            self.left_arm_pub.publish(traj)
        else:  # right
            traj = self.pose_to_joint_trajectory(arm, target_pose)
            self.right_arm_pub.publish(traj)
        
        # Wait for execution
        import time
        time.sleep(1.5)

    def pose_to_joint_trajectory(self, arm, pose):
        """Convert Cartesian pose to joint trajectory."""
        # This would use inverse kinematics in a real implementation
        # For this example, we'll create a simple trajectory
        
        traj = JointTrajectory()
        traj.joint_names = self.left_arm_joints if arm == 'left' else self.right_arm_joints
        
        point = JointTrajectoryPoint()
        # In a real implementation, this would come from IK solver
        # For now, use placeholder values
        if arm == 'left':
            point.positions = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]  # Placeholder
        else:
            point.positions = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]  # Placeholder
        
        point.velocities = [0.0] * len(point.positions)
        point.accelerations = [0.0] * len(point.positions)
        point.time_from_start.sec = 2
        point.time_from_start.nanosec = 0
        
        traj.points = [point]
        return traj

    def apply_angular_velocity(self, arm, angular_vel, duration):
        """Apply angular velocity to specified arm."""
        # This would publish to a velocity controller
        twist_msg = Twist()
        twist_msg.angular.x = float(angular_vel[0])
        twist_msg.angular.y = float(angular_vel[1])
        twist_msg.angular.z = float(angular_vel[2])
        
        # In a real implementation, this would be published to the appropriate topic
        self.get_logger().info(f'Applying angular velocity to {arm} arm')

    def apply_linear_velocity(self, arm, linear_vel, duration):
        """Apply linear velocity to specified arm."""
        twist_msg = Twist()
        twist_msg.linear.x = float(linear_vel[0])
        twist_msg.linear.y = float(linear_vel[1])
        twist_msg.linear.z = float(linear_vel[2])
        
        # In a real implementation, this would be published to the appropriate topic
        self.get_logger().info(f'Applying linear velocity to {arm} arm')


def main(args=None):
    rclpy.init(args=args)
    bimanual_controller = BimanualController()
    
    # Example usage
    try:
        # Example: Execute a lifting task
        lift_params = {
            'object_pose': Pose(),  # Would be populated with actual pose
            'lift_height': 0.3
        }
        bimanual_controller.execute_bimanual_task('lifting', lift_params)
        
        # Example: Execute an assembly task
        assembly_params = {
            'part1_pose': Pose(),
            'part2_pose': Pose(),
            'assembly_pose': Pose()
        }
        bimanual_controller.execute_bimanual_task('assembly', assembly_params)
        
        rclpy.spin(bimanual_controller)
    except KeyboardInterrupt:
        pass
    finally:
        bimanual_controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Natural Human-Robot Interaction

Creating intuitive interaction methods for humanoid robots:

```python
#!/usr/bin/env python3

"""
Natural Human-Robot Interaction Module
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Image, PointCloud2
from geometry_msgs.msg import PoseStamped
from visualization_msgs.msg import Marker, MarkerArray
from audio_common_msgs.msg import AudioData
import numpy as np
import cv2
from cv_bridge import CvBridge
import speech_recognition as sr
import pyttsx3
import tensorflow as tf
from transformers import pipeline


class NaturalInteractionManager(Node):
    def __init__(self):
        super().__init__('natural_interaction_manager')
        
        # Initialize components
        self.bridge = CvBridge()
        self.speech_recognizer = sr.Recognizer()
        self.text_to_speech = pyttsx3.init()
        
        # NLP pipeline for understanding commands
        self.nlp_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")
        
        # Create subscribers
        self.speech_sub = self.create_subscription(
            AudioData,
            '/audio/audio',
            self.audio_callback,
            10
        )
        
        self.vision_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.vision_callback,
            10
        )
        
        self.pointcloud_sub = self.create_subscription(
            PointCloud2,
            '/camera/depth/color/points',
            self.pointcloud_callback,
            10
        )
        
        # Create publishers
        self.response_pub = self.create_publisher(String, '/robot_response', 10)
        self.gesture_pub = self.create_publisher(String, '/robot_gesture', 10)
        self.visualization_pub = self.create_publisher(MarkerArray, '/interaction_markers', 10)
        
        # Interaction state
        self.conversation_history = []
        self.attention_targets = []
        self.user_intent = None
        self.robot_state = 'idle'
        
        # Face detection for attention
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        self.get_logger().info('Natural Interaction Manager initialized')

    def audio_callback(self, msg):
        """Process audio input from user."""
        try:
            # Convert audio data to audio file format
            # Note: This is a simplified approach - in reality, you'd need proper audio processing
            # For this example, we'll simulate speech recognition
            
            # In a real implementation, you would:
            # 1. Convert AudioData to proper format
            # 2. Use speech recognition library
            # 3. Process the recognized text
            
            # Simulated recognized text
            recognized_text = self.simulate_speech_recognition(msg)
            
            if recognized_text:
                self.process_spoken_command(recognized_text)
        
        except Exception as e:
            self.get_logger().error(f'Error in audio processing: {e}')

    def simulate_speech_recognition(self, audio_msg):
        """Simulate speech recognition (in reality, use proper audio processing)."""
        # This is a placeholder - in reality, you'd process the actual audio
        # For demonstration, we'll return some example commands
        example_commands = [
            "Hello robot",
            "Can you pick up the red block?",
            "How are you today?",
            "Please move to the kitchen",
            "Show me how to do this",
            "What is your name?",
            "Can you help me?",
            "Please wave your hand"
        ]
        
        # Return a random example command for simulation
        import random
        return random.choice(example_commands)

    def vision_callback(self, msg):
        """Process visual input for interaction."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Detect faces for attention tracking
            gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            # Update attention targets
            self.attention_targets = [(x, y, w, h) for (x, y, w, h) in faces]
            
            # Visualize faces
            for (x, y, w, h) in faces:
                cv2.rectangle(cv_image, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            # In a real implementation, you would also:
            # - Perform gesture recognition
            # - Track hand movements
            # - Recognize objects
            # - Estimate gaze direction
            
            # Publish visualization markers
            self.publish_attention_markers(faces)
            
        except Exception as e:
            self.get_logger().error(f'Error in vision processing: {e}')

    def pointcloud_callback(self, msg):
        """Process 3D point cloud for spatial understanding."""
        # In a real implementation, you would:
        # - Segment objects in 3D space
        # - Estimate spatial relationships
        # - Identify graspable objects
        # - Update spatial memory
        
        # For this example, we'll just acknowledge the data
        self.get_logger().debug('Received point cloud data')

    def process_spoken_command(self, command):
        """Process a spoken command from the user."""
        self.get_logger().info(f'Received command: {command}')
        
        # Update conversation history
        self.conversation_history.append({'speaker': 'user', 'text': command})
        
        # Determine intent
        intent = self.classify_intent(command)
        
        # Generate response based on intent
        response = self.generate_response(intent, command)
        
        # Update conversation history
        self.conversation_history.append({'speaker': 'robot', 'text': response})
        
        # Publish response
        response_msg = String()
        response_msg.data = response
        self.response_pub.publish(response_msg)
        
        # Perform action based on intent
        self.execute_intent_action(intent, command)
        
        self.get_logger().info(f'Response: {response}')

    def classify_intent(self, command):
        """Classify the intent of a user command."""
        command_lower = command.lower()
        
        # Simple keyword-based classification (in reality, use ML model)
        if any(word in command_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            return 'greeting'
        elif any(word in command_lower for word in ['pick', 'grasp', 'take', 'grab', 'lift']):
            return 'grasp_object'
        elif any(word in command_lower for word in ['move', 'go', 'walk', 'navigate', 'go to']):
            return 'navigation'
        elif any(word in command_lower for word in ['wave', 'hand', 'gesture', 'show']):
            return 'perform_gesture'
        elif any(word in command_lower for word in ['how are you', 'what are you', 'who are you', 'name']):
            return 'self_introduction'
        elif any(word in command_lower for word in ['help', 'assist', 'aid']):
            return 'offer_assistance'
        else:
            return 'unknown'

    def generate_response(self, intent, command):
        """Generate an appropriate response based on intent."""
        responses = {
            'greeting': [
                "Hello! How can I assist you today?",
                "Hi there! Nice to meet you!",
                "Greetings! How may I help you?"
            ],
            'grasp_object': [
                f"I'll help you pick up the object you mentioned: '{command}'. "
                "Can you point to it or tell me more about its location?",
                "I can help with that. Could you describe the object more specifically?"
            ],
            'navigation': [
                f"I can navigate to the location you mentioned: '{command}'. "
                "Please specify the destination more clearly.",
                "I'm ready to move. Where would you like me to go?"
            ],
            'perform_gesture': [
                "I'll perform the requested gesture.",
                "Demonstrating the requested action."
            ],
            'self_introduction': [
                "I am a humanoid robot designed to assist with various tasks. "
                "I can manipulate objects, navigate spaces, and interact naturally with humans.",
                "Hello, I'm your humanoid assistant robot. I'm here to help!"
            ],
            'offer_assistance': [
                "I'm here to help. What do you need assistance with?",
                "How can I assist you today?"
            ],
            'unknown': [
                f"I'm not sure I understood: '{command}'. Could you rephrase that?",
                "I didn't catch that. Could you say it again?"
            ]
        }
        
        import random
        return random.choice(responses.get(intent, responses['unknown']))

    def execute_intent_action(self, intent, command):
        """Execute the appropriate action based on intent."""
        if intent == 'greeting':
            self.perform_greeting_gesture()
        elif intent == 'grasp_object':
            self.initiate_grasp_sequence(command)
        elif intent == 'navigation':
            self.initiate_navigation(command)
        elif intent == 'perform_gesture':
            self.perform_requested_gesture(command)
        elif intent == 'self_introduction':
            self.perform_self_introduction()
        elif intent == 'offer_assistance':
            self.offer_help_gesture()

    def perform_greeting_gesture(self):
        """Perform a greeting gesture."""
        gesture_msg = String()
        gesture_msg.data = 'wave'
        self.gesture_pub.publish(gesture_msg)
        
        self.get_logger().info('Performing greeting gesture')

    def initiate_grasp_sequence(self, command):
        """Initiate object grasping based on command."""
        # In a real implementation, you would:
        # 1. Parse object description from command
        # 2. Locate object in environment
        # 3. Plan grasp
        # 4. Execute grasp
        
        self.get_logger().info(f'Initiating grasp sequence for: {command}')

    def initiate_navigation(self, command):
        """Initiate navigation based on command."""
        # In a real implementation, you would:
        # 1. Parse destination from command
        # 2. Plan path to destination
        # 3. Execute navigation
        
        self.get_logger().info(f'Initiating navigation for: {command}')

    def perform_requested_gesture(self, command):
        """Perform a gesture requested by the user."""
        if 'wave' in command.lower():
            gesture_msg = String()
            gesture_msg.data = 'wave'
            self.gesture_pub.publish(gesture_msg)
        elif 'nod' in command.lower():
            gesture_msg = String()
            gesture_msg.data = 'nod'
            self.gesture_pub.publish(gesture_msg)
        elif 'shake' in command.lower() or 'hand' in command.lower():
            gesture_msg = String()
            gesture_msg.data = 'handshake'
            self.gesture_pub.publish(gesture_msg)
        
        self.get_logger().info(f'Performing requested gesture: {command}')

    def perform_self_introduction(self):
        """Perform self-introduction actions."""
        # Speak introduction
        intro_text = ("Hello, I am a humanoid robot assistant. "
                     "I am designed to help with various tasks including "
                     "object manipulation, navigation, and natural interaction.")
        
        response_msg = String()
        response_msg.data = intro_text
        self.response_pub.publish(response_msg)
        
        # Perform welcoming gesture
        gesture_msg = String()
        gesture_msg.data = 'welcome'
        self.gesture_pub.publish(gesture_msg)

    def offer_help_gesture(self):
        """Perform gesture indicating willingness to help."""
        gesture_msg = String()
        gesture_msg.data = 'open_hands'
        self.gesture_pub.publish(gesture_msg)

    def publish_attention_markers(self, faces):
        """Publish visualization markers for detected faces."""
        marker_array = MarkerArray()
        
        for i, (x, y, w, h) in enumerate(faces):
            # Create marker for face
            marker = Marker()
            marker.header.frame_id = 'camera_link'  # or appropriate frame
            marker.header.stamp = self.get_clock().now().to_msg()
            marker.ns = 'attention_targets'
            marker.id = i
            marker.type = Marker.CUBE
            marker.action = Marker.ADD
            
            # Set position (approximate center of face)
            marker.pose.position.x = float(x + w/2) * 0.001  # Convert pixels to meters (approx)
            marker.pose.position.y = float(y + h/2) * 0.001
            marker.pose.position.z = 1.0  # Assumed distance
            marker.pose.orientation.w = 1.0
            
            # Set scale
            marker.scale.x = float(w) * 0.001  # Width in meters (approx)
            marker.scale.y = float(h) * 0.001  # Height in meters (approx)
            marker.scale.z = 0.1  # Depth
            
            # Set color
            marker.color.r = 1.0
            marker.color.g = 0.0
            marker.color.b = 0.0
            marker.color.a = 0.5
            
            marker_array.markers.append(marker)
        
        self.visualization_pub.publish(marker_array)


def main(args=None):
    rclpy.init(args=args)
    interaction_manager = NaturalInteractionManager()
    
    try:
        rclpy.spin(interaction_manager)
    except KeyboardInterrupt:
        pass
    finally:
        interaction_manager.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Force Control and Compliance

Implementing safe and compliant manipulation:

```python
#!/usr/bin/env python3

"""
Force Control and Compliance for Safe Manipulation
"""

import numpy as np
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import WrenchStamped, Twist
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray


class ForceController(Node):
    def __init__(self):
        super().__init__('force_controller')
        
        # Create subscribers
        self.ft_sensor_sub = self.create_subscription(
            WrenchStamped,
            '/wrist_ft_sensor/wrench',
            self.wrench_callback,
            10
        )
        
        self.joint_state_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )
        
        # Create publishers
        self.velocity_cmd_pub = self.create_publisher(Twist, '/cartesian_velocity_controller/cmd_vel', 10)
        self.impedance_param_pub = self.create_publisher(Float64MultiArray, '/impedance_params', 10)
        
        # Force control parameters
        self.desired_force = np.zeros(6)  # [fx, fy, fz, tx, ty, tz]
        self.stiffness = np.array([1000, 1000, 1000, 100, 100, 100])  # Stiffness values
        self.damping = np.array([200, 200, 200, 20, 20, 20])  # Damping values
        self.mass = np.array([10, 10, 10, 1, 1, 1])  # Mass values for admittance control
        
        # Force limits
        self.force_limit = 50.0  # Newtons
        self.torque_limit = 10.0  # Newton-meters
        
        # Current state
        self.current_wrench = np.zeros(6)
        self.current_joints = []
        self.current_joint_positions = []
        
        # Control mode
        self.control_mode = 'impedance'  # 'impedance', 'admittance', or 'hybrid'
        
        # Timer for control loop
        self.control_timer = self.create_timer(0.01, self.force_control_loop)  # 100Hz
        
        self.get_logger().info('Force Controller initialized')

    def wrench_callback(self, msg):
        """Update current wrench measurements."""
        self.current_wrench = np.array([
            msg.wrench.force.x,
            msg.wrench.force.y,
            msg.wrench.force.z,
            msg.wrench.torque.x,
            msg.wrench.torque.y,
            msg.wrench.torque.z
        ])

    def joint_state_callback(self, msg):
        """Update current joint states."""
        self.current_joints = msg.name
        self.current_joint_positions = msg.position

    def force_control_loop(self):
        """Main force control loop."""
        # Calculate force error
        force_error = self.desired_force - self.current_wrench
        
        # Check for force/torque limits
        if self.exceeds_limits(self.current_wrench):
            self.get_logger().warn('Force/Torque limits exceeded, stopping motion')
            self.stop_motion()
            return
        
        # Apply control based on mode
        if self.control_mode == 'impedance':
            velocity_cmd = self.impedance_control(force_error)
        elif self.control_mode == 'admittance':
            velocity_cmd = self.admittance_control(force_error)
        elif self.control_mode == 'hybrid':
            velocity_cmd = self.hybrid_force_motion_control(force_error)
        else:
            velocity_cmd = np.zeros(6)  # Stop if invalid mode
        
        # Publish velocity command
        twist_msg = Twist()
        twist_msg.linear.x = float(velocity_cmd[0])
        twist_msg.linear.y = float(velocity_cmd[1])
        twist_msg.linear.z = float(velocity_cmd[2])
        twist_msg.angular.x = float(velocity_cmd[3])
        twist_msg.angular.y = float(velocity_cmd[4])
        twist_msg.angular.z = float(velocity_cmd[5])
        
        self.velocity_cmd_pub.publish(twist_msg)

    def impedance_control(self, force_error):
        """Impedance control: v = K × F_error."""
        # Impedance control law: desired acceleration = stiffness × force_error
        acceleration = self.stiffness * force_error / self.mass
        
        # Convert to velocity change (assuming small time step)
        velocity_change = acceleration * 0.01  # dt = 0.01s
        
        # Limit velocity changes
        velocity_change = np.clip(velocity_change, -0.1, 0.1)  # Limit to ±0.1 m/s or rad/s
        
        return velocity_change

    def admittance_control(self, force_error):
        """Admittance control: v = R × F_error."""
        # Admittance control law: velocity = admittance × force_error
        # Admittance is inverse of impedance
        admittance = 1.0 / self.stiffness
        velocity_cmd = admittance * force_error
        
        # Limit velocities
        velocity_cmd = np.clip(velocity_cmd, -0.1, 0.1)
        
        return velocity_cmd

    def hybrid_force_motion_control(self, force_error):
        """Hybrid force-motion control."""
        # Separate force-controlled and motion-controlled directions
        velocity_cmd = np.zeros(6)
        
        # For this example, let's say we want to control force in z-direction
        # and motion in x-y plane
        for i in range(6):
            if i == 2:  # Z-force control
                # Use force control in z-direction
                velocity_cmd[i] = self.stiffness[i] * force_error[i] / self.mass[i] * 0.01
                velocity_cmd[i] = np.clip(velocity_cmd[i], -0.05, 0.05)  # Limit z-motion
            else:  # Motion control for other directions
                # For motion-controlled directions, maintain current velocity
                # or apply position-based control
                velocity_cmd[i] = 0.0  # For simplicity, hold position
        
        return velocity_cmd

    def exceeds_limits(self, wrench):
        """Check if forces/torques exceed limits."""
        forces = np.abs(wrench[:3])
        torques = np.abs(wrench[3:])
        
        return (np.any(forces > self.force_limit) or 
                np.any(torques > self.torque_limit))

    def stop_motion(self):
        """Stop all motion immediately."""
        stop_msg = Twist()
        self.velocity_cmd_pub.publish(stop_msg)

    def set_desired_force(self, force_vector):
        """Set desired force/torque."""
        self.desired_force = np.array(force_vector)
        self.get_logger().info(f'Set desired force: {self.desired_force}')

    def set_impedance_params(self, stiffness_values, damping_values):
        """Set impedance parameters."""
        self.stiffness = np.array(stiffness_values)
        self.damping = np.array(damping_values)
        self.get_logger().info(f'Set stiffness: {self.stiffness}, damping: {self.damping}')

    def set_control_mode(self, mode):
        """Set control mode."""
        if mode in ['impedance', 'admittance', 'hybrid']:
            self.control_mode = mode
            self.get_logger().info(f'Set control mode to: {mode}')
        else:
            self.get_logger().warn(f'Invalid control mode: {mode}. Keeping current mode: {self.control_mode}')


def main(args=None):
    rclpy.init(args=args)
    force_controller = ForceController()
    
    # Example: Set a desired force for compliant contact
    force_controller.set_desired_force([0, 0, -10, 0, 0, 0])  # 10N downward force
    
    # Example: Set compliant impedance parameters
    force_controller.set_impedance_params(
        [500, 500, 1000, 50, 50, 50],  # Lower stiffness for compliance
        [100, 100, 200, 10, 10, 10]
    )
    
    try:
        rclpy.spin(force_controller)
    except KeyboardInterrupt:
        pass
    finally:
        force_controller.stop_motion()
        force_controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Best Practices for Manipulation and Interaction

1. **Safety First**: Always implement force limits and emergency stops
2. **Compliance**: Use compliant control for safe human interaction
3. **Natural Communication**: Support multiple interaction modalities
4. **Predictable Behavior**: Ensure robot actions are predictable
5. **Feedback**: Provide clear feedback about robot state and intentions
6. **Adaptability**: Adapt to user preferences and abilities

### Summary

Humanoid manipulation and natural interaction represent the pinnacle of robotics research. By combining dexterous manipulation capabilities with intuitive interaction methods, humanoid robots can work alongside humans in a variety of settings. The key to success lies in implementing safe, compliant control systems that can adapt to uncertain environments and user needs.

In the next chapter, we'll explore Vision-Language-Action systems that enable robots to understand and execute complex commands.