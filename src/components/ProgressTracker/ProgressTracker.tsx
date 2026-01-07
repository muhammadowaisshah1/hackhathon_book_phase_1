import type {ReactNode} from 'react';
import clsx from 'clsx';
import styles from './styles.module.css';

type ProgressTrackerProps = {
  chapters: { id: string; title: string; completed: boolean }[];
};

export default function ProgressTracker({ chapters }: ProgressTrackerProps): ReactNode {
  const totalChapters = chapters.length;
  const completedChapters = chapters.filter(chapter => chapter.completed).length;
  const progressPercentage = totalChapters > 0 ? Math.round((completedChapters / totalChapters) * 100) : 0;

  return (
    <div className={clsx(styles.progressTracker, 'textbook-card')}>
      <div className="padding--md">
        <h3 className={styles.progressTitle}>Learning Progress</h3>
        <div className={styles.progressBarContainer}>
          <div className={styles.progressBar}>
            <div
              className={styles.progressBarFill}
              style={{ width: `${progressPercentage}%` }}
            ></div>
          </div>
          <span className={styles.progressText}>{progressPercentage}% Complete</span>
        </div>
        <div className={styles.chaptersList}>
          {chapters.map((chapter, index) => (
            <div key={chapter.id} className={styles.chapterItem}>
              <div className={styles.chapterStatus}>
                {chapter.completed ? (
                  <span className={styles.completedIcon}>✓</span>
                ) : (
                  <span className={styles.pendingIcon}>○</span>
                )}
              </div>
              <span className={clsx(styles.chapterTitle, {
                [styles.completed]: chapter.completed
              })}>
                {chapter.title}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}