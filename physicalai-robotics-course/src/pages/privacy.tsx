import React from 'react';
import Layout from '@theme/Layout';
import clsx from 'clsx';

function PrivacyPolicy() {
  return (
    <Layout title="Privacy Policy" description="Privacy Policy for Physical AI & Humanoid Robotics Course">
      <div className={clsx('hero hero--primary', 'text--center')}>
        <div className="container">
          <h1 className="hero__title">Privacy Policy</h1>
          <p className="hero__subtitle">Last updated: December 14, 2025</p>
        </div>
      </div>
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h2>Information We Collect</h2>
            <p>
              We collect information you provide directly to us, such as when you register for
              the Physical AI & Humanoid Robotics course, contact us for support, or otherwise
              communicate with us.
            </p>

            <h2>How We Use Information</h2>
            <p>
              We use information about you to provide and improve the Physical AI & Humanoid
              Robotics course experience, to communicate with you, and to ensure the security
              of our platform.
            </p>

            <h2>Data Security</h2>
            <p>
              We implement appropriate security measures to protect against unauthorized
              access, alteration, disclosure, or destruction of your personal information.
            </p>

            <h2>Changes to This Policy</h2>
            <p>
              We may update this privacy policy from time to time. We will notify you of any
              changes by posting the new privacy policy on this page.
            </p>

            <h2>Contact Us</h2>
            <p>
              If you have questions about this privacy policy, please contact us through
              the GitHub repository for this course.
            </p>
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default PrivacyPolicy;