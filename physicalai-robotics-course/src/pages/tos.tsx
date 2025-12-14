import React from 'react';
import Layout from '@theme/Layout';
import clsx from 'clsx';

function TermsOfService() {
  return (
    <Layout title="Terms of Service" description="Terms of Service for Physical AI & Humanoid Robotics Course">
      <div className={clsx('hero hero--primary', 'text--center')}>
        <div className="container">
          <h1 className="hero__title">Terms of Service</h1>
          <p className="hero__subtitle">Last updated: December 14, 2025</p>
        </div>
      </div>
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h2>Acceptance of Terms</h2>
            <p>
              By accessing and using the Physical AI & Humanoid Robotics course materials,
              you accept and agree to be bound by the terms and provision of this agreement.
            </p>

            <h2>Course Materials</h2>
            <p>
              The course materials provided are for educational purposes only. You agree
              to use these materials responsibly and in accordance with all applicable laws.
            </p>

            <h2>Intellectual Property</h2>
            <p>
              All course content, including text, graphics, logos, and images, are the
              property of the course creators and are protected by intellectual property laws.
            </p>

            <h2>Limitation of Liability</h2>
            <p>
              The course creators shall not be liable for any indirect, incidental, special,
              consequential, or punitive damages resulting from your use of these materials.
            </p>

            <h2>Changes to Terms</h2>
            <p>
              We reserve the right to modify these terms at any time. Continued use of the
              course after any changes constitutes acceptance of the new terms.
            </p>

            <h2>Contact Information</h2>
            <p>
              If you have questions about these terms, please contact us through the
              GitHub repository for this course.
            </p>
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default TermsOfService;