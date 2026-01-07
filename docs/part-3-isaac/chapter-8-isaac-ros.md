---
sidebar_label: 'Chapter 8: Isaac ROS'
title: 'Chapter 8: Isaac ROS & Hardware-Accelerated Perception'
---

# Chapter 8: Isaac ROS & Hardware-Accelerated Perception

## Isaac ROS Framework

Isaac ROS is NVIDIA's collection of hardware-accelerated perception packages for ROS 2. It bridges the gap between robotics and AI by providing optimized implementations of common perception tasks that leverage GPU acceleration.

### Isaac ROS Architecture

Isaac ROS consists of several key components:

1. **Hardware Acceleration**: Leverages CUDA, TensorRT, and RTX for acceleration
2. **ROS 2 Integration**: Seamless integration with ROS 2 ecosystem
3. **Modular Design**: Independent packages that can be used together or separately
4. **Optimized Algorithms**: GPU-accelerated implementations of common algorithms

### Installing Isaac ROS

Isaac ROS packages can be installed via apt or built from source:

```bash
# Install Isaac ROS packages
sudo apt update
sudo apt install ros-humble-isaac-ros-*  # Install all Isaac ROS packages

# Or install specific packages
sudo apt install ros-humble-isaac-ros-apriltag
sudo apt install ros-humble-isaac-ros-bitmask-msgs
sudo apt install ros-humble-isaac-ros-camera-intrinsic-calibrator
sudo apt install ros-humble-isaac-ros-dnn-inference
sudo apt install ros-humble-isaac-ros-image-ros
sudo apt install ros-humble-isaac-ros-people-segmentation
sudo apt install ros-humble-isaac-ros-realsense-ros
sudo apt install ros-humble-isaac-ros-segmentation-pointer-generator
sudo apt install ros-humble-isaac-ros-stereo-disparity
sudo apt install ros-humble-isaac-ros-visual-slam
```

### Isaac ROS Image Pipeline

The Isaac ROS Image Pipeline provides hardware-accelerated image processing:

```python
#!/usr/bin/env python3

"""
Isaac ROS Image Pipeline Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
from cuda import cudart
import cupy as cp


class IsaacImageProcessor(Node):
    def __init__(self):
        super().__init__('isaac_image_processor')
        
        # Create subscriber for raw camera image
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        # Create publisher for processed image
        self.publisher = self.create_publisher(
            Image,
            '/camera/image_processed',
            10
        )
        
        # CV Bridge for converting between ROS and OpenCV
        self.bridge = CvBridge()
        
        # Initialize CUDA context
        self.cuda_context = None
        self.initialize_cuda()
        
        self.get_logger().info('Isaac Image Processor initialized')

    def initialize_cuda(self):
        """Initialize CUDA context for GPU acceleration."""
        try:
            # Initialize CUDA
            err, self.cuda_context = cudart.cudaFree(0)  # Initialize CUDA context
            if err != 0:
                self.get_logger().error(f'CUDA initialization failed: {err}')
            else:
                self.get_logger().info('CUDA context initialized successfully')
        except ImportError:
            self.get_logger().warning('CUDA not available, using CPU processing')
        except Exception as e:
            self.get_logger().error(f'Error initializing CUDA: {e}')

    def image_callback(self, msg):
        """Process incoming image with hardware acceleration."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Process image using GPU acceleration
            processed_image = self.gpu_process_image(cv_image)
            
            # Convert back to ROS image
            result_msg = self.bridge.cv2_to_imgmsg(processed_image, encoding='bgr8')
            result_msg.header = msg.header
            
            # Publish processed image
            self.publisher.publish(result_msg)
            
            self.get_logger().debug('Published processed image')
            
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')

    def gpu_process_image(self, image):
        """Perform GPU-accelerated image processing."""
        try:
            # Transfer image to GPU memory
            gpu_image = cp.asarray(image)
            
            # Perform GPU-accelerated operations
            # Example: Edge detection using Sobel operator
            gray_gpu = cp.dot(gpu_image[...,:3], cp.array([0.2989, 0.5870, 0.1140]))  # RGB to grayscale
            
            # Sobel operators
            sobel_x = cp.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
            sobel_y = cp.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
            
            # Apply convolution (simplified)
            edges_x = cp.zeros_like(gray_gpu)
            edges_y = cp.zeros_like(gray_gpu)
            
            # Manual convolution for demonstration
            padded_gray = cp.pad(gray_gpu, 1, mode='edge')
            
            for i in range(1, padded_gray.shape[0]-1):
                for j in range(1, padded_gray.shape[1]-1):
                    region = padded_gray[i-1:i+2, j-1:j+2]
                    edges_x[i-1, j-1] = cp.sum(region * sobel_x)
                    edges_y[i-1, j-1] = cp.sum(region * sobel_y)
            
            # Combine gradients
            magnitude = cp.sqrt(edges_x**2 + edges_y**2)
            magnitude = cp.clip(magnitude, 0, 255).astype(cp.uint8)
            
            # Convert back to 3-channel for visualization
            result_gpu = cp.stack([magnitude, magnitude, magnitude], axis=2)
            
            # Transfer back to CPU
            result_cpu = cp.asnumpy(result_gpu)
            
            return result_cpu
            
        except Exception as e:
            self.get_logger().error(f'GPU processing error: {e}')
            # Fallback to CPU processing
            return self.cpu_process_image(image)

    def cpu_process_image(self, image):
        """Fallback CPU processing."""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Convert back to 3-channel
        result = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        return result


def main(args=None):
    rclpy.init(args=args)
    processor = IsaacImageProcessor()
    
    try:
        rclpy.spin(processor)
    except KeyboardInterrupt:
        pass
    finally:
        processor.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Isaac ROS DNN Inference

Deep Neural Network inference is accelerated using TensorRT:

```python
#!/usr/bin/env python3

"""
Isaac ROS DNN Inference Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
import numpy as np
import tensorrt as trt
import pycuda.driver as cuda
import pycuda.autoinit
import cv2


class IsaacDNNInference(Node):
    def __init__(self):
        super().__init__('isaac_dnn_inference')
        
        # Create subscriber for camera image
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        # Create publisher for inference results
        self.results_publisher = self.create_publisher(
            String,
            '/dnn_inference_results',
            10
        )
        
        # Initialize components
        self.bridge = CvBridge()
        self.engine = None
        self.context = None
        self.input_shape = None
        self.output_shape = None
        
        # Initialize TensorRT engine
        self.initialize_tensorrt()
        
        self.get_logger().info('Isaac DNN Inference node initialized')

    def initialize_tensorrt(self):
        """Initialize TensorRT engine."""
        try:
            # Load pre-built TensorRT engine (in practice, you'd load from file)
            # For this example, we'll simulate the initialization
            TRT_LOGGER = trt.Logger(trt.Logger.WARNING)
            
            # In a real implementation, you would:
            # 1. Load a serialized TensorRT engine file
            # 2. Create runtime and execution context
            # 3. Determine input/output shapes
            
            # Simulate engine properties
            self.input_shape = (1, 3, 224, 224)  # Batch, Channels, Height, Width
            self.output_shape = (1, 1000)  # Classification output
            
            self.get_logger().info('TensorRT engine initialized')
            
        except Exception as e:
            self.get_logger().error(f'TensorRT initialization failed: {e}')
            # Fallback to CPU inference
            self.get_logger().warning('Falling back to CPU inference')

    def preprocess_image(self, image):
        """Preprocess image for DNN inference."""
        # Resize image to model input size
        resized = cv2.resize(image, (224, 224))
        
        # Convert BGR to RGB
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        
        # Normalize pixel values
        normalized = rgb.astype(np.float32) / 255.0
        
        # Transpose from HWC to CHW
        transposed = np.transpose(normalized, (2, 0, 1))
        
        # Add batch dimension
        batched = np.expand_dims(transposed, axis=0)
        
        return batched

    def postprocess_output(self, output):
        """Postprocess DNN output."""
        # Convert to probabilities using softmax
        exp_output = np.exp(output - np.max(output))
        probabilities = exp_output / np.sum(exp_output)
        
        # Get top predictions
        top_indices = np.argsort(probabilities)[::-1][:5]  # Top 5
        top_probabilities = probabilities[top_indices]
        
        # Create result string
        results = []
        for i, (idx, prob) in enumerate(zip(top_indices, top_probabilities)):
            results.append(f"Top {i+1}: Class {idx} (confidence: {prob:.3f})")
        
        return "\n".join(results)

    def run_inference(self, input_data):
        """Run inference on input data."""
        try:
            # In a real implementation, you would:
            # 1. Copy input data to GPU memory
            # 2. Execute inference using TensorRT context
            # 3. Copy output data back to CPU
            
            # For this example, we'll simulate inference
            # with a random classification result
            output = np.random.rand(1000).astype(np.float32)
            
            return output
            
        except Exception as e:
            self.get_logger().error(f'Inference error: {e}')
            # Return dummy output
            return np.zeros(1000, dtype=np.float32)

    def image_callback(self, msg):
        """Process incoming image and run DNN inference."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Preprocess image
            input_data = self.preprocess_image(cv_image)
            
            # Run inference
            output = self.run_inference(input_data)
            
            # Postprocess results
            results_str = self.postprocess_output(output)
            
            # Publish results
            results_msg = String()
            results_msg.data = results_str
            self.results_publisher.publish(results_msg)
            
            self.get_logger().info(f'DNN Inference Results:\n{results_str}')
            
        except Exception as e:
            self.get_logger().error(f'Error in image callback: {e}')


def main(args=None):
    rclpy.init(args=args)
    inference_node = IsaacDNNInference()
    
    try:
        rclpy.spin(inference_node)
    except KeyboardInterrupt:
        pass
    finally:
        inference_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Isaac ROS AprilTag Detection

AprilTag detection is accelerated using GPU:

```python
#!/usr/bin/env python3

"""
Isaac ROS AprilTag Detection Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseArray
from geometry_msgs.msg import Pose
from cv_bridge import CvBridge
import cv2
import numpy as np
import pupil_apriltags as apriltag  # Alternative to original apriltag library


class IsaacAprilTagDetector(Node):
    def __init__(self):
        super().__init__('isaac_april_tag_detector')
        
        # Create subscriber for camera image
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        # Create publisher for detected tag poses
        self.pose_publisher = self.create_publisher(
            PoseArray,
            '/apriltag_poses',
            10
        )
        
        # Initialize components
        self.bridge = CvBridge()
        
        # Initialize AprilTag detector
        self.detector = apriltag.Detector(families='tag36h11')
        
        # Camera intrinsic parameters (these should be calibrated)
        self.camera_matrix = np.array([
            [615.0, 0.0, 320.0],  # fx, 0, cx
            [0.0, 615.0, 240.0],  # 0, fy, cy
            [0.0, 0.0, 1.0]       # 0, 0, 1
        ])
        
        # Distortion coefficients (assumed to be corrected)
        self.dist_coeffs = np.zeros((4, 1))
        
        self.get_logger().info('Isaac AprilTag Detector initialized')

    def image_callback(self, msg):
        """Process incoming image and detect AprilTags."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Convert to grayscale
            gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
            
            # Detect AprilTags
            tags = self.detector.detect(
                gray,
                estimate_tag_pose=True,
                camera_params=(self.camera_matrix[0, 0], self.camera_matrix[1, 1], 
                             self.camera_matrix[0, 2], self.camera_matrix[1, 2]),
                tag_size=0.16  # Size of tag in meters (adjust as needed)
            )
            
            # Create pose array message
            pose_array = PoseArray()
            pose_array.header = msg.header
            
            # Process detected tags
            for tag in tags:
                # Get tag pose (rotation vector and translation vector)
                if hasattr(tag, 'pose_R') and hasattr(tag, 'pose_t'):
                    # Convert rotation vector to rotation matrix
                    rvec = tag.pose_R
                    tvec = tag.pose_t
                    
                    # Convert to transformation matrix
                    R, _ = cv2.Rodrigues(rvec)
                    
                    # Create pose from transformation
                    pose = Pose()
                    pose.position.x = float(tvec[0])
                    pose.position.y = float(tvec[1])
                    pose.position.z = float(tvec[2])
                    
                    # Convert rotation matrix to quaternion
                    qw, qx, qy, qz = self.rotation_matrix_to_quaternion(R)
                    pose.orientation.w = qw
                    pose.orientation.x = qx
                    pose.orientation.y = qy
                    pose.orientation.z = qz
                    
                    pose_array.poses.append(pose)
                    
                    # Draw tag on image for visualization
                    self.draw_tag_outline(cv_image, tag.corners)
                    
                    self.get_logger().info(f'Detected tag {tag.tag_id} at position: '
                                         f'({tvec[0][0]:.2f}, {tvec[1][0]:.2f}, {tvec[2][0]:.2f})')
            
            # Publish poses
            if pose_array.poses:
                self.pose_publisher.publish(pose_array)
            
            # For visualization, we could publish the annotated image
            # (not implemented here for simplicity)
            
        except Exception as e:
            self.get_logger().error(f'Error in AprilTag detection: {e}')

    def draw_tag_outline(self, image, corners):
        """Draw outline of detected tag on image."""
        corners = np.array(corners, dtype=int)
        cv2.polylines(image, [corners], isClosed=True, color=(0, 255, 0), thickness=2)
        
        # Draw center
        center = tuple(map(int, np.mean(corners, axis=0)))
        cv2.circle(image, center, 5, (0, 0, 255), -1)

    def rotation_matrix_to_quaternion(self, R):
        """Convert rotation matrix to quaternion."""
        # Method from https://www.euclideanspace.com/maths/geometry/rotations/conversions/matrixToQuaternion/
        trace = np.trace(R)
        
        if trace > 0:
            s = np.sqrt(trace + 1.0) * 2  # s = 4 * qw
            qw = 0.25 * s
            qx = (R[2, 1] - R[1, 2]) / s
            qy = (R[0, 2] - R[2, 0]) / s
            qz = (R[1, 0] - R[0, 1]) / s
        elif (R[0, 0] > R[1, 1]) and (R[0, 0] > R[2, 2]):
            s = np.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2]) * 2  # s = 4 * qx
            qw = (R[2, 1] - R[1, 2]) / s
            qx = 0.25 * s
            qy = (R[0, 1] + R[1, 0]) / s
            qz = (R[0, 2] + R[2, 0]) / s
        elif R[1, 1] > R[2, 2]:
            s = np.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2]) * 2  # s = 4 * qy
            qw = (R[0, 2] - R[2, 0]) / s
            qx = (R[0, 1] + R[1, 0]) / s
            qy = 0.25 * s
            qz = (R[1, 2] + R[2, 1]) / s
        else:
            s = np.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1]) * 2  # s = 4 * qz
            qw = (R[1, 0] - R[0, 1]) / s
            qx = (R[0, 2] + R[2, 0]) / s
            qy = (R[1, 2] + R[2, 1]) / s
            qz = 0.25 * s
        
        # Normalize quaternion
        norm = np.sqrt(qw*qw + qx*qx + qy*qy + qz*qz)
        return qw/norm, qx/norm, qy/norm, qz/norm


def main(args=None):
    rclpy.init(args=args)
    detector = IsaacAprilTagDetector()
    
    try:
        rclpy.spin(detector)
    except KeyboardInterrupt:
        pass
    finally:
        detector.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Isaac ROS Visual SLAM

Visual SLAM is accelerated using GPU for feature extraction and matching:

```python
#!/usr/bin/env python3

"""
Isaac ROS Visual SLAM Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped
from cv_bridge import CvBridge
import numpy as np
import cv2
from scipy.spatial.transform import Rotation as R


class IsaacVisualSLAM(Node):
    def __init__(self):
        super().__init__('isaac_visual_slam')
        
        # Create subscriber for camera image
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        # Create publisher for estimated pose
        self.pose_publisher = self.create_publisher(
            PoseStamped,
            '/visual_slam/pose',
            10
        )
        
        # Initialize components
        self.bridge = CvBridge()
        
        # Initialize ORB detector (GPU-accelerated in Isaac ROS)
        self.orb = cv2.ORB_create(nfeatures=2000)
        
        # FLANN matcher for feature matching
        FLANN_INDEX_LSH = 6
        index_params = dict(algorithm=FLANN_INDEX_LSH, table_number=6, key_size=12, multi_probe_level=1)
        search_params = dict(checks=50)
        self.flann = cv2.FlannBasedMatcher(index_params, search_params)
        
        # Camera parameters
        self.camera_matrix = np.array([
            [615.0, 0.0, 320.0],
            [0.0, 615.0, 240.0],
            [0.0, 0.0, 1.0]
        ])
        
        # Previous frame data
        self.prev_image = None
        self.prev_kp = None
        self.prev_desc = None
        
        # Estimated pose
        self.position = np.array([0.0, 0.0, 0.0])
        self.orientation = R.from_quat([0, 0, 0, 1])  # Identity rotation
        
        # Tracking state
        self.initialized = False
        
        self.get_logger().info('Isaac Visual SLAM initialized')

    def image_callback(self, msg):
        """Process incoming image for SLAM."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='mono8')
            
            # Detect and compute features
            kp, desc = self.orb.detectAndCompute(cv_image, None)
            
            if desc is not None and len(desc) >= 10:  # Need enough features
                if not self.initialized:
                    # Initialize with first frame
                    self.prev_image = cv_image
                    self.prev_kp = kp
                    self.prev_desc = desc
                    self.initialized = True
                    self.get_logger().info('SLAM initialized')
                else:
                    # Match features with previous frame
                    matches = self.match_features(self.prev_desc, desc)
                    
                    if len(matches) >= 10:  # Enough matches for pose estimation
                        # Estimate motion
                        motion = self.estimate_motion(
                            self.prev_kp, kp, matches, cv_image.shape
                        )
                        
                        if motion is not None:
                            # Update pose
                            self.update_pose(motion)
                            
                            # Publish pose
                            self.publish_pose(msg.header)
                    
                    # Update previous frame data
                    self.prev_image = cv_image
                    self.prev_kp = kp
                    self.prev_desc = desc
            else:
                self.get_logger().debug('Not enough features detected')
                
        except Exception as e:
            self.get_logger().error(f'Error in SLAM: {e}')

    def match_features(self, desc1, desc2):
        """Match features between two frames."""
        if desc1 is None or desc2 is None:
            return []
        
        try:
            matches = self.flann.knnMatch(desc1, desc2, k=2)
            
            # Apply Lowe's ratio test
            good_matches = []
            for match_pair in matches:
                if len(match_pair) == 2:
                    m, n = match_pair
                    if m.distance < 0.7 * n.distance:
                        good_matches.append(m)
            
            return good_matches
        except Exception as e:
            self.get_logger().error(f'Feature matching error: {e}')
            return []

    def estimate_motion(self, prev_kp, curr_kp, matches, img_shape):
        """Estimate motion between frames."""
        if len(matches) < 10:
            return None
        
        # Get matched keypoints
        prev_pts = np.float32([prev_kp[m.queryIdx].pt for m in matches]).reshape(-1, 1, 2)
        curr_pts = np.float32([curr_kp[m.trainIdx].pt for m in matches]).reshape(-1, 1, 2)
        
        # Compute essential matrix
        E, mask = cv2.findEssentialMat(
            curr_pts, prev_pts, self.camera_matrix, 
            method=cv2.RANSAC, prob=0.999, threshold=1.0
        )
        
        if E is None or len(E) == 0:
            return None
        
        # Decompose essential matrix
        _, R, t, _ = cv2.recoverPose(E, curr_pts, prev_pts, self.camera_matrix)
        
        # Convert rotation matrix to rotation vector
        rvec, _ = cv2.Rodrigues(R)
        
        # Scale translation based on image size (rough estimation)
        # In a real implementation, you'd have scale information
        scale_factor = 0.01  # Adjust based on known scale
        t_scaled = t.flatten() * scale_factor
        
        return {
            'rotation_vec': rvec.flatten(),
            'translation': t_scaled
        }

    def update_pose(self, motion):
        """Update estimated pose based on motion."""
        # Convert rotation vector to rotation matrix
        R_motion, _ = cv2.Rodrigues(motion['rotation_vec'])
        
        # Update orientation
        rot_current = self.orientation.as_matrix()
        rot_new = R_motion @ rot_current
        self.orientation = R.from_matrix(rot_new)
        
        # Update position
        # Transform translation to world coordinates
        translation_world = rot_current @ motion['translation']
        self.position += translation_world

    def publish_pose(self, header):
        """Publish estimated pose."""
        pose_msg = PoseStamped()
        pose_msg.header = header
        pose_msg.header.frame_id = 'map'  # Assuming map frame
        
        # Set position
        pose_msg.pose.position.x = float(self.position[0])
        pose_msg.pose.position.y = float(self.position[1])
        pose_msg.pose.position.z = float(self.position[2])
        
        # Set orientation
        quat = self.orientation.as_quat()
        pose_msg.pose.orientation.w = float(quat[0])
        pose_msg.pose.orientation.x = float(quat[1])
        pose_msg.pose.orientation.y = float(quat[2])
        pose_msg.pose.orientation.z = float(quat[3])
        
        self.pose_publisher.publish(pose_msg)

        self.get_logger().debug(f'SLAM Pose: pos=({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f}), '
                              f'quat=({quat[0]:.2f}, {quat[1]:.2f}, {quat[2]:.2f}, {quat[3]:.2f})')


def main(args=None):
    rclpy.init(args=args)
    slam_node = IsaacVisualSLAM()
    
    try:
        rclpy.spin(slam_node)
    except KeyboardInterrupt:
        pass
    finally:
        slam_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Isaac ROS Manipulator

Isaac ROS also includes packages for manipulator control:

```python
#!/usr/bin/env python3

"""
Isaac ROS Manipulator Control Example
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Float64MultiArray
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import numpy as np
from scipy.spatial.transform import Rotation as R


class IsaacManipulatorController(Node):
    def __init__(self):
        super().__init__('isaac_manipulator_controller')
        
        # Create subscriber for target pose
        self.target_sub = self.create_subscription(
            PoseStamped,
            '/manipulator/target_pose',
            self.target_callback,
            10
        )
        
        # Create publisher for joint commands
        self.joint_cmd_pub = self.create_publisher(
            JointTrajectory,
            '/joint_trajectory_controller/joint_trajectory',
            10
        )
        
        # Create subscriber for current joint states
        self.joint_state_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )
        
        # Initialize manipulator parameters
        self.joint_names = ['joint1', 'joint2', 'joint3', 'joint4', 'joint5', 'joint6']
        self.current_joint_positions = [0.0] * len(self.joint_names)
        
        # Robot DH parameters (example for 6-DOF manipulator)
        self.dh_params = [
            {'a': 0, 'alpha': -np.pi/2, 'd': 0.333, 'theta': 0},
            {'a': 0.316, 'alpha': np.pi/2, 'd': 0, 'theta': 0},
            {'a': 0, 'alpha': np.pi/2, 'd': 0.384, 'theta': 0},
            {'a': 0.0825, 'alpha': -np.pi/2, 'd': 0, 'theta': 0},
            {'a': -0.0825, 'alpha': np.pi/2, 'd': 0.384, 'theta': 0},
            {'a': 0.088, 'alpha': 0, 'd': 0.107, 'theta': 0}
        ]
        
        self.get_logger().info('Isaac Manipulator Controller initialized')

    def joint_state_callback(self, msg):
        """Update current joint positions."""
        for i, name in enumerate(self.joint_names):
            if name in msg.name:
                idx = msg.name.index(name)
                self.current_joint_positions[i] = msg.position[idx]

    def target_callback(self, msg):
        """Handle target pose and compute joint angles."""
        target_pose = msg.pose
        
        # Extract target position and orientation
        target_pos = np.array([
            target_pose.position.x,
            target_pose.position.y,
            target_pose.position.z
        ])
        
        target_rot = R.from_quat([
            target_pose.orientation.x,
            target_pose.orientation.y,
            target_pose.orientation.z,
            target_pose.orientation.w
        ]).as_matrix()
        
        # Compute inverse kinematics
        joint_angles = self.inverse_kinematics(target_pos, target_rot)
        
        if joint_angles is not None:
            # Publish joint trajectory
            self.publish_joint_trajectory(joint_angles)
            self.get_logger().info(f'Moved to target: pos=({target_pos[0]:.2f}, {target_pos[1]:.2f}, {target_pos[2]:.2f})')
        else:
            self.get_logger().warn('Could not reach target pose')

    def inverse_kinematics(self, target_pos, target_rot):
        """Compute inverse kinematics for target pose."""
        # This is a simplified implementation
        # In practice, you'd use more sophisticated IK solvers
        
        # For this example, we'll use a geometric approach for a simplified arm
        # This is a placeholder implementation
        try:
            # Calculate joint angles geometrically
            # This is a simplified 3-DOF example (shoulder, elbow, wrist)
            
            # Get end effector position relative to base
            L1 = 0.333  # Length of first segment
            L2 = 0.384  # Length of second segment
            L3 = 0.107  # Length of third segment
            
            # Project target onto horizontal plane for shoulder joint
            r = np.sqrt(target_pos[0]**2 + target_pos[1]**2)
            alpha = np.arctan2(target_pos[1], target_pos[0])
            
            # Calculate distance from base to target in vertical plane
            d = np.sqrt((r)**2 + (target_pos[2] - L1)**2)
            
            # Check if target is reachable
            if d > (L2 + L3):
                self.get_logger().warn('Target out of reach')
                return None
            
            # Calculate elbow angle using law of cosines
            cos_beta = (L2**2 + L3**2 - d**2) / (2 * L2 * L3)
            if abs(cos_beta) > 1:
                return None
                
            beta = np.arccos(cos_beta)
            elbow_angle = np.pi - beta
            
            # Calculate shoulder angle
            gamma = np.arctan2(target_pos[2] - L1, r)
            delta = np.arccos((L2**2 + d**2 - L3**2) / (2 * L2 * d))
            shoulder_angle = gamma + delta
            
            # Calculate wrist angle to achieve desired orientation
            # This is simplified - in reality, orientation affects multiple joints
            wrist_angle = 0  # Placeholder
            
            # Return joint angles (first 3 joints calculated, others remain at current position)
            joint_angles = [
                alpha,           # Shoulder rotation
                shoulder_angle,  # Shoulder lift
                elbow_angle,     # Elbow
                wrist_angle,     # Wrist rotation
                0.0,             # Wrist pitch
                0.0              # Gripper
            ]
            
            # Ensure joint limits are respected
            joint_limits = [(-np.pi, np.pi)] * len(joint_angles)
            for i, (angle, (min_limit, max_limit)) in enumerate(zip(joint_angles, joint_limits)):
                if angle < min_limit or angle > max_limit:
                    self.get_logger().warn(f'Joint {i} angle {angle} exceeds limits [{min_limit}, {max_limit}]')
                    # Adjust angle to nearest limit
                    joint_angles[i] = np.clip(angle, min_limit, max_limit)
            
            return joint_angles
            
        except Exception as e:
            self.get_logger().error(f'IKError: {e}')
            return None

    def publish_joint_trajectory(self, joint_angles):
        """Publish joint trajectory command."""
        traj_msg = JointTrajectory()
        traj_msg.joint_names = self.joint_names
        
        point = JointTrajectoryPoint()
        point.positions = [float(angle) for angle in joint_angles]
        point.velocities = [0.0] * len(joint_angles)  # Start with zero velocity
        point.accelerations = [0.0] * len(joint_angles)
        point.effort = [0.0] * len(joint_angles)
        point.time_from_start.sec = 2  # Take 2 seconds to reach target
        point.time_from_start.nanosec = 0
        
        traj_msg.points = [point]
        
        self.joint_cmd_pub.publish(traj_msg)


def main(args=None):
    rclpy.init(args=args)
    controller = IsaacManipulatorController()
    
    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Performance Optimization Tips

1. **Batch Processing**: Process multiple frames together when possible
2. **Memory Management**: Efficiently manage GPU memory allocation
3. **Pipeline Optimization**: Chain operations to minimize data transfers
4. **Precision Selection**: Use appropriate precision (FP16 vs FP32) for your needs
5. **Kernel Optimization**: Optimize CUDA kernels for your specific use case

### Best Practices for Isaac ROS

1. **Calibration**: Ensure proper camera calibration for accurate results
2. **Validation**: Regularly validate results against ground truth
3. **Resource Management**: Monitor GPU utilization and memory usage
4. **Error Handling**: Implement robust error handling for fallbacks
5. **Testing**: Test with various lighting and environmental conditions

### Summary

Isaac ROS provides powerful hardware-accelerated perception capabilities that significantly improve the performance of Physical AI systems. By leveraging GPU acceleration for common robotics tasks like image processing, DNN inference, and SLAM, Isaac ROS enables real-time processing of complex perception tasks that would be impossible on CPU alone.

In the next chapter, we'll explore navigation and path planning with Isaac ROS and Nav2.