---
sidebar_label: 'Chapter 1: Environment Setup'
title: 'Chapter 1: Environment Setup for Physical AI Development'
---

# Chapter 1: Environment Setup for Physical AI Development

## Setting Up Your Development Environment

This chapter guides you through setting up a complete development environment for Physical AI and humanoid robotics projects. We'll cover all necessary tools, frameworks, and configurations.

### System Requirements

Before starting, ensure your system meets the following requirements:

#### Minimum Requirements
- **Operating System**: Ubuntu 22.04 LTS or Windows 10/11 with WSL2
- **Processor**: Intel i5 or AMD Ryzen 5 (4 cores, 8 threads)
- **Memory**: 16GB RAM
- **Storage**: 500GB free space
- **Graphics**: NVIDIA GPU with CUDA support (for Isaac Sim)

#### Recommended Requirements
- **Operating System**: Ubuntu 22.04 LTS
- **Processor**: Intel i7/i9 or AMD Ryzen 7/9 (8+ cores, 16+ threads)
- **Memory**: 32GB RAM
- **Storage**: 1TB NVMe SSD
- **Graphics**: NVIDIA RTX 3080/4080 or equivalent (10GB+ VRAM)

### Installing ROS 2 Humble Hawksbill

ROS 2 (Robot Operating System 2) is the middleware framework for our robotics applications.

#### On Ubuntu

```bash
# Set locale
locale  # check for UTF-8
sudo locale-gen en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# Add ROS 2 apt repository
sudo apt update && sudo apt install -y curl gnupg lsb-release
curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros-keyring.gpg | sudo gpg --dearmor -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

sudo apt update
sudo apt upgrade

# Install ROS 2 development tools
sudo apt install ros-humble-desktop
sudo apt install python3-colcon-common-extensions
sudo apt install python3-rosdep python3-vcstool
sudo rosdep init
rosdep update

# Source ROS 2 environment
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

#### On Windows with WSL2

1. Install WSL2 with Ubuntu 22.04
2. Follow the Ubuntu installation steps above
3. Install VcXsrv or Xming for GUI applications

### Setting Up Development Workspace

Create a workspace for your robotics projects:

```bash
# Create workspace directory
mkdir -p ~/physical_ai_ws/src
cd ~/physical_ai_ws

# Build the workspace
colcon build --symlink-install
```

Source the workspace in your bash profile:

```bash
echo "source ~/physical_ai_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### Installing Simulation Environments

#### Gazebo Garden

Gazebo is a physics-based simulation environment:

```bash
sudo apt install ignition-garden
```

Or install the ROS 2 Gazebo packages:

```bash
sudo apt install ros-humble-gazebo-*
```

#### NVIDIA Isaac Sim (Optional but Recommended)

For advanced simulation with photorealistic rendering:

1. Download Isaac Sim from NVIDIA Developer website
2. Follow installation instructions for your platform
3. Install Isaac ROS bridge packages:

```bash
sudo apt install ros-humble-isaac-ros-*
```

### Python Environment Setup

Create a virtual environment for Python development:

```bash
# Install Python tools
sudo apt install python3-pip python3-venv

# Create virtual environment
python3 -m venv ~/physical_ai_env
source ~/physical_ai_env/bin/activate

# Install essential packages
pip install numpy scipy matplotlib pandas jupyterlab
pip install opencv-python open3d
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Development Tools

Install essential development tools:

```bash
# Code editor (VS Code with ROS extensions)
sudo snap install code --classic

# Install ROS extensions in VS Code:
# - ROS
# - C/C++
# - Python
# - Jupyter

# Git for version control
sudo apt install git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Testing Your Setup

Create a simple test to verify your installation:

```bash
# Create a test package
cd ~/physical_ai_ws/src
ros2 pkg create --build-type ament_python test_setup_pkg
cd ~/physical_ai_ws
colcon build --packages-select test_setup_pkg
source install/setup.bash

# Test ROS 2
ros2 topic list
```

### Troubleshooting Common Issues

#### Permission Issues
```bash
# Fix ROS 2 permission issues
sudo apt autoremove
sudo apt update
```

#### Network Configuration
```bash
# For multi-machine ROS 2 communication
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
```

### Next Steps

With your environment set up, you're ready to dive into the core concepts of Physical AI. The next chapters will introduce you to ROS 2 programming, robot modeling, and simulation techniques.

Remember to keep your environment updated:
```bash
sudo apt update && sudo apt upgrade
source /opt/ros/humble/setup.bash
cd ~/physical_ai_ws && colcon build
```

Your development environment is now ready for the exciting journey ahead in Physical AI and Humanoid Robotics!