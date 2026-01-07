---
sidebar_label: 'Chapter 9: Navigation with Nav2'
title: 'Chapter 9: Navigation & Path Planning with Nav2'
---

# Chapter 9: Navigation & Path Planning with Nav2

## Robot Navigation in Dynamic Environments

Navigation is a critical component of Physical AI systems, enabling robots to move autonomously in complex environments. This chapter covers Navigation2 (Nav2), the ROS 2 navigation framework, and its integration with Isaac ROS for advanced perception-driven navigation.

### Navigation2 Architecture

Navigation2 is the ROS 2 navigation framework that provides:

1. **Global Planner**: Computes optimal path from start to goal
2. **Local Planner**: Executes path while avoiding obstacles
3. **Costmap**: Represents obstacles and free space
4. **Controller**: Transforms path to robot commands
5. **Recovery Behaviors**: Handles navigation failures

### Nav2 Core Components

#### Costmap

The costmap represents the environment with different cost values:
- **FREE_SPACE**: Areas the robot can traverse
- **INSCRIBED_INFLATED_OBSTACLE**: Obstacles that would cause collision
- **LETHAL_OBSTACLE**: Obstacles that must be avoided
- **UNKNOWN**: Areas with no sensor data

```python
#!/usr/bin/env python3

"""
Nav2 Costmap Manager Example
"""

import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import PointStamped
from std_msgs.msg import Header
import numpy as np
import cv2
from scipy.ndimage import binary_dilation


class CostmapManager(Node):
    def __init__(self):
        super().__init__('costmap_manager')
        
        # Create publishers
        self.costmap_pub = self.create_publisher(OccupancyGrid, '/global_costmap/costmap', 10)
        self.local_costmap_pub = self.create_publisher(OccupancyGrid, '/local_costmap/costmap', 10)
        
        # Create subscribers
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )
        
        self.map_sub = self.create_subscription(
            OccupancyGrid,
            '/map',
            self.map_callback,
            10
        )
        
        # Costmap parameters
        self.resolution = 0.05  # meters per cell
        self.width = 400  # cells
        self.height = 400  # cells
        self.origin_x = -10.0  # meters
        self.origin_y = -10.0  # meters
        
        # Initialize costmaps
        self.global_costmap = np.zeros((self.height, self.width), dtype=np.int8)
        self.local_costmap = np.zeros((self.height, self.width), dtype=np.int8)
        
        # Timer for publishing costmaps
        self.timer = self.create_timer(0.5, self.publish_costmaps)
        
        self.get_logger().info('Costmap Manager initialized')

    def map_callback(self, msg):
        """Update global costmap with static map."""
        # Convert occupancy grid to numpy array
        data = np.array(msg.data).reshape(msg.info.height, msg.info.width)
        
        # Apply inflation to obstacles
        inflated_map = self.inflate_obstacles(data)
        
        # Update global costmap
        self.global_costmap = inflated_map
        
        self.get_logger().debug('Updated global costmap from static map')

    def scan_callback(self, msg):
        """Update local costmap with laser scan data."""
        # Convert laser scan to occupancy grid
        scan_grid = self.scan_to_grid(msg)
        
        # Update local costmap
        self.local_costmap = scan_grid
        
        self.get_logger().debug('Updated local costmap from laser scan')

    def scan_to_grid(self, scan_msg):
        """Convert laser scan to occupancy grid."""
        # Initialize grid
        grid = np.zeros((self.height, self.width), dtype=np.int8)
        
        # Convert laser scan points to grid coordinates
        angle = scan_msg.angle_min
        for range_val in scan_msg.ranges:
            if not (np.isnan(range_val) or np.isinf(range_val)):
                # Calculate world coordinates
                x = scan_msg.header.stamp.sec * 0  # Placeholder - use robot pose
                y = scan_msg.header.stamp.sec * 0  # Placeholder - use robot pose
                
                # Convert to grid coordinates
                grid_x = int((x - self.origin_x) / self.resolution)
                grid_y = int((y - self.origin_y) / self.resolution)
                
                # Check bounds
                if 0 <= grid_x < self.width and 0 <= grid_y < self.height:
                    # Mark as obstacle if range is below threshold
                    if range_val < 0.5:  # Threshold for obstacle
                        grid[grid_y, grid_x] = 100  # Lethal obstacle
                    else:
                        grid[grid_y, grid_x] = 0    # Free space
            
            angle += scan_msg.angle_increment
        
        # Inflate obstacles in local map
        inflated_grid = self.inflate_obstacles(grid)
        
        return inflated_grid

    def inflate_obstacles(self, grid):
        """Inflate obstacles in the costmap."""
        # Create binary mask of obstacles
        obstacle_mask = grid > 50  # Consider cells with value > 50 as obstacles
        
        # Define inflation radius (in cells)
        inflation_radius = int(0.3 / self.resolution)  # 30cm inflation
        
        # Dilate the obstacle mask
        structuring_element = np.ones((2*inflation_radius + 1, 2*inflation_radius + 1))
        dilated_mask = binary_dilation(obstacle_mask, structure=structuring_element)
        
        # Create inflated costmap
        inflated_costmap = grid.copy().astype(float)
        
        # Apply inflation costs
        inflation_mask = dilated_mask & ~obstacle_mask
        inflated_costmap[inflation_mask] = 50  # Inflated obstacle cost
        
        return inflated_costmap.astype(np.int8)

    def publish_costmaps(self):
        """Publish costmap updates."""
        # Publish global costmap
        global_msg = self.create_costmap_msg(self.global_costmap, 'map')
        self.costmap_pub.publish(global_msg)
        
        # Publish local costmap
        local_msg = self.create_costmap_msg(self.local_costmap, 'odom')
        self.local_costmap_pub.publish(local_msg)

    def create_costmap_msg(self, costmap_data, frame_id):
        """Create OccupancyGrid message from costmap data."""
        msg = OccupancyGrid()
        
        # Header
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = frame_id
        
        # Info
        msg.info.resolution = self.resolution
        msg.info.width = self.width
        msg.info.height = self.height
        msg.info.origin.position.x = self.origin_x
        msg.info.origin.position.y = self.origin_y
        msg.info.origin.position.z = 0.0
        msg.info.origin.orientation.w = 1.0
        
        # Data
        msg.data = costmap_data.flatten().tolist()
        
        return msg


def main(args=None):
    rclpy.init(args=args)
    costmap_manager = CostmapManager()
    
    try:
        rclpy.spin(costmap_manager)
    except KeyboardInterrupt:
        pass
    finally:
        costmap_manager.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

#### Global Planner

The global planner computes a path from start to goal:

```python
#!/usr/bin/env python3

"""
Nav2 Global Planner Example
"""

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Path
from geometry_msgs.msg import PoseStamped, Point
from nav_msgs.srv import GetPlan
from geometry_msgs.msg import PoseWithCovarianceStamped
import numpy as np
from heapq import heappush, heappop


class GlobalPlanner(Node):
    def __init__(self):
        super().__init__('global_planner')
        
        # Create publisher for computed path
        self.path_pub = self.create_publisher(Path, '/plan', 10)
        
        # Create service for path planning
        self.plan_service = self.create_service(
            GetPlan,
            'plan_path',
            self.plan_path_callback
        )
        
        # Create subscriber for initial pose
        self.initial_pose_sub = self.create_subscription(
            PoseWithCovarianceStamped,
            '/initialpose',
            self.initial_pose_callback,
            10
        )
        
        # Store robot's current pose
        self.current_pose = None
        
        self.get_logger().info('Global Planner initialized')

    def initial_pose_callback(self, msg):
        """Update current robot pose."""
        self.current_pose = msg.pose.pose
        self.get_logger().debug('Updated current pose')

    def plan_path_callback(self, request, response):
        """Plan path from start to goal."""
        try:
            start = request.start.pose
            goal = request.goal.pose
            
            # Get costmap (in a real implementation, this would come from costmap server)
            # For this example, we'll create a simple grid
            costmap = self.get_costmap()
            
            # Plan path using A* algorithm
            path = self.a_star_plan(start, goal, costmap)
            
            if path:
                # Create Path message
                path_msg = Path()
                path_msg.header.frame_id = 'map'
                path_msg.header.stamp = self.get_clock().now().to_msg()
                
                for point in path:
                    pose_stamped = PoseStamped()
                    pose_stamped.header.frame_id = 'map'
                    pose_stamped.header.stamp = path_msg.header.stamp
                    pose_stamped.pose.position.x = point[0]
                    pose_stamped.pose.position.y = point[1]
                    pose_stamped.pose.position.z = 0.0
                    pose_stamped.pose.orientation.w = 1.0
                    
                    path_msg.poses.append(pose_stamped)
                
                response.plan = path_msg
                response.error_code = GetPlan.Response.SUCCESS
                self.get_logger().info(f'Planned path with {len(path)} waypoints')
            else:
                response.error_code = GetPlan.Response.FAILURE
                self.get_logger().warn('Failed to find a path')
                
        except Exception as e:
            self.get_logger().error(f'Error in path planning: {e}')
            response.error_code = GetPlan.Response.FAILED_TO_CREATE_PATH
            response.plan = Path()
        
        return response

    def get_costmap(self):
        """Get costmap data (simplified for example)."""
        # In a real implementation, this would come from costmap server
        # For this example, create a simple 20x20 grid
        costmap = np.zeros((20, 20), dtype=np.int8)
        
        # Add some obstacles
        costmap[5:7, 5:15] = 100  # Vertical wall
        costmap[10:15, 8:10] = 100  # Horizontal wall
        
        return costmap

    def a_star_plan(self, start, goal, costmap):
        """Plan path using A* algorithm."""
        # Convert poses to grid coordinates
        start_grid = self.world_to_grid(start.position.x, start.position.y)
        goal_grid = self.world_to_grid(goal.position.x, goal.position.y)
        
        # Ensure coordinates are within bounds
        if not self.is_valid_cell(start_grid[0], start_grid[1], costmap) or \
           not self.is_valid_cell(goal_grid[0], goal_grid[1], costmap):
            return None
        
        # A* algorithm
        open_set = [(0, start_grid)]
        came_from = {}
        g_score = {start_grid: 0}
        f_score = {start_grid: self.heuristic(start_grid, goal_grid)}
        
        while open_set:
            current = heappop(open_set)[1]
            
            if current == goal_grid:
                # Reconstruct path
                path = self.reconstruct_path(came_from, current)
                return path
            
            for neighbor in self.get_neighbors(current, costmap):
                tentative_g_score = g_score[current] + self.distance(current, neighbor)
                
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.heuristic(neighbor, goal_grid)
                    
                    # Add to open set if not already there
                    if not any(neighbor == item[1] for item in open_set):
                        heappush(open_set, (f_score[neighbor], neighbor))
        
        return None  # No path found

    def world_to_grid(self, x, y):
        """Convert world coordinates to grid coordinates."""
        # Simplified conversion - in reality, this would use map origin and resolution
        grid_x = int((x + 10.0) / 0.5)  # Assuming 0.5m resolution and origin at (-10, -10)
        grid_y = int((y + 10.0) / 0.5)
        return (grid_x, grid_y)

    def heuristic(self, a, b):
        """Heuristic function for A* (Manhattan distance)."""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def get_neighbors(self, cell, costmap):
        """Get valid neighbors of a cell."""
        neighbors = []
        x, y = cell
        
        # 8-connected neighborhood
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue  # Skip current cell
                
                nx, ny = x + dx, y + dy
                
                if self.is_valid_cell(nx, ny, costmap) and costmap[ny, nx] < 50:
                    neighbors.append((nx, ny))
        
        return neighbors

    def is_valid_cell(self, x, y, costmap):
        """Check if cell is within bounds and not an obstacle."""
        return 0 <= x < costmap.shape[1] and 0 <= y < costmap.shape[0]

    def distance(self, a, b):
        """Calculate distance between two cells."""
        return np.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

    def reconstruct_path(self, came_from, current):
        """Reconstruct path from came_from dictionary."""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        
        # Convert back to world coordinates
        world_path = []
        for grid_pos in reversed(path):
            world_x = grid_pos[0] * 0.5 - 10.0  # Reverse of world_to_grid
            world_y = grid_pos[1] * 0.5 - 10.0
            world_path.append((world_x, world_y))
        
        return world_path


def main(args=None):
    rclpy.init(args=args)
    planner = GlobalPlanner()
    
    try:
        rclpy.spin(planner)
    except KeyboardInterrupt:
        pass
    finally:
        planner.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

#### Local Planner

The local planner executes the global plan while avoiding obstacles:

```python
#!/usr/bin/env python3

"""
Nav2 Local Planner Example
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Path
from sensor_msgs.msg import LaserScan
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
import numpy as np
from scipy.spatial.distance import cdist


class LocalPlanner(Node):
    def __init__(self):
        super().__init__('local_planner')
        
        # Create publisher for velocity commands
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Create subscriber for global plan
        self.plan_sub = self.create_subscription(
            Path,
            '/plan',
            self.plan_callback,
            10
        )
        
        # Create subscriber for laser scan
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )
        
        # TF listener for robot pose
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        # Planner parameters
        self.linear_vel = 0.3  # m/s
        self.angular_vel = 0.5  # rad/s
        self.lookahead_dist = 1.0  # m
        self.safe_distance = 0.5  # m
        self.arrival_threshold = 0.2  # m
        
        # Navigation state
        self.global_plan = []
        self.current_waypoint_idx = 0
        self.navigation_active = False
        self.laser_ranges = []
        
        # Timer for control loop
        self.control_timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Local Planner initialized')

    def plan_callback(self, msg):
        """Receive global plan."""
        self.global_plan = [(pose.pose.position.x, pose.pose.position.y) for pose in msg.poses]
        self.current_waypoint_idx = 0
        self.navigation_active = True
        
        self.get_logger().info(f'Received plan with {len(self.global_plan)} waypoints')

    def scan_callback(self, msg):
        """Update laser scan data."""
        self.laser_ranges = msg.ranges

    def control_loop(self):
        """Main control loop."""
        if not self.navigation_active or not self.global_plan:
            # Stop robot if no plan
            self.stop_robot()
            return
        
        # Get robot pose
        robot_pose = self.get_robot_pose()
        if robot_pose is None:
            self.get_logger().warn('Could not get robot pose')
            return
        
        # Get next waypoint
        target_waypoint = self.get_next_waypoint(robot_pose)
        if target_waypoint is None:
            self.get_logger().info('Reached goal')
            self.navigation_active = False
            self.stop_robot()
            return
        
        # Check for obstacles
        if self.is_path_blocked():
            self.get_logger().warn('Path is blocked, stopping')
            self.stop_robot()
            return
        
        # Calculate control commands
        cmd_vel = self.calculate_control(robot_pose, target_waypoint)
        
        # Publish command
        self.cmd_vel_pub.publish(cmd_vel)

    def get_robot_pose(self):
        """Get robot's current pose in map frame."""
        try:
            transform = self.tf_buffer.lookup_transform(
                'map',  # Target frame
                'base_link',  # Source frame
                rclpy.time.Time()  # Latest available
            )
            
            pose = (
                transform.transform.translation.x,
                transform.transform.translation.y,
                transform.transform.translation.z
            )
            
            # Extract yaw from quaternion
            quat = transform.transform.rotation
            yaw = np.arctan2(
                2 * (quat.w * quat.z + quat.x * quat.y),
                1 - 2 * (quat.y**2 + quat.z**2)
            )
            
            return (pose[0], pose[1], yaw)
        except TransformException as ex:
            self.get_logger().warn(f'Could not transform: {ex}')
            return None

    def get_next_waypoint(self, robot_pose):
        """Find the next waypoint along the path."""
        if not self.global_plan or self.current_waypoint_idx >= len(self.global_plan):
            return None
        
        robot_x, robot_y, _ = robot_pose
        
        # Find the closest waypoint
        closest_idx = self.current_waypoint_idx
        min_dist = float('inf')
        
        for i in range(self.current_waypoint_idx, len(self.global_plan)):
            wp_x, wp_y = self.global_plan[i]
            dist = np.sqrt((wp_x - robot_x)**2 + (wp_y - robot_y)**2)
            
            if dist < min_dist:
                min_dist = dist
                closest_idx = i
        
        # Look ahead to find a waypoint at the lookahead distance
        target_idx = closest_idx
        target_dist = 0
        
        for i in range(closest_idx, len(self.global_plan)):
            if i == closest_idx:
                continue
            
            wp_x, wp_y = self.global_plan[i]
            prev_wp_x, prev_wp_y = self.global_plan[i-1]
            
            seg_len = np.sqrt((wp_x - prev_wp_x)**2 + (wp_y - prev_wp_y)**2)
            target_dist += seg_len
            
            if target_dist >= self.lookahead_dist:
                target_idx = i
                break
        
        # Update current waypoint index
        self.current_waypoint_idx = min(target_idx, len(self.global_plan) - 1)
        
        # Check if we've reached the goal
        goal_x, goal_y = self.global_plan[-1]
        dist_to_goal = np.sqrt((goal_x - robot_x)**2 + (goal_y - robot_y)**2)
        
        if dist_to_goal <= self.arrival_threshold:
            return None  # Reached goal
        
        return self.global_plan[self.current_waypoint_idx]

    def is_path_blocked(self):
        """Check if the path ahead is blocked by obstacles."""
        if not self.laser_ranges:
            return False
        
        # Check laser ranges in front of the robot
        # Assuming laser is at front of robot
        front_ranges = self.laser_ranges[len(self.laser_ranges)//2 - 30:len(self.laser_ranges)//2 + 30]
        
        # Check for obstacles within safe distance
        for range_val in front_ranges:
            if not (np.isnan(range_val) or np.isinf(range_val)):
                if range_val < self.safe_distance:
                    return True
        
        return False

    def calculate_control(self, robot_pose, target_waypoint):
        """Calculate velocity commands to reach target waypoint."""
        robot_x, robot_y, robot_yaw = robot_pose
        target_x, target_y = target_waypoint
        
        # Calculate relative position
        dx = target_x - robot_x
        dy = target_y - robot_y
        
        # Calculate distance and angle to target
        dist_to_target = np.sqrt(dx**2 + dy**2)
        angle_to_target = np.arctan2(dy, dx)
        
        # Calculate angle difference
        angle_diff = angle_to_target - robot_yaw
        # Normalize angle to [-π, π]
        angle_diff = np.arctan2(np.sin(angle_diff), np.cos(angle_diff))
        
        # Create Twist message
        cmd_vel = Twist()
        
        # Set linear velocity proportional to distance (with limit)
        cmd_vel.linear.x = min(self.linear_vel, dist_to_target * 0.5)
        
        # Set angular velocity proportional to angle error (with limit)
        cmd_vel.angular.z = np.clip(angle_diff * 1.0, -self.angular_vel, self.angular_vel)
        
        return cmd_vel

    def stop_robot(self):
        """Stop the robot."""
        cmd_vel = Twist()
        cmd_vel.linear.x = 0.0
        cmd_vel.angular.z = 0.0
        self.cmd_vel_pub.publish(cmd_vel)

    def follow_path(self):
        """Follow the global path."""
        if not self.global_plan:
            return
        
        # This would be called from control loop
        # Implementation is in control_loop method


def main(args=None):
    rclpy.init(args=args)
    local_planner = LocalPlanner()
    
    try:
        rclpy.spin(local_planner)
    except KeyboardInterrupt:
        pass
    finally:
        local_planner.stop_robot()
        local_planner.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Behavior Trees for Navigation

Navigation2 uses behavior trees to orchestrate navigation tasks:

```python
#!/usr/bin/env python3

"""
Nav2 Behavior Tree Example
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
import time


class NavigationBehaviorTree(Node):
    def __init__(self):
        super().__init__('navigation_behavior_tree')
        
        # Create action client for navigation
        self.nav_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        
        # Navigation parameters
        self.retry_attempts = 3
        self.max_recovery_attempts = 5
        
        self.get_logger().info('Navigation Behavior Tree initialized')

    def navigate_to_pose(self, x, y, theta):
        """Navigate to a specific pose using behavior tree logic."""
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = float(x)
        goal_msg.pose.pose.position.y = float(y)
        goal_msg.pose.pose.position.z = 0.0
        
        # Convert theta to quaternion
        import math
        goal_msg.pose.pose.orientation.z = math.sin(theta / 2.0)
        goal_msg.pose.pose.orientation.w = math.cos(theta / 2.0)
        
        # Wait for action server
        self.nav_client.wait_for_server()
        
        # Send goal
        future = self.nav_client.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self, future)
        
        goal_handle = future.result()
        
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            return False
        
        self.get_logger().info('Goal accepted, executing navigation')
        
        # Wait for result
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        
        result = result_future.result().result
        status = result_future.result().status
        
        if status == 2:  # Goal canceled
            self.get_logger().info('Navigation goal was canceled')
            return False
        elif status == 3:  # Goal succeeded
            self.get_logger().info('Navigation succeeded')
            return True
        else:
            self.get_logger().warn(f'Navigation failed with status: {status}')
            return False

    def execute_navigation_sequence(self, waypoints):
        """Execute a sequence of navigation waypoints."""
        for i, (x, y, theta) in enumerate(waypoints):
            self.get_logger().info(f'Navigating to waypoint {i+1}/{len(waypoints)}: ({x}, {y})')
            
            success = self.navigate_to_pose(x, y, theta)
            
            if not success:
                self.get_logger().warn(f'Failed to reach waypoint {i+1}, attempting recovery')
                
                # Try recovery behaviors
                recovered = self.attempt_recovery()
                
                if not recovered:
                    self.get_logger().error(f'Failed to recover after reaching waypoint {i+1}')
                    return False
            
            # Wait briefly between waypoints
            time.sleep(1.0)
        
        self.get_logger().info('Completed navigation sequence')
        return True

    def attempt_recovery(self):
        """Attempt recovery behaviors."""
        self.get_logger().info('Attempting recovery behaviors')
        
        # Recovery behaviors could include:
        # - Clearing costmaps
        # - Spinning in place
        # - Backing up
        # - Attempting alternate routes
        
        for attempt in range(self.max_recovery_attempts):
            self.get_logger().info(f'Recovery attempt {attempt + 1}')
            
            # In a real implementation, you would call recovery actions
            # For this example, we'll simulate recovery
            time.sleep(2.0)
            
            # Assume recovery succeeded after some attempts
            if attempt >= 1:  # Simulate success after 2 attempts
                self.get_logger().info('Recovery successful')
                return True
        
        self.get_logger().error('All recovery attempts failed')
        return False


def main(args=None):
    rclpy.init(args=args)
    bt_node = NavigationBehaviorTree()
    
    # Example navigation sequence
    waypoints = [
        (1.0, 1.0, 0.0),      # Waypoint 1
        (2.0, 2.0, 1.57),     # Waypoint 2
        (3.0, 1.0, 3.14),     # Waypoint 3
        (2.0, 0.0, -1.57),    # Waypoint 4
    ]
    
    try:
        success = bt_node.execute_navigation_sequence(waypoints)
        if success:
            bt_node.get_logger().info('Navigation sequence completed successfully')
        else:
            bt_node.get_logger().error('Navigation sequence failed')
    except KeyboardInterrupt:
        pass
    finally:
        bt_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Isaac ROS Integration with Navigation

Isaac ROS can enhance navigation with perception capabilities:

```python
#!/usr/bin/env python3

"""
Isaac ROS Navigation Integration Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import PoseStamped
from visualization_msgs.msg import Marker, MarkerArray
from std_msgs.msg import ColorRGBA
from cv_bridge import CvBridge
import numpy as np
import cv2


class IsaacNavigationEnhancer(Node):
    def __init__(self):
        super().__init__('isaac_navigation_enhancer')
        
        # Create subscribers
        self.camera_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.camera_callback,
            10
        )
        
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )
        
        # Create publishers
        self.marker_pub = self.create_publisher(MarkerArray, '/navigation_markers', 10)
        self.enhanced_costmap_pub = self.create_publisher(LaserScan, '/enhanced_scan', 10)
        
        # Initialize components
        self.bridge = CvBridge()
        self.object_detections = []
        self.tracked_objects = {}  # Track moving objects
        
        self.get_logger().info('Isaac Navigation Enhancer initialized')

    def camera_callback(self, msg):
        """Process camera image for object detection."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Perform object detection (simulated)
            # In a real implementation, this would use Isaac ROS DNN inference
            detections = self.simulate_object_detection(cv_image)
            
            # Update tracked objects
            self.update_tracked_objects(detections, msg.header.stamp)
            
            # Publish visualization markers
            self.publish_markers()
            
        except Exception as e:
            self.get_logger().error(f'Error in camera callback: {e}')

    def simulate_object_detection(self, image):
        """Simulate object detection (in real implementation, use Isaac ROS DNN)."""
        # This is a simulation - in reality, you'd use Isaac ROS DNN inference
        # For demonstration, we'll detect some colored regions
        
        # Convert to HSV for color-based detection
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Define color ranges for detection
        lower_red = np.array([0, 50, 50])
        upper_red = np.array([10, 255, 255])
        mask_red = cv2.inRange(hsv, lower_red, upper_red)
        
        lower_blue = np.array([100, 50, 50])
        upper_blue = np.array([130, 255, 255])
        mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)
        
        # Find contours
        contours_red, _ = cv2.findContours(mask_red, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours_blue, _ = cv2.findContours(mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        detections = []
        
        # Process red objects
        for contour in contours_red:
            if cv2.contourArea(contour) > 100:  # Minimum area threshold
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    detections.append({
                        'class': 'person',
                        'confidence': 0.8,
                        'bbox': [cx-20, cy-20, cx+20, cy+20],
                        'center': (cx, cy)
                    })
        
        # Process blue objects
        for contour in contours_blue:
            if cv2.contourArea(contour) > 100:  # Minimum area threshold
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    detections.append({
                        'class': 'obstacle',
                        'confidence': 0.9,
                        'bbox': [cx-15, cy-15, cx+15, cy+15],
                        'center': (cx, cy)
                    })
        
        return detections

    def update_tracked_objects(self, detections, timestamp):
        """Update tracked objects with new detections."""
        # In a real implementation, this would use tracking algorithms
        # For this example, we'll just store the latest detections
        self.object_detections = detections
        
        # Convert image coordinates to world coordinates
        # This requires camera calibration and robot pose
        # For simulation, we'll use placeholder values
        for det in self.object_detections:
            # Convert pixel coordinates to world coordinates
            # This is a simplified projection
            # In reality, you'd use camera intrinsics/extrinsics
            pixel_x, pixel_y = det['center']
            
            # Placeholder conversion (would use actual projection in real implementation)
            world_x = pixel_x * 0.01  # Simplified conversion
            world_y = pixel_y * 0.01
            
            det['world_coords'] = (world_x, world_y)

    def scan_callback(self, msg):
        """Process laser scan and enhance with vision data."""
        # In a real implementation, this would fuse camera and LiDAR data
        # For this example, we'll just pass through the scan
        # but in reality, you'd incorporate visual obstacle detection
        
        # Create enhanced scan message
        enhanced_scan = msg
        enhanced_scan.header.frame_id = 'laser_link'
        
        # In a real implementation, you'd add detected objects from vision
        # to the scan data to improve obstacle detection
        
        self.enhanced_costmap_pub.publish(enhanced_scan)

    def publish_markers(self):
        """Publish visualization markers for detected objects."""
        marker_array = MarkerArray()
        
        for i, det in enumerate(self.object_detections):
            # Create marker for bounding box
            marker = Marker()
            marker.header.frame_id = 'camera_link'  # or appropriate frame
            marker.header.stamp = self.get_clock().now().to_msg()
            marker.ns = 'object_detection'
            marker.id = i
            marker.type = Marker.LINE_STRIP
            marker.action = Marker.ADD
            
            # Set position (simplified - would need actual projection)
            marker.pose.position.x = det['world_coords'][0] if 'world_coords' in det else 0.0
            marker.pose.position.y = det['world_coords'][1] if 'world_coords' in det else 0.0
            marker.pose.position.z = 0.0
            marker.pose.orientation.w = 1.0
            
            # Set scale
            marker.scale.x = 0.05  # Line width
            
            # Set color based on class
            if det['class'] == 'person':
                marker.color = ColorRGBA(r=1.0, g=0.0, b=0.0, a=0.8)  # Red for person
            else:
                marker.color = ColorRGBA(r=0.0, g=0.0, b=1.0, a=0.8)  # Blue for obstacle
            
            # Set points for bounding box
            bbox = det.get('bbox', [0, 0, 40, 40])  # Default bbox
            marker.points = [
                Point(x=bbox[0]*0.01, y=bbox[1]*0.01, z=0.0),  # Top-left
                Point(x=bbox[2]*0.01, y=bbox[1]*0.01, z=0.0),  # Top-right
                Point(x=bbox[2]*0.01, y=bbox[3]*0.01, z=0.0),  # Bottom-right
                Point(x=bbox[0]*0.01, y=bbox[3]*0.01, z=0.0),  # Bottom-left
                Point(x=bbox[0]*0.01, y=bbox[1]*0.01, z=0.0)   # Close the loop
            ]
            
            marker_array.markers.append(marker)
        
        self.marker_pub.publish(marker_array)

    def get_dynamic_costmap(self):
        """Generate costmap with dynamic obstacles."""
        # In a real implementation, this would create a costmap
        # incorporating both static map and dynamic obstacles from vision
        pass


def main(args=None):
    rclpy.init(args=args)
    enhancer = IsaacNavigationEnhancer()
    
    try:
        rclpy.spin(enhancer)
    except KeyboardInterrupt:
        pass
    finally:
        enhancer.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Navigation Parameters Configuration

A typical Nav2 configuration file:

```yaml
# config/nav2_params.yaml
amcl:
  ros__parameters:
    use_sim_time: False
    alpha1: 0.2
    alpha2: 0.2
    alpha3: 0.2
    alpha4: 0.2
    alpha5: 0.2
    base_frame_id: "base_footprint"
    beam_skip_distance: 0.5
    beam_skip_error_threshold: 0.9
    beam_skip_threshold: 0.3
    do_beamskip: false
    global_frame_id: "map"
    lambda_short: 0.1
    laser_likelihood_max_dist: 2.0
    laser_max_range: 100.0
    laser_min_range: -1.0
    laser_model_type: "likelihood_field"
    max_beams: 60
    max_particles: 2000
    min_particles: 500
    odom_frame_id: "odom"
    pf_err: 0.05
    pf_z: 0.99
    recovery_alpha_fast: 0.0
    recovery_alpha_slow: 0.0
    resample_interval: 1
    robot_model_type: "nav2_amcl::DifferentialMotionModel"
    save_pose_rate: 0.5
    sigma_hit: 0.2
    tf_broadcast: true
    transform_tolerance: 1.0
    update_min_a: 0.2
    update_min_d: 0.25
    z_hit: 0.5
    z_max: 0.05
    z_rand: 0.5
    z_short: 0.05

bt_navigator:
  ros__parameters:
    use_sim_time: False
    global_frame: map
    robot_base_frame: base_link
    odom_topic: /odom
    bt_loop_duration: 10
    default_server_timeout: 20
    enable_groot_monitoring: True
    groot_zmq_publisher_port: 1666
    groot_zmq_server_port: 1667
    goal_checker.planner_frequency: 1.0
    goal_checker.max_planning_threads: 1
    goal_checker.max_feedback_threads: 1
    goal_checker.use_cost_regulated_planner: False
    goal_checker.cost_regulation_scaling_factor: 1.0
    goal_checker.state_change_distance: 0.5
    goal_checker.tolerance: 0.25

controller_server:
  ros__parameters:
    use_sim_time: False
    controller_frequency: 20.0
    min_x_velocity_threshold: 0.001
    min_y_velocity_threshold: 0.5
    min_theta_velocity_threshold: 0.001
    progress_checker_plugin: "progress_checker"
    goal_checker_plugin: "goal_checker"
    controller_plugins: ["FollowPath"]
    
    # Progress checker parameters
    progress_checker:
      plugin: "nav2_controller::SimpleProgressChecker"
      required_movement_radius: 0.5
      movement_time_allowance: 10.0
    
    # Goal checker parameters
    goal_checker:
      plugin: "nav2_controller::SimpleGoalChecker"
      xy_goal_tolerance: 0.25
      yaw_goal_tolerance: 0.25
      stateful: True
    
    # DWB parameters
    FollowPath:
      plugin: "nav2_rotation_shim_controller::RotationShimController"
      primary_controller: "dwb_core::DWBLocalPlanner"
      
      # DWB specific parameters
      dwb_core:
        plugin: "dwb_core::DWBLocalPlanner"
        debug_trajectory_details: True
        min_vel_x: 0.0
        min_vel_y: 0.0
        max_vel_x: 0.5
        max_vel_y: 0.0
        max_vel_theta: 1.0
        min_speed_xy: 0.0
        max_speed_xy: 0.5
        min_speed_theta: 0.0
        acc_lim_x: 2.5
        acc_lim_y: 0.0
        acc_lim_theta: 3.2
        decel_lim_x: -2.5
        decel_lim_y: 0.0
        decel_lim_theta: -3.2
        vx_samples: 20
        vy_samples: 5
        vtheta_samples: 20
        sim_time: 1.7
        linear_granularity: 0.05
        angular_granularity: 0.025
        transform_tolerance: 0.2
        xy_goal_tolerance: 0.25
        trans_stopped_velocity: 0.25
        short_circuit_trajectory_evaluation: True
        stateful: True
        critics: ["RotateToGoal", "Oscillation", "BaseObstacle", "GoalAlign", "PathAlign", "PathDist", "GoalDist"]
        BaseObstacle.scale: 0.02
        PathAlign.scale: 32.0
        PathAlign.forward_point_distance: 0.1
        GoalAlign.scale: 24.0
        GoalAlign.forward_point_distance: 0.1
        PathDist.scale: 32.0
        GoalDist.scale: 24.0
        RotateToGoal.scale: 32.0
        RotateToGoal.slowing_factor: 5.0
        RotateToGoal.lookahead_time: -1.0

local_costmap:
  local_costmap:
    ros__parameters:
      update_frequency: 5.0
      publish_frequency: 2.0
      global_frame: odom
      robot_base_frame: base_link
      use_sim_time: False
      rolling_window: true
      width: 3
      height: 3
      resolution: 0.05
      robot_radius: 0.22
      plugins: ["voxel_layer", "inflation_layer"]
      inflation_layer:
        plugin: "nav2_costmap_2d::InflationLayer"
        cost_scaling_factor: 3.0
        inflation_radius: 0.55
      voxel_layer:
        plugin: "nav2_costmap_2d::VoxelLayer"
        enabled: True
        publish_voxel_map: True
        origin_z: 0.0
        z_resolution: 0.05
        z_voxels: 16
        max_obstacle_height: 2.0
        mark_threshold: 0
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: True
          marking: True
          data_type: "LaserScan"
          raytrace_range: 3.0
          obstacle_range: 2.5
          transform_tolerance: 0.2
          observation_persistence: 0.0
          expected_update_rate: 0.0

global_costmap:
  global_costmap:
    ros__parameters:
      update_frequency: 1.0
      publish_frequency: 1.0
      global_frame: map
      robot_base_frame: base_link
      use_sim_time: False
      robot_radius: 0.22
      resolution: 0.05
      track_unknown_space: true
      plugins: ["static_layer", "obstacle_layer", "inflation_layer"]
      obstacle_layer:
        plugin: "nav2_costmap_2d::ObstacleLayer"
        enabled: True
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: True
          marking: True
          data_type: "LaserScan"
          raytrace_range: 3.0
          obstacle_range: 2.5
          transform_tolerance: 0.2
          observation_persistence: 0.0
          expected_update_rate: 0.0
      static_layer:
        plugin: "nav2_costmap_2d::StaticLayer"
        map_subscribe_transient_local: True
      inflation_layer:
        plugin: "nav2_costmap_2d::InflationLayer"
        cost_scaling_factor: 3.0
        inflation_radius: 0.55

planner_server:
  ros__parameters:
    expected_planner_frequency: 20.0
    planner_plugins: ["GridBased"]
    GridBased:
      plugin: "nav2_navfn_planner/NavfnPlanner"
      tolerance: 0.5
      use_astar: false
      allow_unknown: true

smoother_server:
  ros__parameters:
    smoother_plugins: ["simple_smoother"]
    simple_smoother:
      plugin: "nav2_smoother::SimpleSmoother"
      tolerance: 1.0e-10
      max_its: 1000
      w_smooth: 0.9
      w_data: 0.1

behavior_server:
  ros__parameters:
    costmap_topic: local_costmap/costmap_raw
    footprint_topic: local_costmap/published_footprint
    cycle_frequency: 10.0
    behavior_plugins: ["spin", "backup", "drive_on_heading", "wait"]
    spin:
      plugin: "nav2_behaviors/Spin"
    backup:
      plugin: "nav2_behaviors/BackUp"
    drive_on_heading:
      plugin: "nav2_behaviors/DriveOnHeading"
    wait:
      plugin: "nav2_behaviors/Wait"
    global_frame: odom
    robot_base_frame: base_link
    transform_tolerance: 0.1
    use_sim_time: false
    simulate_ahead_time: 2.0
    max_rotational_vel: 1.0
    min_rotational_vel: 0.4
    rotational_acc_lim: 3.2
```

### Best Practices for Navigation

1. **Parameter Tuning**: Carefully tune navigation parameters for your specific robot
2. **Sensor Fusion**: Combine multiple sensors for robust perception
3. **Recovery Behaviors**: Implement appropriate recovery behaviors
4. **Dynamic Obstacles**: Account for moving obstacles in the environment
5. **Localization Accuracy**: Ensure accurate localization for reliable navigation
6. **Safety**: Implement safety checks and emergency stops

### Summary

Navigation is a complex but essential capability for Physical AI systems. Navigation2 provides a robust framework for path planning and execution, while Isaac ROS enhances navigation with perception capabilities. By combining these technologies, you can create autonomous navigation systems that operate reliably in complex, dynamic environments.

In the next chapter, we'll explore humanoid robotics, focusing on kinematics and locomotion.