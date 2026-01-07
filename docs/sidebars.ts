// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  textbookSidebar: [
    {
      type: 'category',
      label: 'Part 0: Foundations',
      items: [
        'part-0-foundations/chapter-0-introduction',
        'part-0-foundations/chapter-1-physical-ai-concepts',
      ],
    },
    {
      type: 'category',
      label: 'Part 1: ROS 2 Fundamentals',
      items: [
        'part-1-ros2/chapter-2-ros2-architecture',
        'part-1-ros2/chapter-3-ros2-packages',
        'part-1-ros2/chapter-4-ros2-communication',
      ],
    },
    {
      type: 'category',
      label: 'Part 2: Robot Simulation',
      items: [
        'part-2-simulation/chapter-5-gazebo',
        'part-2-simulation/chapter-6-urdf-sdf',
        'part-2-simulation/chapter-7-isaac-sim',
      ],
    },
    {
      type: 'category',
      label: 'Part 3: NVIDIA Isaac Platform',
      items: [
        'part-3-isaac/chapter-8-isaac-fundamentals',
        'part-3-isaac/chapter-9-isaac-perception',
        'part-3-isaac/chapter-10-isaac-navigation',
      ],
    },
    {
      type: 'category',
      label: 'Part 4: Humanoid Robotics',
      items: [
        'part-4-humanoid/chapter-11-kinematics',
        'part-4-humanoid/chapter-12-locomotion',
        'part-4-humanoid/chapter-13-manipulation',
      ],
    },
    {
      type: 'category',
      label: 'Part 5: Vision-Language-Action',
      items: [
        'part-5-vla/chapter-14-vla-systems',
        'part-5-vla/chapter-15-conversational-robots',
        'part-5-vla/chapter-16-capstone-project',
      ],
    },
    {
      type: 'category',
      label: 'Appendices',
      items: [
        'appendices/appendix-a-hardware',
        'appendices/appendix-b-resources',
      ],
    },
  ],
};

export default sidebars;