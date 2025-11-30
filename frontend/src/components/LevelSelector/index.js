import React from 'react';
import Link from '@docusaurus/Link';
import clsx from 'clsx';

const LevelSelector = ({ currentLevel }) => {
  return (
    <div className="level-selector">
      <Link
        to="./beginner"
        className={clsx('level-btn', 'beginner', {
          active: currentLevel === 'beginner',
        })}>
        Beginner
      </Link>
      <Link
        to="./intermediate"
        className={clsx('level-btn', 'intermediate', {
          active: currentLevel === 'intermediate',
        })}>
        Intermediate
      </Link>
      <Link
        to="./advanced"
        className={clsx('level-btn', 'advanced', {
          active: currentLevel === 'advanced',
        })}>
        Advanced
      </Link>
    </div>
  );
};

export default LevelSelector;
