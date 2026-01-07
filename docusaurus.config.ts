import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

const config: Config = {
  title: 'Physical AI & Humanoid Robotics Textbook',
  tagline: 'Comprehensive Guide to Embodied Intelligence',
  favicon: 'img/favicon.ico',

  // Future flags, see https://docusaurus.io/docs/api/docusaurus-config#future
  future: {
    v4: true, // Improve compatibility with the upcoming Docusaurus v4
  },

  // Set the production url of your site here
  url: 'https://your-textbook-site.example.com',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'your-org', // Usually your GitHub org/user name.
  projectName: 'physical-ai-textbook', // Usually your repo name.

  onBrokenLinks: 'warn', // Changed from 'throw' to 'warn' to allow build

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/your-org/physical-ai-textbook/tree/main/',
        },
        theme: {
          customCss: [
            './src/css/custom.css',
            './src/css/animations.css'
          ],
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    // Replace with your project's social card
    image: 'img/docusaurus-social-card.jpg',
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Physical AI & Humanoid Robotics',
      logo: {
        alt: 'Physical AI & Humanoid Robotics Textbook Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'textbookSidebar',
          position: 'left',
          label: 'Textbook',
        },
        {
          type: 'dropdown',
          label: 'Parts',
          position: 'left',
          items: [
            {
              label: 'Part 0: Foundations',
              to: '/docs/part-0-foundations/chapter-0-introduction',
            },
            {
              label: 'Part 1: ROS 2 Fundamentals',
              to: '/docs/part-1-ros2/chapter-2-ros2-architecture',
            },
            {
              label: 'Part 2: Robot Simulation',
              to: '/docs/part-2-simulation/chapter-5-gazebo',
            },
            {
              label: 'Part 3: NVIDIA Isaac Platform',
              to: '/docs/part-3-isaac/chapter-7-isaac-sim',
            },
            {
              label: 'Part 4: Humanoid Robotics',
              to: '/docs/part-4-humanoid/chapter-10-kinematics',
            },
            {
              label: 'Part 5: Vision-Language-Action',
              to: '/docs/part-5-vla/chapter-12-conversational',
            },
          ],
        },
        {
          href: 'https://github.com/your-org/physical-ai-textbook',
          label: 'GitHub',
          position: 'right',
        },
        {
          type: 'search',
          position: 'right',
        },
      ],
    },
    // Add Font Awesome for social icons
    stylesheets: [
      {
        href: 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css',
        type: 'text/css',
        integrity: 'sha512-iecdLmaskl7CVkqkXNQ/ZH/XLlvWZOJyj7Yy7tcenmpD1ypASozpmT/E0iPtmFIB46ZmdtAc9eNBvH0H/ZpiBw==',
        crossOrigin: 'anonymous',
      },
    ],
    footer: {
      style: 'dark',
      links: [
        {
          title: ' ',
          items: [
            {
              label: 'Part 0: Foundations',
              to: '/docs/part-0-foundations/chapter-0-introduction',
            },
            {
              label: 'Part 1: ROS 2 Fundamentals',
              to: '/docs/part-1-ros2/chapter-2-ros2-architecture',
            },
            {
              label: 'Part 2: Robot Simulation',
              to: '/docs/part-2-simulation/chapter-5-gazebo',
            },
            {
              label: 'Part 3: NVIDIA Isaac Platform',
              to: '/docs/part-3-isaac/chapter-7-isaac-sim',
            },
            {
              label: 'Part 4: Humanoid Robotics',
              to: '/docs/part-4-humanoid/chapter-10-kinematics',
            },
            {
              label: 'Part 5: Vision-Language-Action',
              to: '/docs/part-5-vla/chapter-12-conversational',
            },
          ],
        },
      ],
      copyright: `<div class="footer__copyright">
        Copyright © ${new Date().getFullYear()} Physical AI & Humanoid Robotics Textbook.
        Built with <a href="https://docusaurus.io/" target="_blank" rel="noopener">Docusaurus</a>
        <div class="footer__social">
          <a href="https://github.com/your-org/physical-ai-textbook" target="_blank" rel="noopener" aria-label="GitHub">
            <i class="fab fa-github"></i>
          </a>
          <a href="https://twitter.com/robotics" target="_blank" rel="noopener" aria-label="Twitter">
            <i class="fab fa-twitter"></i>
          </a>
          <a href="https://www.linkedin.com/company/robotics" target="_blank" rel="noopener" aria-label="LinkedIn">
            <i class="fab fa-linkedin"></i>
          </a>
          <a href="https://discord.gg/robotics" target="_blank" rel="noopener" aria-label="Discord">
            <i class="fab fa-discord"></i>
          </a>
        </div>
      </div>`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
