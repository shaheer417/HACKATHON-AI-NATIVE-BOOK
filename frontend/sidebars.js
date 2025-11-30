// @ts-check

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.

 @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */
const sidebars = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  tutorialSidebar: [
    {
      type: 'category',
      label: 'Chapter 1: Physical AI and Humanoid Robotics',
      items: [
        'chapter-1/beginner',
        'chapter-1/intermediate',
        'chapter-1/advanced',
      ],
    },
    {
      type: 'category',
      label: 'Chapter 2: Physical AI and Humanoid Robotics',
      items: [
        'chapter-2/beginner',
        'chapter-2/intermediate',
        'chapter-2/advanced',
      ],
    },
    {
      type: 'category',
      label: 'Chapter 3: Physical AI and Humanoid Robotics',
      items: [
        'chapter-3/beginner',
        'chapter-3/intermediate',
        'chapter-3/advanced',
      ],
    },
    'intro',
    {
      type: 'category',
      label: 'Tutorial - Basics',
      items: [
        'tutorial-basics/create-a-document',
        'tutorial-basics/create-a-blog-post',
        'tutorial-basics/create-a-page',
        'tutorial-basics/markdown-features',
        'tutorial-basics/deploy-your-site',
        'tutorial-basics/congratulations',
      ],
    },
    {
      type: 'category',
      label: 'Tutorial - Extras',
      items: [
        'tutorial-extras/manage-docs-versions',
        'tutorial-extras/translate-your-site',
      ],
    },
  ],

  // But you can create a sidebar manually
  /*
  tutorialSidebar: [
    'intro',
    'hello',
    {
      type: 'category',
      label: 'Tutorial',
      items: ['tutorial-basics/create-a-document'],
    },
  ],
   */
};

export default sidebars;
