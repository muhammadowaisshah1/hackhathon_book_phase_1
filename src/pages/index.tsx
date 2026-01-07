import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';

import HomepageFeatures from '@site/src/components/HomepageFeatures';

// ✅ SVG as React Component
import RobotImage from '@site/static/img/Good Disruption Episode 22 - Humanoid Robots (1).svg';

import styles from './index.module.css';
import { JSX } from 'react';

function HomepageHeader() {
  const { siteConfig } = useDocusaurusContext();

  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <div className={styles.heroContent}>

          <div className={styles.textContainer}>
            <Heading as="h1" className="hero__title">
              {siteConfig.title}
            </Heading>

            <p className="hero__subtitle">{siteConfig.tagline}</p>

            <p className={styles.description}>
              Master the cutting-edge field of Physical AI and develop autonomous humanoid robots with this comprehensive textbook.
            </p>

            <div className={styles.buttons}>
              <Link className="button button--secondary button--lg" to="/docs/part-0-foundations/chapter-0-introduction">
                Start Learning
              </Link>
              <Link className="button button--outline button--lg" to="/docs/part-0-foundations/chapter-0-introduction">
                Explore Curriculum
              </Link>
            </div>
          </div>

          {/* ✅ SVG Component */}
          <div className={styles.imageContainer}>
            <RobotImage className={styles.robotImage} role="img" aria-label="Humanoid Robot" />
          </div>

        </div>
      </div>
    </header>
  );
}

export default function Home(): JSX.Element {
  const { siteConfig } = useDocusaurusContext();

  return (
    <Layout
      title={`Welcome to ${siteConfig.title}`}
      description="Comprehensive textbook on Physical AI and Humanoid Robotics"
    >
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
