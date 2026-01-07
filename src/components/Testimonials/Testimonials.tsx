import clsx from 'clsx';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

type Testimonial = {
  name: string;
  role: string;
  content: string;
  avatar?: string;
};

const TestimonialList: Testimonial[] = [
  {
    name: 'Dr. Sarah Johnson',
    role: 'Robotics Researcher, MIT',
    content: 'This textbook fills a critical gap in the field, providing comprehensive coverage of Physical AI and humanoid robotics with practical examples.'
  },
  {
    name: 'Prof. Michael Chen',
    role: 'Director of AI Lab, Stanford',
    content: 'An exceptional resource that bridges the gap between theoretical AI and real-world robotic applications. Highly recommended.'
  },
  {
    name: 'Alex Rodriguez',
    role: 'Senior Robotics Engineer, Boston Dynamics',
    content: 'The hands-on approach and cutting-edge content make this an invaluable resource for both students and professionals.'
  }
];

function TestimonialCard({ name, role, content }: Testimonial) {
  return (
    <div className={clsx('col col--4', styles.testimonialCard)}>
      <div className={clsx(styles.testimonialContent, 'textbook-card')}>
        <p className={styles.quote}>"{content}"</p>
        <div className={styles.authorInfo}>
          <h4 className={styles.authorName}>{name}</h4>
          <p className={styles.authorRole}>{role}</p>
        </div>
      </div>
    </div>
  );
}

export default function Testimonials(): JSX.Element {
  return (
    <section className={clsx(styles.testimonials, 'textbook-container')}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <Heading as="h2" className={styles.testimonialsTitle}>
              What Experts Are Saying
            </Heading>
            <p className={styles.testimonialsSubtitle}>
              Don't just take our word for it - hear from leading experts in the field
            </p>
          </div>
        </div>
        
        <div className="row">
          {TestimonialList.map((testimonial, idx) => (
            <TestimonialCard key={idx} {...testimonial} />
          ))}
        </div>
      </div>
    </section>
  );
}