import React from 'react';
import clsx from 'clsx';
import { useThemeConfig } from '@docusaurus/theme-common';
import FooterLinkItem from '@theme/Footer/LinkItem';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './Footer.module.css';

function Footer() {
  const { footer } = useThemeConfig();

  if (!footer) {
    return null;
  }

  const { links = [], copyright, style } = footer;

  return (
    <footer
      className={clsx(
        'footer',
        style === 'dark' && 'footer--dark',
        styles.footer
      )}
    >
      <div className="container">

        {/* 🔹 BRAND */}
        <div className={styles.brandRow}>
          <img
            src={useBaseUrl('/img/logo.svg')}
            alt="Project Logo"
            className={styles.logo}
          />
          <p className={styles.tagline}>
            A next-generation textbook on Physical AI & Humanoid Robotics
          </p>
        </div>

        {/* 🔹 LINKS */}
        {links.length > 0 && (
          <div className="row">
            {links.map((linkGroup, i) => (
              <div key={i} className="col col--3">
                {linkGroup.title && (
                  <h4 className={styles.columnTitle}>
                    {linkGroup.title}
                  </h4>
                )}

                <ul className={styles.linkList}>
                  {linkGroup.items.map((item, key) => (
                    <li key={key}>
                      <FooterLinkItem {...item} />
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        )}

        {/* 🔹 BOTTOM */}
        <div className={styles.bottomBar}>
          <span
            dangerouslySetInnerHTML={{ __html: copyright }}
          />
        </div>

      </div>
    </footer>
  );
}

export default React.memo(Footer);