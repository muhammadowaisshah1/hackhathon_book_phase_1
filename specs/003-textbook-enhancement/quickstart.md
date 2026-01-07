# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Getting Started

This guide will help you get started with the Physical AI & Humanoid Robotics Textbook, including how to navigate the content, run code examples, and make the most of the interactive features.

## Navigation

1. **Homepage**: Start at the main page to get an overview of the textbook structure
2. **Table of Contents**: Use the sidebar to navigate between chapters
3. **Progress Tracking**: Check your completion status in the progress tracker
4. **Search**: Use the search bar to find specific topics, concepts, or code examples

## Code Examples

The textbook includes over 50 code examples that demonstrate key concepts. Each code example includes:

- Clear explanations of what the code does
- Step-by-step breakdowns of complex implementations
- Links to relevant ROS 2, Gazebo, or Isaac documentation

### Running Code Examples

Most code examples can be run in your local ROS 2 Humble environment:

1. Set up your ROS 2 development environment following Chapter 1
2. Create a new workspace: `mkdir -p ~/textbook_ws/src && cd ~/textbook_ws`
3. Copy the example code to a new package in the `src` directory
4. Build with: `cd ~/textbook_ws && colcon build`
5. Source the workspace: `source install/setup.bash`
6. Run the example as described in the chapter

### Interactive Code Playground

Some complex examples include an interactive playground where you can:

- Modify the code directly in the browser
- Run the code to see immediate results
- Experiment with different parameters
- Save your modifications for later reference

## Interactive Features

### 3D Robot Visualizations

Chapters with kinematics or robot-specific content include interactive 3D models:

- Rotate, zoom, and pan to examine robot designs
- Highlight specific joints or components
- Visualize kinematic chains and movement patterns

### Progress Tracking

Track your learning progress through:

- Chapter completion indicators
- Overall course progress percentage
- Bookmark important sections for later review
- Add personal notes to specific sections

## Content Structure

The textbook is organized into 6 progressive modules:

1. **Foundations** (Chapters 1-1): Setup and basic concepts
2. **ROS 2** (Chapters 2-4): Core ROS 2 architecture and development
3. **Simulation** (Chapters 5-6): Gazebo simulation and URDF modeling
4. **Isaac** (Chapters 7-9): NVIDIA Isaac platform and navigation
5. **Humanoid** (Chapters 10-11): Kinematics and manipulation
6. **VLA** (Chapters 12-13): Vision-Language-Action systems and capstone

## Appendices

- **Appendix A**: Hardware requirements and setup guide
- **Appendix B**: Additional resources and references

## Getting Help

- Use the search function to find related concepts
- Check the "Further Reading" sections at the end of each chapter
- Refer to the official ROS 2, Gazebo, and Isaac documentation
- Join the community forum (link in Appendix B) for discussions