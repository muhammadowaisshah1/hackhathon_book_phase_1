---
sidebar_label: 'Appendix A: Hardware Requirements'
title: 'Appendix A: Hardware Requirements Guide'
---

# Appendix A: Hardware Requirements Guide

## Recommended Hardware for Physical AI Projects

This appendix provides detailed hardware recommendations for implementing the projects in this textbook.

### Minimum System Requirements

For simulation and development:
- **CPU**: Intel i5 or AMD Ryzen 5 (4 cores, 8 threads)
- **RAM**: 16 GB DDR4
- **GPU**: NVIDIA GTX 1060 or equivalent (6GB VRAM)
- **Storage**: 500GB SSD
- **OS**: Ubuntu 22.04 LTS or Windows 10/11 with WSL2

### Recommended System Specifications

For optimal performance with Isaac Sim and real robot deployment:
- **CPU**: Intel i7/i9 or AMD Ryzen 7/9 (8+ cores, 16+ threads)
- **RAM**: 32 GB DDR4 or higher
- **GPU**: NVIDIA RTX 3080/4080 or equivalent (10GB+ VRAM)
- **Storage**: 1TB NVMe SSD
- **Network**: Gigabit Ethernet, WiFi 6

### Robot Platforms

#### Simulation-Only Development
- Any system meeting minimum requirements
- Focus on software development and algorithm testing

#### Physical Robot Development
- **NVIDIA Jetson Orin AGX**: For edge AI applications
- **Intel NUC**: For desktop robot platforms
- **Raspberry Pi 4**: For lightweight applications
- **Robot Operating System (ROS) compatible controllers**

### Sensor Requirements

#### Basic Sensors
- RGB-D Camera (Intel RealSense D435/D455)
- IMU (Inertial Measurement Unit)
- LiDAR (2D: RPLIDAR A1/A2, 3D: Ouster OS1)
- Encoders for joint position feedback

#### Advanced Sensors
- Thermal cameras for environmental awareness
- Force/torque sensors for manipulation
- GPS modules for outdoor navigation
- Multiple camera arrays for 360° vision

### Actuator Specifications

#### Servo Motors
- **Torque**: Minimum 10 kg-cm for humanoid joints
- **Resolution**: 0.1° or better
- **Communication**: CAN bus or serial interface

#### Motor Controllers
- Support for position, velocity, and torque control
- Real-time communication protocols (CAN, EtherCAT)
- Overload protection and diagnostics

### Network Infrastructure

For multi-robot systems and remote operations:
- Low-latency wireless connection (WiFi 6)
- Real-time communication protocols
- Redundant connectivity options
- Secure communication channels

### Safety Equipment

Always have safety equipment when working with physical robots:
- Emergency stop buttons
- Safety barriers
- Protective eyewear
- Fire extinguisher rated for electrical fires