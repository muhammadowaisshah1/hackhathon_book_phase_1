import clsx from 'clsx';
import Heading from '@theme/Heading';
import styles from './HomepageFeatures.module.css';

type FeatureItem = {
  title: string;
  description: JSX.Element;
};

const FeatureList: FeatureItem[] = [
  {
    title: 'Physical AI Fundamentals',
    description: (
      <>
        Learn the core concepts of Physical AI, where artificial intelligence meets the physical world.
        Understand how robots perceive, reason, and act in real environments.
      </>
    ),
  },
  {
    title: 'ROS 2 & Robotics',
    description: (
      <>
        Master Robot Operating System 2 (ROS 2) for building sophisticated robotic applications.
        Learn about nodes, topics, services, and advanced robotics frameworks.
      </>
    ),
  },
  {
    title: 'Humanoid Robotics',
    description: (
      <>
        Explore the cutting-edge field of humanoid robotics, including kinematics,
        locomotion, manipulation, and human-robot interaction.
      </>
    ),
  },
  {
    title: 'AI Integration',
    description: (
      <>
        Integrate large language models, computer vision, and machine learning
        with robotic systems for intelligent behavior and decision making.
      </>
    ),
  },
  {
    title: 'Simulation & Control',
    description: (
      <>
        Learn to simulate robots using Gazebo and NVIDIA Isaac Sim, and control
        them using advanced control algorithms and perception systems.
      </>
    ),
  },
  {
    title: 'Capstone Project',
    description: (
      <>
        Build a complete autonomous humanoid robot system that integrates all
        concepts learned throughout the textbook in a comprehensive capstone project.
      </>
    ),
  },
];

function Feature({title, description}: FeatureItem) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center padding-horiz--md">
        <Heading as="h3">{title}</Heading>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures(): JSX.Element {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}