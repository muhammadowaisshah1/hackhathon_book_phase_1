# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Getting Started

This guide will help you set up your development environment to work with the Physical AI & Humanoid Robotics textbook content and examples.

## Prerequisites

- Ubuntu 22.04 LTS (or similar Linux distribution)
- Python 3.10 or higher
- ROS 2 Humble Hawksbill
- Git
- Node.js 18+ and npm/yarn
- NVIDIA GPU with CUDA support (for Isaac Sim - optional for basic examples)

## Environment Setup

### 1. Install ROS 2 Humble

```bash
# Set locale
locale  # check for UTF-8

# If locales are not set, install them:
sudo apt update && sudo apt install locales
sudo locale-gen en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# Add ROS 2 apt repository
sudo apt update && sudo apt install curl gnupg lsb-release
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Install ROS 2 packages
sudo apt update
sudo apt install ros-humble-desktop
sudo apt install python3-rosdep2
sudo apt install python3-colcon-common-extensions

# Initialize rosdep
sudo rosdep init
rosdep update

# Source ROS 2 environment
source /opt/ros/humble/setup.bash
```

### 2. Create a ROS 2 Workspace

```bash
# Create workspace directory
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws

# Source ROS 2 environment
source /opt/ros/humble/setup.bash

# Build the workspace
colcon build --symlink-install
```

### 3. Install Gazebo

```bash
# Install Gazebo Fortress
sudo apt install ros-humble-gazebo-*
sudo apt install gazebo

# Test Gazebo
gazebo --version
```

### 4. Set up Python Environment

```bash
# Create virtual environment
python3 -m venv ~/physical_ai_env
source ~/physical_ai_env/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install required packages
pip install numpy matplotlib pyyaml opencv-python transforms3d
```

### 5. Clone and Set up the Textbook Repository

```bash
# Navigate to your development directory
cd ~/dev  # or wherever you keep your projects

# Clone the textbook repository
git clone https://github.com/your-username/physical-ai-textbook.git
cd physical-ai-textbook

# Install frontend dependencies
cd docs
npm install

# Build the documentation site
npm run build
```

### 6. Running the Documentation Site Locally

```bash
# From the docs directory
cd ~/dev/physical-ai-textbook/docs

# Start the development server
npm start
```

The site will be available at http://localhost:3000

### 7. Running Code Examples

Each chapter has its own directory with code examples. To run a specific example:

```bash
# Source ROS 2 environment
source /opt/ros/humble/setup.bash

# Navigate to the example directory
cd ~/ros2_ws/src/physical-ai-textbook/chapter_examples/chapter_2

# Build the workspace
cd ~/ros2_ws
colcon build --packages-select chapter_2_examples

# Source the workspace
source install/setup.bash

# Run the example
ros2 run chapter_2_examples example_node
```

### 8. Setting up the RAG Chatbot Backend (Optional)

```bash
# Navigate to the backend directory
cd ~/dev/physical-ai-textbook/backend

# Activate Python environment
source ~/physical_ai_env/bin/activate

# Install backend dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys and configuration

# Run the backend server
uvicorn src.main:app --reload --port 8000
```

## Hardware Setup Guide

### Budget Kit ($700)

- Single Board Computer: NVIDIA Jetson Orin Nano Developer Kit (~$100)
- Camera: Intel RealSense D435i (~$179)
- Robot Platform: TurtleBot 3 Waffle Pi (~$450)
- Additional: USB-C cables, power banks, etc.

### Premium Kit ($3000+)

- Workstation: RTX 4070 Ti (or higher) with 32GB+ RAM
- Robot: Unitree Go1 or similar advanced quadruped
- Additional sensors and accessories

## Troubleshooting

### Common Issues

1. **ROS 2 not found**: Make sure to source the ROS 2 environment in each new terminal:
   ```bash
   source /opt/ros/humble/setup.bash
   ```

2. **Python packages not found**: Activate your virtual environment:
   ```bash
   source ~/physical_ai_env/bin/activate
   ```

3. **Gazebo crashes**: Ensure you have proper graphics drivers installed for your GPU.

4. **Docusaurus build fails**: Clear the cache and reinstall:
   ```bash
   cd docs
   rm -rf node_modules package-lock.json
   npm install
   npm run build
   ```

## Next Steps

1. Start with Chapter 0: Introduction to Physical AI & Course Overview
2. Proceed through the chapters sequentially to build your knowledge
3. Run the code examples as you progress
4. Use the RAG chatbot to ask questions about the content
5. Complete the capstone project in Chapter 13