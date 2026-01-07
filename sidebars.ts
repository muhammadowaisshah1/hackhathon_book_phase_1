import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // Sidebar for the Physical AI & Humanoid Robotics textbook
  textbookSidebar: [
    {
      type: 'category',
      label: 'Part 0: Foundations',
      items: [
        'part-0-foundations/chapter-0-introduction',
        'part-0-foundations/chapter-1-setup',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Part 1: ROS 2 Fundamentals',
      items: [
        'part-1-ros2/chapter-2-ros2-architecture',
        'part-1-ros2/chapter-3-building-packages',
        'part-1-ros2/chapter-4-advanced-ros2',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Part 2: Robot Simulation',
      items: [
        'part-2-simulation/chapter-5-gazebo',
        'part-2-simulation/chapter-6-urdf-unity',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Part 3: NVIDIA Isaac Platform',
      items: [
        'part-3-isaac/chapter-7-isaac-sim',
        'part-3-isaac/chapter-8-isaac-ros',
        'part-3-isaac/chapter-9-nav2',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Part 4: Humanoid Robotics',
      items: [
        'part-4-humanoid/chapter-10-kinematics',
        'part-4-humanoid/chapter-11-manipulation',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Part 5: Vision-Language-Action',
      items: [
        'part-5-vla/chapter-12-conversational',
        'part-5-vla/chapter-13-capstone',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Appendices',
      items: [
        'appendices/appendix-a-hardware',
        'appendices/appendix-b-resources',
      ],
      collapsed: true,
    },
  ],
};

export default sidebars;