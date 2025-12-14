import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import { motion } from 'framer-motion';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text--center"
        >
          <Heading as="h1" className="hero__title">
            {siteConfig.title}
          </Heading>
          <p className="hero__subtitle">
            {siteConfig.tagline}
          </p>
          <div className={styles.buttons}>
            <Link
              className="button button--secondary button--lg"
              to="/docs/intro">
              Start Learning - 12 Weeks to Mastery ⏱️
            </Link>
          </div>
        </motion.div>
      </div>
    </header>
  );
}

function CourseOverview() {
  return (
    <section className={styles.features}>
      <div className="container padding-vert--lg">
        <div className="row">
          <motion.div
            className="col col--4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
          >
            <div className="text--center padding-horiz--md">
              <Heading as="h3">6 Comprehensive Modules</Heading>
              <p>Each module contains 6 detailed chapters covering essential topics in Physical AI and Humanoid Robotics.</p>
            </div>
          </motion.div>
          <motion.div
            className="col col--4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.4 }}
          >
            <div className="text--center padding-horiz--md">
              <Heading as="h3">12-Week Program</Heading>
              <p>Structured curriculum designed to take you from fundamentals to advanced applications.</p>
            </div>
          </motion.div>
          <motion.div
            className="col col--4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.6 }}
          >
            <div className="text--center padding-horiz--md">
              <Heading as="h3">Expert-Led Content</Heading>
              <p>Learn from industry experts with real-world experience in humanoid robotics.</p>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}

function AnimatedCourseStructure() {
  const modules = [
    { title: "Module 1", subtitle: "Fundamentals of Physical AI" },
    { title: "Module 2", subtitle: "Robotics Foundations" },
    { title: "Module 3", subtitle: "Humanoid Design Principles" },
    { title: "Module 4", subtitle: "Control Systems" },
    { title: "Module 5", subtitle: "AI Integration" },
    { title: "Module 6", subtitle: "Advanced Applications" }
  ];

  return (
    <section className={styles.courseStructure}>
      <div className="container padding-vert--lg">
        <div className="text--center padding-bottom--lg">
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8 }}
          >
            <Heading as="h2">Course Structure</Heading>
            <p className="padding-horiz--md">6 Modules × 6 Chapters = Comprehensive Learning Path</p>
          </motion.div>
        </div>
        <div className="row">
          {modules.map((module, index) => (
            <motion.div
              key={index}
              className="col col--2"
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.1 * index }}
              whileHover={{ scale: 1.05 }}
            >
              <div className={clsx(styles.moduleCard, 'padding--md', 'margin--sm')}>
                <div className={styles.moduleNumber}>{module.title}</div>
                <div className={styles.moduleSubtitle}>{module.subtitle}</div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

function CallToAction() {
  return (
    <section className={styles.cta}>
      <div className="container text--center padding-vert--xl">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.8 }}
        >
          <Heading as="h2">Ready to Begin Your Journey?</Heading>
          <p className="padding-horiz--lg">
            Start exploring the fascinating world of Physical AI and Humanoid Robotics today.
          </p>
          <Link
            className="button button--primary button--lg margin-top--md"
            to="/docs/intro">
            Get Started Now
          </Link>
        </motion.div>
      </div>
    </section>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Physical AI & Humanoid Robotics Course`}
      description="Comprehensive 12-week program covering Physical AI and Humanoid Robotics fundamentals to advanced applications">
      <HomepageHeader />
      <main>
        <CourseOverview />
        <AnimatedCourseStructure />
        <CallToAction />
      </main>
    </Layout>
  );
}
