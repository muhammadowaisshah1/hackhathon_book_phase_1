---
sidebar_label: 'Chapter 10: Humanoid Kinematics'
title: 'Chapter 10: Humanoid Kinematics & Bipedal Locomotion'
---

# Chapter 10: Humanoid Kinematics & Bipedal Locomotion

## Understanding Humanoid Robot Kinematics

Humanoid robots represent one of the most challenging areas in robotics, requiring sophisticated control of multiple degrees of freedom to achieve stable locomotion and manipulation. This chapter covers the kinematics of humanoid robots and the principles of bipedal locomotion.

### Humanoid Robot Anatomy

Humanoid robots typically have the following structure:

- **Trunk**: Central body with head attachment
- **Head**: Contains cameras and sensors
- **Arms**: Two arms with shoulders, elbows, wrists, and hands
- **Legs**: Two legs with hips, knees, ankles, and feet
- **Degrees of Freedom**: Typically 20-40+ DOF for full mobility

### Forward Kinematics

Forward kinematics calculates the position of end-effectors (hands, feet) given joint angles. For a humanoid robot, this involves multiple kinematic chains.

```python
#!/usr/bin/env python3

"""
Humanoid Forward Kinematics Example
"""

import numpy as np
from scipy.spatial.transform import Rotation as R
import math


class HumanoidKinematics:
    def __init__(self):
        # Robot dimensions (in meters)
        self.body_params = {
            'hip_width': 0.25,
            'torso_height': 0.6,
            'upper_leg_length': 0.4,
            'lower_leg_length': 0.4,
            'upper_arm_length': 0.3,
            'lower_arm_length': 0.3,
            'head_height': 0.15
        }
        
        # Joint limits (in radians)
        self.joint_limits = {
            'hip_pitch': (-1.57, 0.5),
            'hip_roll': (-0.5, 0.5),
            'hip_yaw': (-0.5, 0.5),
            'knee_pitch': (0, 2.5),
            'ankle_pitch': (-0.5, 0.5),
            'ankle_roll': (-0.5, 0.5),
            'shoulder_pitch': (-2.0, 2.0),
            'shoulder_roll': (-1.57, 1.57),
            'shoulder_yaw': (-2.0, 2.0),
            'elbow_pitch': (0, 2.5),
            'wrist_pitch': (-1.0, 1.0),
            'wrist_yaw': (-1.0, 1.0)
        }
    
    def dh_transform(self, a, alpha, d, theta):
        """Calculate Denavit-Hartenberg transformation matrix."""
        ct = math.cos(theta)
        st = math.sin(theta)
        ca = math.cos(alpha)
        sa = math.sin(alpha)
        
        transform = np.array([
            [ct, -st * ca, st * sa, a * ct],
            [st, ct * ca, -ct * sa, a * st],
            [0, sa, ca, d],
            [0, 0, 0, 1]
        ])
        
        return transform
    
    def compute_right_leg_fk(self, hip_angles, knee_angle, ankle_angles):
        """Compute forward kinematics for right leg."""
        hip_pitch, hip_roll, hip_yaw = hip_angles
        ankle_pitch, ankle_roll = ankle_angles
        
        # Get body parameters
        upper_leg = self.body_params['upper_leg_length']
        lower_leg = self.body_params['lower_leg_length']
        hip_offset = self.body_params['hip_width'] / 2
        
        # Hip transformations
        T_hip_yaw = self.dh_transform(0, 0, 0, hip_yaw)
        T_hip_roll = self.dh_transform(0, -math.pi/2, 0, hip_roll)
        T_hip_pitch = self.dh_transform(0, math.pi/2, 0, hip_pitch)
        
        # Upper leg (thigh)
        T_upper_leg = self.dh_transform(0, -math.pi/2, -upper_leg, 0)
        
        # Knee
        T_knee = self.dh_transform(0, math.pi/2, 0, knee_angle)
        
        # Lower leg (shin)
        T_lower_leg = self.dh_transform(0, -math.pi/2, -lower_leg, 0)
        
        # Ankle
        T_ankle_roll = self.dh_transform(0, math.pi/2, 0, ankle_roll)
        T_ankle_pitch = self.dh_transform(0, 0, 0, ankle_pitch)
        
        # Combine transformations
        T_total = (T_hip_yaw @ T_hip_roll @ T_hip_pitch @ 
                   T_upper_leg @ T_knee @ T_lower_leg @ 
                   T_ankle_roll @ T_ankle_pitch)
        
        # Adjust for hip offset in the robot's coordinate system
        T_total[1, 3] -= hip_offset  # Y offset for right leg
        
        return T_total
    
    def compute_left_leg_fk(self, hip_angles, knee_angle, ankle_angles):
        """Compute forward kinematics for left leg."""
        hip_pitch, hip_roll, hip_yaw = hip_angles
        ankle_pitch, ankle_roll = ankle_angles
        
        # Get body parameters
        upper_leg = self.body_params['upper_leg_length']
        lower_leg = self.body_params['lower_leg_length']
        hip_offset = self.body_params['hip_width'] / 2
        
        # Hip transformations
        T_hip_yaw = self.dh_transform(0, 0, 0, hip_yaw)
        T_hip_roll = self.dh_transform(0, -math.pi/2, 0, hip_roll)
        T_hip_pitch = self.dh_transform(0, math.pi/2, 0, hip_pitch)
        
        # Upper leg (thigh)
        T_upper_leg = self.dh_transform(0, -math.pi/2, -upper_leg, 0)
        
        # Knee
        T_knee = self.dh_transform(0, math.pi/2, 0, knee_angle)
        
        # Lower leg (shin)
        T_lower_leg = self.dh_transform(0, -math.pi/2, -lower_leg, 0)
        
        # Ankle
        T_ankle_roll = self.dh_transform(0, math.pi/2, 0, ankle_roll)
        T_ankle_pitch = self.dh_transform(0, 0, 0, ankle_pitch)
        
        # Combine transformations
        T_total = (T_hip_yaw @ T_hip_roll @ T_hip_pitch @ 
                   T_upper_leg @ T_knee @ T_lower_leg @ 
                   T_ankle_roll @ T_ankle_pitch)
        
        # Adjust for hip offset in the robot's coordinate system
        T_total[1, 3] += hip_offset  # Y offset for left leg
        
        return T_total
    
    def compute_right_arm_fk(self, shoulder_angles, elbow_angle, wrist_angles):
        """Compute forward kinematics for right arm."""
        shoulder_pitch, shoulder_roll, shoulder_yaw = shoulder_angles
        wrist_pitch, wrist_yaw = wrist_angles
        
        # Get body parameters
        upper_arm = self.body_params['upper_arm_length']
        lower_arm = self.body_params['lower_arm_length']
        shoulder_offset = 0.1  # Offset from torso
        
        # Shoulder transformations
        T_shoulder_yaw = self.dh_transform(0, 0, 0, shoulder_yaw)
        T_shoulder_roll = self.dh_transform(0, -math.pi/2, 0, shoulder_roll)
        T_shoulder_pitch = self.dh_transform(0, math.pi/2, 0, shoulder_pitch)
        
        # Upper arm
        T_upper_arm = self.dh_transform(0, -math.pi/2, -upper_arm, 0)
        
        # Elbow
        T_elbow = self.dh_transform(0, math.pi/2, 0, elbow_angle)
        
        # Lower arm
        T_lower_arm = self.dh_transform(0, -math.pi/2, -lower_arm, 0)
        
        # Wrist
        T_wrist_yaw = self.dh_transform(0, math.pi/2, 0, wrist_yaw)
        T_wrist_pitch = self.dh_transform(0, 0, 0, wrist_pitch)
        
        # Combine transformations
        T_total = (T_shoulder_yaw @ T_shoulder_roll @ T_shoulder_pitch @ 
                   T_upper_arm @ T_elbow @ T_lower_arm @ 
                   T_wrist_yaw @ T_wrist_pitch)
        
        # Adjust for shoulder offset
        T_total[1, 3] -= shoulder_offset  # Y offset for right arm
        
        return T_total
    
    def compute_head_fk(self, neck_angles):
        """Compute forward kinematics for head."""
        pitch, yaw = neck_angles
        
        # Get body parameters
        torso_height = self.body_params['torso_height']
        head_height = self.body_params['head_height']
        
        # Translation to head position
        T_body_to_head = np.eye(4)
        T_body_to_head[2, 3] = torso_height  # Move up to head level
        
        # Neck rotation
        T_neck_yaw = self.dh_transform(0, 0, 0, yaw)
        T_neck_pitch = self.dh_transform(0, -math.pi/2, 0, pitch)
        
        # Head offset
        T_head_offset = np.eye(4)
        T_head_offset[2, 3] = head_height / 2  # Half head height
        
        # Combine transformations
        T_total = T_body_to_head @ T_neck_yaw @ T_neck_pitch @ T_head_offset
        
        return T_total
    
    def get_end_effector_positions(self, joint_angles):
        """Get positions of all end effectors."""
        # Extract joint angles
        right_hip = joint_angles[0:3]      # hip_pitch, hip_roll, hip_yaw
        right_knee = joint_angles[3]       # knee_angle
        right_ankle = joint_angles[4:6]    # ankle_pitch, ankle_roll
        
        left_hip = joint_angles[6:9]       # hip_pitch, hip_roll, hip_yaw
        left_knee = joint_angles[9]        # knee_angle
        left_ankle = joint_angles[10:12]   # ankle_pitch, ankle_roll
        
        right_shoulder = joint_angles[12:15]  # shoulder_pitch, shoulder_roll, shoulder_yaw
        right_elbow = joint_angles[15]        # elbow_angle
        right_wrist = joint_angles[16:18]     # wrist_pitch, wrist_yaw
        
        neck_angles = joint_angles[18:20]     # neck_pitch, neck_yaw
        
        # Compute FK for each chain
        right_foot_T = self.compute_right_leg_fk(right_hip, right_knee, right_ankle)
        left_foot_T = self.compute_left_leg_fk(left_hip, left_knee, left_ankle)
        right_hand_T = self.compute_right_arm_fk(right_shoulder, right_elbow, right_wrist)
        head_T = self.compute_head_fk(neck_angles)
        
        # Extract positions
        right_foot_pos = right_foot_T[:3, 3]
        left_foot_pos = left_foot_T[:3, 3]
        right_hand_pos = right_hand_T[:3, 3]
        head_pos = head_T[:3, 3]
        
        return {
            'right_foot': right_foot_pos,
            'left_foot': left_foot_pos,
            'right_hand': right_hand_pos,
            'head': head_pos
        }


def main():
    # Initialize kinematics
    kinematics = HumanoidKinematics()
    
    # Example joint angles (in radians)
    # Format: [right_leg, left_leg, right_arm, neck]
    joint_angles = np.array([
        # Right leg: hip_pitch, hip_roll, hip_yaw, knee, ankle_pitch, ankle_roll
        -0.1, 0.0, 0.0, 0.2, 0.0, 0.0,
        # Left leg: hip_pitch, hip_roll, hip_yaw, knee, ankle_pitch, ankle_roll
        -0.1, 0.0, 0.0, 0.2, 0.0, 0.0,
        # Right arm: shoulder_pitch, shoulder_roll, shoulder_yaw, elbow, wrist_pitch, wrist_yaw
        0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
        # Neck: pitch, yaw
        0.0, 0.0
    ])
    
    # Calculate end effector positions
    positions = kinematics.get_end_effector_positions(joint_angles)
    
    print("End Effector Positions:")
    for name, pos in positions.items():
        print(f"{name}: ({pos[0]:.3f}, {pos[1]:.3f}, {pos[2]:.3f})")


if __name__ == '__main__':
    main()
```

### Inverse Kinematics

Inverse kinematics solves for joint angles given desired end-effector positions. This is more complex than forward kinematics and often requires numerical methods.

```python
#!/usr/bin/env python3

"""
Humanoid Inverse Kinematics Example
"""

import numpy as np
from scipy.optimize import minimize
import math


class HumanoidInverseKinematics:
    def __init__(self):
        self.kinematics = HumanoidKinematics()
    
    def leg_ik_objective(self, joint_vars, target_pos, leg_type='right'):
        """Objective function for leg inverse kinematics."""
        # joint_vars contains [hip_pitch, hip_roll, hip_yaw, knee_angle, ankle_pitch, ankle_roll]
        hip_angles = joint_vars[0:3]
        knee_angle = joint_vars[3]
        ankle_angles = joint_vars[4:6]
        
        if leg_type == 'right':
            T_foot = self.kinematics.compute_right_leg_fk(hip_angles, knee_angle, ankle_angles)
        else:  # left
            T_foot = self.kinematics.compute_left_leg_fk(hip_angles, knee_angle, ankle_angles)
        
        current_pos = T_foot[:3, 3]
        
        # Calculate error
        pos_error = np.linalg.norm(current_pos - target_pos)
        
        # Add joint limit penalties
        penalty = 0
        for i, angle in enumerate(joint_vars):
            limits = self.kinematics.joint_limits[list(self.kinematics.joint_limits.keys())[i]]
            if angle < limits[0] or angle > limits[1]:
                penalty += 100  # Large penalty for violating limits
        
        return pos_error + penalty
    
    def solve_leg_ik(self, target_pos, leg_type='right', initial_guess=None):
        """Solve inverse kinematics for a leg."""
        if initial_guess is None:
            # Default standing position
            initial_guess = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        
        # Optimize to find joint angles
        result = minimize(
            self.leg_ik_objective,
            initial_guess,
            args=(target_pos, leg_type),
            method='BFGS'
        )
        
        if result.success:
            return result.x
        else:
            print(f"Leg IK failed: {result.message}")
            return None
    
    def arm_ik_objective(self, joint_vars, target_pos, target_orient=None):
        """Objective function for arm inverse kinematics."""
        # joint_vars contains [shoulder_pitch, shoulder_roll, shoulder_yaw, elbow_angle, wrist_pitch, wrist_yaw]
        shoulder_angles = joint_vars[0:3]
        elbow_angle = joint_vars[3]
        wrist_angles = joint_vars[4:6]
        
        T_hand = self.kinematics.compute_right_arm_fk(shoulder_angles, elbow_angle, wrist_angles)
        
        current_pos = T_hand[:3, 3]
        
        # Calculate position error
        pos_error = np.linalg.norm(current_pos - target_pos)
        
        # Calculate orientation error if provided
        orient_error = 0
        if target_orient is not None:
            current_orient = T_hand[:3, :3]
            # Simplified orientation error calculation
            orient_error = np.arccos(np.clip((np.trace(target_orient.T @ current_orient) - 1) / 2, -1, 1))
        
        # Add joint limit penalties
        penalty = 0
        joint_names = ['shoulder_pitch', 'shoulder_roll', 'shoulder_yaw', 'elbow_pitch', 'wrist_pitch', 'wrist_yaw']
        for i, (angle, joint_name) in enumerate(zip(joint_vars, joint_names)):
            if joint_name in self.kinematics.joint_limits:
                limits = self.kinematics.joint_limits[joint_name]
                if angle < limits[0] or angle > limits[1]:
                    penalty += 100  # Large penalty for violating limits
        
        return pos_error + 0.1 * orient_error + penalty
    
    def solve_arm_ik(self, target_pos, target_orient=None, initial_guess=None):
        """Solve inverse kinematics for the arm."""
        if initial_guess is None:
            # Default position (arm hanging down)
            initial_guess = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        
        # Optimize to find joint angles
        result = minimize(
            self.arm_ik_objective,
            initial_guess,
            args=(target_pos, target_orient),
            method='BFGS'
        )
        
        if result.success:
            return result.x
        else:
            print(f"Arm IK failed: {result.message}")
            return None
    
    def center_of_mass(self, joint_angles):
        """Calculate approximate center of mass."""
        # Simplified CoM calculation
        # In reality, this would use detailed mass properties for each link
        
        positions = self.kinematics.get_end_effector_positions(joint_angles)
        
        # Approximate masses (in kg)
        masses = {
            'torso': 5.0,
            'head': 1.0,
            'right_arm': 1.5,
            'left_arm': 1.5,
            'right_leg': 2.0,
            'left_leg': 2.0
        }
        
        # Approximate positions
        pos = {
            'torso': np.array([0, 0, 0.3]),  # Torso center
            'head': positions['head'],
            'right_arm': positions['right_hand'],
            'left_arm': np.array([0, -0.3, 0.5]),  # Approximate left hand position
            'right_leg': positions['right_foot'],
            'left_leg': positions['left_foot']
        }
        
        # Calculate weighted average
        total_mass = sum(masses.values())
        com = np.zeros(3)
        
        for part, mass in masses.items():
            com += mass * pos[part]
        
        com /= total_mass
        
        return com


def main():
    ik_solver = HumanoidInverseKinematics()
    
    # Example: Move right foot to a specific position
    target_foot_pos = np.array([0.0, -0.1, -0.8])  # In front and slightly to the side
    
    print(f"Solving IK for right foot to position: {target_foot_pos}")
    
    joint_solution = ik_solver.solve_leg_ik(target_foot_pos, leg_type='right')
    
    if joint_solution is not None:
        print(f"Solution found: {joint_solution}")
        
        # Verify the solution
        kinematics = HumanoidKinematics()
        test_angles = np.zeros(20)  # Full humanoid pose
        test_angles[0:6] = joint_solution  # Apply to right leg
        
        positions = kinematics.get_end_effector_positions(test_angles)
        actual_pos = positions['right_foot']
        
        print(f"Actual foot position: {actual_pos}")
        print(f"Position error: {np.linalg.norm(actual_pos - target_foot_pos):.4f}")
    else:
        print("IK solution failed")


if __name__ == '__main__':
    main()
```

### Bipedal Locomotion

Achieving stable bipedal locomotion is one of the most challenging problems in robotics. Several approaches exist:

#### Zero Moment Point (ZMP) Theory

The Zero Moment Point (ZMP) is a key concept in bipedal locomotion:

```python
#!/usr/bin/env python3

"""
Zero Moment Point (ZMP) Controller for Bipedal Locomotion
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from scipy.signal import butter, filtfilt


class ZMPController:
    def __init__(self, com_height=0.8, gravity=9.81):
        self.com_height = com_height  # Center of mass height
        self.gravity = gravity
        self.omega = np.sqrt(gravity / com_height)  # Natural frequency
        
        # Walking parameters
        self.step_length = 0.3  # meters
        self.step_width = 0.2   # meters (distance between feet)
        self.step_duration = 1.0  # seconds
        self.dsp_ratio = 0.2  # Double support phase ratio
        
        # Preview control parameters
        self.preview_horizon = 20  # Number of steps to preview
        self.dt = 0.01  # Time step for simulation
        
    def compute_zmp_trajectory(self, walk_pattern):
        """Compute ZMP trajectory for a walking pattern."""
        # walk_pattern: list of tuples (x, y, support_foot) for each step
        # support_foot: 'left' or 'right'
        
        total_time = len(walk_pattern) * self.step_duration
        time_points = np.arange(0, total_time, self.dt)
        zmp_x = np.zeros(len(time_points))
        zmp_y = np.zeros(len(time_points))
        
        step_idx = 0
        current_time = 0
        
        for i, t in enumerate(time_points):
            # Determine which step we're in
            step_idx = int(t / self.step_duration)
            if step_idx >= len(walk_pattern):
                step_idx = len(walk_pattern) - 1
            
            # Get target ZMP for this step
            target_x, target_y, support_foot = walk_pattern[step_idx]
            
            # During double support phase, interpolate between steps
            step_phase = (t % self.step_duration) / self.step_duration
            
            if step_phase < self.dsp_ratio:
                # Beginning of step - transitioning from previous to current
                if step_idx > 0:
                    prev_x, prev_y, _ = walk_pattern[step_idx - 1]
                    alpha = step_phase / self.dsp_ratio
                    zmp_x[i] = prev_x + alpha * (target_x - prev_x)
                    zmp_y[i] = prev_y + alpha * (target_y - prev_y)
                else:
                    zmp_x[i] = target_x
                    zmp_y[i] = target_y
            elif step_phase > (1 - self.dsp_ratio):
                # End of step - transitioning to next step
                if step_idx < len(walk_pattern) - 1:
                    next_x, next_y, _ = walk_pattern[step_idx + 1]
                    alpha = (step_phase - (1 - self.dsp_ratio)) / self.dsp_ratio
                    zmp_x[i] = target_x + alpha * (next_x - target_x)
                    zmp_y[i] = target_y + alpha * (next_y - target_y)
                else:
                    zmp_x[i] = target_x
                    zmp_y[i] = target_y
            else:
                # Single support phase - stay at target ZMP
                zmp_x[i] = target_x
                zmp_y[i] = target_y
        
        return time_points, zmp_x, zmp_y
    
    def compute_com_trajectory(self, zmp_x, zmp_y):
        """Compute CoM trajectory from ZMP using inverted pendulum model."""
        # Inverted pendulum model: CoM = ZMP + (CoM - ZMP) / omega^2
        # This is solved using the relationship between ZMP and CoM
        
        # For simplicity, we'll use the direct relationship
        # CoM = ZMP + (Filtered ZMP acceleration) / omega^2
        # But we'll use a simpler approach based on preview control
        
        # Create a filter to smooth the ZMP trajectory
        nyquist_freq = 0.5 / self.dt
        cutoff_freq = 2.0  # Hz
        b, a = butter(2, cutoff_freq / nyquist_freq, btype='low')
        
        # Filter ZMP trajectories
        filtered_zmp_x = filtfilt(b, a, zmp_x)
        filtered_zmp_y = filtfilt(b, a, zmp_y)
        
        # Compute CoM trajectory using the relationship
        # CoM = ZMP + (Filtered ZMP acceleration) / omega^2
        # For now, we'll use a simplified approach
        com_x = filtered_zmp_x.copy()
        com_y = filtered_zmp_y.copy()
        
        # Add a small offset to account for CoM being above ZMP
        com_z = np.full_like(com_x, self.com_height)
        
        return com_x, com_y, com_z
    
    def generate_footsteps(self, start_pos=(0, 0), num_steps=10, step_length=0.3):
        """Generate a sequence of footsteps for walking."""
        footsteps = []
        
        current_x, current_y = start_pos
        support_foot = 'left'  # Start with left foot support
        
        for i in range(num_steps):
            # Alternate support foot
            support_foot = 'right' if support_foot == 'left' else 'left'
            
            # Calculate next foot position
            next_x = current_x + step_length
            next_y = current_y + (self.step_width/2 if support_foot == 'right' else -self.step_width/2)
            
            # Add to footsteps
            footsteps.append((next_x, next_y, support_foot))
            
            # Update current position
            current_x = next_x
            current_y = next_y
        
        return footsteps
    
    def simulate_walking(self, walk_pattern):
        """Simulate the walking motion."""
        # Compute ZMP trajectory
        time_points, zmp_x, zmp_y = self.compute_zmp_trajectory(walk_pattern)
        
        # Compute CoM trajectory
        com_x, com_y, com_z = self.compute_com_trajectory(zmp_x, zmp_y)
        
        # Generate foot trajectories
        left_foot_x, left_foot_y, left_foot_z = self.generate_foot_trajectory(walk_pattern, 'left', time_points)
        right_foot_x, right_foot_y, right_foot_z = self.generate_foot_trajectory(walk_pattern, 'right', time_points)
        
        return {
            'time': time_points,
            'zmp': (zmp_x, zmp_y),
            'com': (com_x, com_y, com_z),
            'left_foot': (left_foot_x, left_foot_y, left_foot_z),
            'right_foot': (right_foot_x, right_foot_y, right_foot_z)
        }
    
    def generate_foot_trajectory(self, walk_pattern, foot_type, time_points):
        """Generate foot trajectory for a given foot."""
        x_traj = np.zeros_like(time_points)
        y_traj = np.zeros_like(time_points)
        z_traj = np.zeros_like(time_points)
        
        step_duration_samples = int(self.step_duration / self.dt)
        
        for i, t in enumerate(time_points):
            step_idx = int(t / self.step_duration)
            
            if step_idx >= len(walk_pattern):
                step_idx = len(walk_pattern) - 1
            
            # Find the target position for this foot
            target_x, target_y, support_foot = walk_pattern[step_idx]
            
            # Determine if this foot is in swing phase or stance phase
            step_phase = (t % self.step_duration) / self.step_duration
            
            if foot_type == 'left':
                target_foot_y = target_y if support_foot == 'left' else (target_y - self.step_width)
            else:  # right
                target_foot_y = target_y if support_foot == 'right' else (target_y + self.step_width)
            
            # Swing phase trajectory (simplified)
            if (foot_type == 'left' and support_foot == 'right') or \
               (foot_type == 'right' and support_foot == 'left'):
                # This foot is in swing phase
                # Use a simple parabolic trajectory for lifting the foot
                if step_phase > self.dsp_ratio and step_phase < (1 - self.dsp_ratio):
                    # Peak lift at mid-swing
                    swing_phase = (step_phase - self.dsp_ratio) / (1 - 2*self.dsp_ratio)
                    lift_height = 0.05 * np.sin(np.pi * swing_phase)  # 5cm peak lift
                    
                    # Interpolate to next position
                    next_step_idx = min(step_idx + 1, len(walk_pattern) - 1)
                    next_target_x, next_target_y, _ = walk_pattern[next_step_idx]
                    
                    if foot_type == 'left':
                        next_foot_y = next_target_y - self.step_width
                    else:
                        next_foot_y = next_target_y + self.step_width
                    
                    alpha = (swing_phase - 0.5) / 0.5  # -1 to 1
                    x_traj[i] = target_x + (next_target_x - target_x) * max(0, alpha)
                    y_traj[i] = target_foot_y + (next_foot_y - target_foot_y) * max(0, alpha)
                    z_traj[i] = lift_height
                else:
                    # In contact with ground
                    x_traj[i] = target_x
                    y_traj[i] = target_foot_y
                    z_traj[i] = 0.0
            else:
                # This foot is in stance phase
                x_traj[i] = target_x
                y_traj[i] = target_foot_y
                z_traj[i] = 0.0
        
        return x_traj, y_traj, z_traj


def main():
    # Initialize ZMP controller
    zmp_ctrl = ZMPController(com_height=0.8)
    
    # Generate walking pattern
    footsteps = zmp_ctrl.generate_footsteps(start_pos=(0, 0), num_steps=8, step_length=0.3)
    
    print(f"Generated {len(footsteps)} footsteps:")
    for i, (x, y, foot) in enumerate(footsteps):
        print(f"Step {i+1}: ({x:.2f}, {y:.2f}) - Support foot: {foot}")
    
    # Simulate walking
    simulation_data = zmp_ctrl.simulate_walking(footsteps)
    
    # Plot results
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Plot ZMP trajectory
    axes[0, 0].plot(simulation_data['time'], simulation_data['zmp'][0], label='ZMP X', linewidth=2)
    axes[0, 0].plot(simulation_data['time'], simulation_data['zmp'][1], label='ZMP Y', linewidth=2)
    axes[0, 0].set_title('ZMP Trajectory')
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Position (m)')
    axes[0, 0].legend()
    axes[0, 0].grid(True)
    
    # Plot CoM trajectory
    axes[0, 1].plot(simulation_data['time'], simulation_data['com'][0], label='CoM X', linewidth=2)
    axes[0, 1].plot(simulation_data['time'], simulation_data['com'][1], label='CoM Y', linewidth=2)
    axes[0, 1].set_title('Center of Mass Trajectory')
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Position (m)')
    axes[0, 1].legend()
    axes[0, 1].grid(True)
    
    # Plot foot trajectories
    axes[1, 0].plot(simulation_data['time'], simulation_data['left_foot'][0], label='Left Foot X', linestyle='--')
    axes[1, 0].plot(simulation_data['time'], simulation_data['right_foot'][0], label='Right Foot X', linestyle='--')
    axes[1, 0].set_title('Foot X Trajectories')
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('X Position (m)')
    axes[1, 0].legend()
    axes[1, 0].grid(True)
    
    # Plot foot Y trajectories
    axes[1, 1].plot(simulation_data['time'], simulation_data['left_foot'][1], label='Left Foot Y', linestyle='--')
    axes[1, 1].plot(simulation_data['time'], simulation_data['right_foot'][1], label='Right Foot Y', linestyle='--')
    axes[1, 1].set_title('Foot Y Trajectories')
    axes[1, 1].set_xlabel('Time (s)')
    axes[1, 1].set_ylabel('Y Position (m)')
    axes[1, 1].legend()
    axes[1, 1].grid(True)
    
    plt.tight_layout()
    plt.show()
    
    print("\nWalking simulation completed!")


if __name__ == '__main__':
    main()
```

### Balance Control

Maintaining balance is crucial for humanoid robots:

```python
#!/usr/bin/env python3

"""
Balance Control for Humanoid Robots
"""

import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Vector3, Wrench
from std_msgs.msg import Float64MultiArray
from builtin_interfaces.msg import Time


class BalanceController(Node):
    def __init__(self):
        super().__init__('balance_controller')
        
        # Subscribe to IMU data
        self.imu_sub = self.create_subscription(
            Imu,
            '/imu/data',
            self.imu_callback,
            10
        )
        
        # Subscribe to force/torque sensors (if available)
        self.wrench_sub = self.create_subscription(
            Wrench,
            '/left_foot/force_torque',
            self.left_foot_wrench_callback,
            10
        )
        
        self.wrench_sub2 = self.create_subscription(
            Wrench,
            '/right_foot/force_torque',
            self.right_foot_wrench_callback,
            10
        )
        
        # Publish joint commands for balance
        self.joint_cmd_pub = self.create_publisher(
            Float64MultiArray,
            '/joint_group_position_controller/commands',
            10
        )
        
        # Balance control parameters
        self.kp_balance = 50.0   # Proportional gain for balance
        self.kd_balance = 10.0   # Derivative gain for balance
        self.balance_threshold = 0.1  # Threshold for balance correction
        
        # Robot state
        self.roll = 0.0
        self.pitch = 0.0
        self.yaw = 0.0
        self.angular_velocity = np.array([0.0, 0.0, 0.0])
        self.linear_acceleration = np.array([0.0, 0.0, 0.0])
        
        # Force/torque data
        self.left_foot_force = np.array([0.0, 0.0, 0.0])
        self.right_foot_force = np.array([0.0, 0.0, 0.0])
        self.left_foot_torque = np.array([0.0, 0.0, 0.0])
        self.right_foot_torque = np.array([0.0, 0.0, 0.0])
        
        # Balance control timer
        self.balance_timer = self.create_timer(0.01, self.balance_control_loop)  # 100Hz
        
        self.get_logger().info('Balance Controller initialized')

    def imu_callback(self, msg):
        """Update robot state from IMU data."""
        # Extract orientation (simplified - in reality, integrate angular velocity)
        # For this example, we'll extract from quaternion
        quat = msg.orientation
        # Convert quaternion to roll, pitch, yaw
        self.roll = np.arctan2(2*(quat.w*quat.x + quat.y*quat.z), 1 - 2*(quat.x*quat.x + quat.y*quat.y))
        self.pitch = np.arcsin(2*(quat.w*quat.y - quat.z*quat.x))
        self.yaw = np.arctan2(2*(quat.w*quat.z + quat.x*quat.y), 1 - 2*(quat.y*quat.y + quat.z*quat.z))
        
        # Extract angular velocity
        self.angular_velocity = np.array([
            msg.angular_velocity.x,
            msg.angular_velocity.y,
            msg.angular_velocity.z
        ])
        
        # Extract linear acceleration
        self.linear_acceleration = np.array([
            msg.linear_acceleration.x,
            msg.linear_acceleration.y,
            msg.linear_acceleration.z
        ])

    def left_foot_wrench_callback(self, msg):
        """Update left foot wrench data."""
        self.left_foot_force = np.array([
            msg.force.x,
            msg.force.y,
            msg.force.z
        ])
        self.left_foot_torque = np.array([
            msg.torque.x,
            msg.torque.y,
            msg.torque.z
        ])

    def right_foot_wrench_callback(self, msg):
        """Update right foot wrench data."""
        self.right_foot_force = np.array([
            msg.force.x,
            msg.force.y,
            msg.force.z
        ])
        self.right_foot_torque = np.array([
            msg.torque.x,
            msg.torque.y,
            msg.torque.z
        ])

    def balance_control_loop(self):
        """Main balance control loop."""
        # Calculate balance errors
        roll_error = self.roll
        pitch_error = self.pitch
        
        # Calculate derivatives
        roll_deriv = self.angular_velocity[0]
        pitch_deriv = self.angular_velocity[1]
        
        # Calculate balance corrections
        roll_correction = -self.kp_balance * roll_error - self.kd_balance * roll_deriv
        pitch_correction = -self.kp_balance * pitch_error - self.kd_balance * pitch_deriv
        
        # Check if balance correction is needed
        if abs(roll_error) > self.balance_thresholditch_error) >itch_error) > self.balance_threshold:
            # Generate joint commands for balance
            joint_corrections = self.compute_balance_joints(roll_correction, pitch_correction)
            
            # Publish joint commands
            cmd_msg = Float64MultiArray()
            cmd_msg.data = joint_corrections
            self.joint_cmd_pub.publish(cmd_msg)
            
            self.get_logger().info(f'Balance correction applied: roll={roll_correction:.3f}, pitch={pitch_correction:.3f}')
        else:
            # Small corrections, just adjust posture slightly
            self.adjust_posture_gently()

    def compute_balance_joints(self, roll_corr, pitch_corr):
        """Compute joint commands for balance correction."""
        # This is a simplified model - in reality, this would involve
        # inverse kinematics and whole-body control
        
        # For a 6-DOF leg, we might adjust hip, knee, and ankle
        # The exact mapping depends on the robot's kinematics
        
        # Example: Adjust ankle angles to counteract tilt
        ankle_adjustment = [
            pitch_corr * 0.5,  # Ankle pitch
            roll_corr * 0.5,   # Ankle roll
        ]
        
        # Adjust hip to shift CoM
        hip_adjustment = [
            pitch_corr * 0.2,  # Hip pitch
            roll_corr * 0.2,   # Hip roll
        ]
        
        # Adjust torso to maintain upright position
        torso_adjustment = [
            -pitch_corr * 0.3,  # Torso pitch
            -roll_corr * 0.3,   # Torso roll
        ]
        
        # Combine adjustments (this is a simplified example)
        # In reality, you'd use a whole-body controller
        joint_commands = [0.0] * 12  # Assuming 12 joints for both legs
        
        # Apply to ankle joints (indices are example)
        joint_commands[4] = ankle_adjustment[0]  # Right ankle pitch
        joint_commands[5] = ankle_adjustment[1]  # Right ankle roll
        joint_commands[10] = ankle_adjustment[0]  # Left ankle pitch
        joint_commands[11] = ankle_adjustment[1]  # Left ankle roll
        
        # Apply to hip joints
        joint_commands[0] = hip_adjustment[0]  # Right hip pitch
        joint_commands[1] = hip_adjustment[1]  # Right hip roll
        joint_commands[6] = hip_adjustment[0]  # Left hip pitch
        joint_commands[7] = hip_adjustment[1]  # Left hip roll
        
        return joint_commands

    def adjust_posture_gently(self):
        """Make gentle posture adjustments when balance is mostly OK."""
        # Small adjustments to maintain optimal posture
        # This could involve returning to nominal joint positions slowly
        pass

    def is_balanced(self):
        """Check if robot is within balance limits."""
        return (abs(self.roll) < self.balance_threshold and 
                abs(self.pitch) < self.balance_threshold)


def main(args=None):
    rclpy.init(args=args)
    balance_controller = BalanceController()
    
    try:
        rclpy.spin(balance_controller)
    except KeyboardInterrupt:
        pass
    finally:
        balance_controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Walking Pattern Generation

Generating stable walking patterns is essential:

```python
#!/usr/bin/env python3

"""
Walking Pattern Generator for Humanoid Robots
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d


class WalkingPatternGenerator:
    def __init__(self):
        # Walking parameters
        self.step_length = 0.3  # meters
        self.step_width = 0.2   # meters
        self.step_height = 0.05 # meters (foot lift height)
        self.step_duration = 1.0  # seconds
        self.dsp_ratio = 0.1    # Double support phase ratio
        self.com_height = 0.8   # Center of mass height
        
        # Timing parameters
        self.dt = 0.01  # 10ms time step
        
    def generate_walk_pattern(self, num_steps, walking_direction='forward'):
        """Generate a walking pattern for a given number of steps."""
        # Define step positions based on walking direction
        footsteps = []
        
        # Initial position
        start_x, start_y = 0.0, 0.0
        support_foot = 'left'  # Start with left foot support
        
        for i in range(num_steps):
            # Alternate support foot
            support_foot = 'right' if support_foot == 'left' else 'left'
            
            # Calculate next foot position based on walking direction
            if walking_direction == 'forward':
                next_x = start_x + (i + 1) * self.step_length
                next_y = start_y + (self.step_width/2 if support_foot == 'right' else -self.step_width/2)
            elif walking_direction == 'backward':
                next_x = start_x - (i + 1) * self.step_length
                next_y = start_y + (self.step_width/2 if support_foot == 'right' else -self.step_width/2)
            elif walking_direction == 'sideways_left':
                next_x = start_x
                next_y = start_y + (i + 1) * self.step_width
            elif walking_direction == 'sideways_right':
                next_x = start_x
                next_y = start_y - (i + 1) * self.step_width
            else:  # Turning or complex gait
                # For turning, we'll implement a simple turn
                angle = i * 0.2  # 0.2 radians per step
                radius = 1.0  # Turn radius
                next_x = start_x + radius * np.sin(angle)
                next_y = start_y + radius * (1 - np.cos(angle))
                # Alternate feet for turning
                support_foot = 'left' if i % 2 == 0 else 'right'
            
            footsteps.append({
                'step_num': i + 1,
                'position': (next_x, next_y),
                'support_foot': support_foot,
                'time': (i * self.step_duration, (i + 1) * self.step_duration)
            })
        
        return footsteps
    
    def generate_foot_trajectory(self, start_pos, end_pos, lift_height, duration, dsp_ratio):
        """Generate smooth foot trajectory between two points."""
        # Calculate number of samples
        n_samples = int(duration / self.dt)
        time_vector = np.linspace(0, duration, n_samples)
        
        # Calculate trajectory
        x_traj = np.linspace(start_pos[0], end_pos[0], n_samples)
        y_traj = np.linspace(start_pos[1], end_pos[1], n_samples)
        
        # Z trajectory (includes lift)
        z_traj = np.zeros(n_samples)
        
        # Calculate DSP (double support phase) indices
        dsp_samples = int(dsp_ratio * n_samples)
        
        # Lift foot during SSP (single support phase)
        for i in range(n_samples):
            t_norm = time_vector[i] / duration
            
            if t_norm > dsp_ratio and t_norm < (1 - dsp_ratio):
                # Mid-swing - lift foot
                swing_phase = (t_norm - dsp_ratio) / (1 - 2*dsp_ratio)
                # Use parabolic lift
                z_traj[i] = lift_height * np.sin(np.pi * swing_phase)
            else:
                # During DSP - foot on ground
                z_traj[i] = 0.0
        
        return x_traj, y_traj, z_traj, time_vector
    
    def generate_com_trajectory(self, footsteps):
        """Generate CoM trajectory following the ZMP stability criterion."""
        # This is a simplified approach
        # In reality, this would involve solving the inverted pendulum equation
        
        total_duration = len(footsteps) * self.step_duration
        n_samples = int(total_duration / self.dt)
        time_vector = np.linspace(0, total_duration, n_samples)
        
        # Initialize trajectories
        com_x = np.zeros(n_samples)
        com_y = np.zeros(n_samples)
        com_z = np.full(n_samples, self.com_height)
        
        # Generate CoM trajectory that follows the general path
        # but stays within the support polygon
        for i, t in enumerate(time_vector):
            step_idx = int(t / self.step_duration)
            if step_idx >= len(footsteps):
                step_idx = len(footsteps) - 1
            
            # Get current and next foot positions
            current_foot = footsteps[step_idx]['position']
            
            # Calculate CoM position to stay within support polygon
            # This is a simplified approach
            com_x[i] = current_foot[0] - 0.05  # Keep CoM slightly behind foot
            com_y[i] = current_foot[1]  # Align with foot in y-direction
            
            # Add slight oscillation to mimic natural walking
            osc_comp = 0.01 * np.sin(2 * np.pi * t * 2)  # 2Hz oscillation
            com_x[i] += osc_comp
        
        return com_x, com_y, com_z, time_vector
    
    def generate_full_walking_trajectory(self, num_steps=4, direction='forward'):
        """Generate complete walking trajectory for both feet and CoM."""
        # Generate footsteps
        footsteps = self.generate_walk_pattern(num_steps, direction)
        
        # Generate CoM trajectory
        com_x, com_y, com_z, time_vec = self.generate_com_trajectory(footsteps)
        
        # Generate foot trajectories
        left_x, left_y, left_z = self.initialize_trajectory_arrays(time_vec)
        right_x, right_y, right_z = self.initialize_trajectory_arrays(time_vec)
        
        # Fill in foot trajectories based on footsteps
        for i, t in enumerate(time_vec):
            step_idx = int(t / self.step_duration)
            if step_idx >= len(footsteps):
                step_idx = len(footsteps) - 1
            
            # Determine which foot is in swing phase
            current_support = footsteps[step_idx]['support_foot']
            
            # Calculate phase within current step
            step_time = t - (step_idx * self.step_duration)
            phase = step_time / self.step_duration
            
            if current_support == 'right':
                # Left foot is swinging
                if step_idx < len(footsteps) - 1:
                    next_pos = footsteps[step_idx + 1]['position']
                else:
                    next_pos = footsteps[step_idx]['position']
                
                # Generate trajectory from current left foot position to next position
                start_pos = self.get_previous_foot_position(footsteps, step_idx, 'left')
                lx, ly, lz, _ = self.generate_foot_trajectory(
                    start_pos, next_pos, self.step_height, 
                    self.step_duration, self.dsp_ratio
                )
                
                # Find corresponding time in the full trajectory
                local_idx = int((phase * self.step_duration) / self.dt)
                if local_idx < len(lx):
                    left_x[i] = lx[local_idx]
                    left_y[i] = ly[local_idx]
                    left_z[i] = lz[local_idx]
                else:
                    left_x[i] = next_pos[0]
                    left_y[i] = next_pos[1]
                    left_z[i] = 0.0
            else:
                # Left foot is in stance, right foot is swinging
                if step_idx < len(footsteps) - 1:
                    next_pos = (footsteps[step_idx + 1]['position'][0], 
                               footsteps[step_idx + 1]['position'][1] - self.step_width)
                else:
                    next_pos = (footsteps[step_idx]['position'][0], 
                               footsteps[step_idx]['position'][1] - self.step_width)
                
                start_pos = self.get_previous_foot_position(footsteps, step_idx, 'right')
                rx, ry, rz, _ = self.generate_foot_trajectory(
                    start_pos, next_pos, self.step_height, 
                    self.step_duration, self.dsp_ratio
                )
                
                local_idx = int((phase * self.step_duration) / self.dt)
                if local_idx < len(rx):
                    right_x[i] = rx[local_idx]
                    right_y[i] = ry[local_idx]
                    right_z[i] = rz[local_idx]
                else:
                    right_x[i] = next_pos[0]
                    right_y[i] = next_pos[1]
                    right_z[i] = 0.0
        
        return {
            'time': time_vec,
            'com': (com_x, com_y, com_z),
            'left_foot': (left_x, left_y, left_z),
            'right_foot': (right_x, right_y, right_z),
            'footsteps': footsteps
        }
    
    def initialize_trajectory_arrays(self, time_vector):
        """Initialize trajectory arrays."""
        n_samples = len(time_vector)
        return (np.zeros(n_samples), 
                np.zeros(n_samples), 
                np.zeros(n_samples))
    
    def get_previous_foot_position(self, footsteps, step_idx, foot_type):
        """Get the previous position of a foot."""
        if step_idx == 0:
            # For first step, use initial position
            if foot_type == 'left':
                return (0, -self.step_width/2)
            else:
                return (0, self.step_width/2)
        else:
            # Get the position when this foot was last in stance
            prev_step = footsteps[step_idx - 1]
            if (foot_type == 'left' and prev_step['support_foot'] == 'right') or \
               (foot_type == 'right' and prev_step['support_foot'] == 'left'):
                # This foot was in stance in previous step
                return prev_step['position']
            else:
                # This foot was swinging, so use the position from two steps ago
                if step_idx >= 2:
                    return footsteps[step_idx - 2]['position']
                else:
                    return (0, 0)


def main():
    # Initialize walking pattern generator
    walker = WalkingPatternGenerator()
    
    # Generate walking trajectories
    print("Generating forward walking trajectory...")
    forward_traj = walker.generate_full_walking_trajectory(num_steps=6, direction='forward')
    
    print("Generating sideways walking trajectory...")
    side_traj = walker.generate_full_walking_trajectory(num_steps=4, direction='sideways_left')
    
    # Plot results
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # Forward walking plots
    axes[0, 0].plot(forward_traj['time'], forward_traj['com'][0], label='CoM X', linewidth=2)
    axes[0, 0].plot(forward_traj['time'], forward_traj['left_foot'][0], label='Left Foot X', linestyle='--')
    axes[0, 0].plot(forward_traj['time'], forward_traj['right_foot'][0], label='Right Foot X', linestyle='--')
    axes[0, 0].set_title('Forward Walking - X Trajectories')
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Position (m)')
    axes[0, 0].legend()
    axes[0, 0].grid(True)
    
    axes[0, 1].plot(forward_traj['time'], forward_traj['com'][1], label='CoM Y', linewidth=2)
    axes[0, 1].plot(forward_traj['time'], forward_traj['left_foot'][1], label='Left Foot Y', linestyle='--')
    axes[0, 1].plot(forward_traj['time'], forward_traj['right_foot'][1], label='Right Foot Y', linestyle='--')
    axes[0, 1].set_title('Forward Walking - Y Trajectories')
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Position (m)')
    axes[0, 1].legend()
    axes[0, 1].grid(True)
    
    axes[0, 2].plot(forward_traj['left_foot'][0], forward_traj['left_foot'][1], label='Left Foot Path', linewidth=2)
    axes[0, 2].plot(forward_traj['right_foot'][0], forward_traj['right_foot'][1], label='Right Foot Path', linewidth=2)
    axes[0, 2].set_title('Forward Walking - Foot Paths')
    axes[0, 2].set_xlabel('X Position (m)')
    axes[0, 2].set_ylabel('Y Position (m)')
    axes[0, 2].legend()
    axes[0, 2].grid(True)
    axes[0, 2].axis('equal')
    
    # Sideways walking plots
    axes[1, 0].plot(side_traj['time'], side_traj['com'][0], label='CoM X', linewidth=2)
    axes[1, 0].plot(side_traj['time'], side_traj['left_foot'][0], label='Left Foot X', linestyle='--')
    axes[1, 0].plot(side_traj['time'], side_traj['right_foot'][0], label='Right Foot X', linestyle='--')
    axes[1, 0].set_title('Sideways Walking - X Trajectories')
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('Position (m)')
    axes[1, 0].legend()
    axes[1, 0].grid(True)
    
    axes[1, 1].plot(side_traj['time'], side_traj['com'][1], label='CoM Y', linewidth=2)
    axes[1, 1].plot(side_traj['time'], side_traj['left_foot'][1], label='Left Foot Y', linestyle='--')
    axes[1, 1].plot(side_traj['time'], side_traj['right_foot'][1], label='Right Foot Y', linestyle='--')
    axes[1, 1].set_title('Sideways Walking - Y Trajectories')
    axes[1, 1].set_xlabel('Time (s)')
    axes[1, 1].set_ylabel('Position (m)')
    axes[1, 1].legend()
    axes[1, 1].grid(True)
    
    axes[1, 2].plot(side_traj['left_foot'][0], side_traj['left_foot'][1], label='Left Foot Path', linewidth=2)
    axes[1, 2].plot(side_traj['right_foot'][0], side_traj['right_foot'][1], label='Right Foot Path', linewidth=2)
    axes[1, 2].set_title('Sideways Walking - Foot Paths')
    axes[1, 2].set_xlabel('X Position (m)')
    axes[1, 2].set_ylabel('Y Position (m)')
    axes[1, 2].legend()
    axes[1, 2].grid(True)
    axes[1, 2].axis('equal')
    
    plt.tight_layout()
    plt.show()
    
    print("\nWalking pattern generation completed!")


if __name__ == '__main__':
    main()
```

### Best Practices for Humanoid Locomotion

1. **Stability First**: Always prioritize stability over speed or agility
2. **Gradual Transitions**: Smooth transitions between steps prevent instability
3. **Sensor Fusion**: Combine multiple sensors for accurate state estimation
4. **Adaptive Control**: Adjust parameters based on terrain and conditions
5. **Safety Margins**: Maintain safety margins in all calculations
6. **Recovery Strategies**: Implement fall prevention and recovery behaviors

### Summary

Humanoid robotics presents unique challenges in kinematics and locomotion. Achieving stable bipedal walking requires understanding of center of mass dynamics, zero moment point theory, and balance control. The combination of precise kinematic control and dynamic balance strategies enables humanoid robots to navigate complex environments.

In the next chapter, we'll explore manipulation and natural interaction techniques for humanoid robots.