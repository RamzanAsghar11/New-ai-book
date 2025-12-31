import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import { motion } from 'framer-motion';

import styles from '../../../../src/pages/index.module.css';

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
              سیکھنا شروع کریں - 12 ہفتوں میں مہارت ⏱️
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
              <Heading as="h3">6 جامع ماڈیولز</Heading>
              <p>ہر ماڈیول میں 6 تفصیلی ابواب ہیں جو فزیکل ای آئی اور ہیومنوائڈ روبوٹکس کے اہم موضوعات کو احاطہ کرتے ہیں۔</p>
            </div>
          </motion.div>
          <motion.div
            className="col col--4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.4 }}
          >
            <div className="text--center padding-horiz--md">
              <Heading as="h3">12 ہفتے کا پروگرام</Heading>
              <p>مقررہ منصوبہ جو آپ کو بنیادیات سے جدید ایپلی کیشنز تک لے جانے کے لیے ڈیزائن کیا گیا ہے۔</p>
            </div>
          </motion.div>
          <motion.div
            className="col col--4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.6 }}
          >
            <div className="text--center padding-horiz--md">
              <Heading as="h3">ماہرین کی قیادت میں مواد</Heading>
              <p>ہیومنوائڈ روبوٹکس میں حقیقی دنیا کے تجربے کے ساتھ صنعت کے ماہرین سے سیکھیں۔</p>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}

function AnimatedCourseStructure() {
  const modules = [
    { title: "ماڈیول 1", subtitle: "فزیکل ای آئی کی بنیادیں" },
    { title: "ماڈیول 2", subtitle: "روبوٹکس کی بنیادیں" },
    { title: "ماڈیول 3", subtitle: "ہیومنوائڈ ڈیزائن کے اصول" },
    { title: "ماڈیول 4", subtitle: "کنٹرول سسٹم" },
    { title: "ماڈیول 5", subtitle: "ای آئی انضمام" },
    { title: "ماڈیول 6", subtitle: "جدید ایپلی کیشنز" }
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
            <Heading as="h2">کورس کی ساخت</Heading>
            <p className="padding-horiz--md">6 ماڈیولز × 6 ابواب = جامع سیکھنے کا راستہ</p>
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
          <Heading as="h2">اپنی سفر شروع کرنے کے لیے تیار ہیں؟</Heading>
          <p className="padding-horiz--lg">
            آج ہی فزیکل ای آئی اور ہیومنوائڈ روبوٹکس کی دلچسپ دنیا کا جائزہ لیں۔
          </p>
          <Link
            className="button button--primary button--lg margin-top--md"
            to="/docs/intro">
            ابھی شروع کریں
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
      title={`فزیکل ای آئی اور ہیومنوائڈ روبوٹکس کورس`}
      description="فزیکل ای آئی اور ہیومنوائڈ روبوٹکس کے فنڈامینٹلز سے جدید ایپلی کیشنز تک کورس">
      <HomepageHeader />
      <main>
        <CourseOverview />
        <AnimatedCourseStructure />
        <CallToAction />
      </main>
    </Layout>
  );
}