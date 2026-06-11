import DocsComponent from './docsComponent.jsx';
import { useDocsStyles } from './docsStyle.jsx';
import { useStyles } from '../style.jsx';
import { useNavigate } from 'react-router-dom';
import { Layout, theme } from 'antd';
import { useState, useEffect } from 'react';

const { Header } = Layout;
const { useToken } = theme;

export default function DocsPage() {
  const { styles: docsStyles } = useDocsStyles();
  const navigate = useNavigate();
  const token_theme = useToken();
  const { styles } = useStyles(token_theme);
  const [isTransitioning, setIsTransitioning] = useState(false);
  const [isVisible, setIsVisible] = useState(false);
  
  useEffect(() => {
    const timer = setTimeout(() => setIsVisible(true), 100);
    return () => clearTimeout(timer);
  }, []);

  const navigateWithTransition = (path) => {
    setIsTransitioning(true);
    setTimeout(() => {
      navigate(path);
    }, 150);
  };
  
  return (
    <div className={styles.aiBg}>
      <Header className={styles.header}>
        <div className={styles.headerLeft}>
          <div><i className="icon icon-econ"> </i></div>
          <div>eSoluGen</div>
        </div>
        <div className={styles.headerCenter}>
          <div className={styles.cliButton} onClick={() => navigateWithTransition('/home')} style={{ userSelect: 'none' }}>HOME</div>
          <div className={`${styles.cliButton} active`} style={{ userSelect: 'none' }}>DOCS</div>
        </div>
        <div className={styles.headerRight}>
          <div className={styles.headerRightContainer}>
            <div className={styles.userAvatar} onClick={() => navigateWithTransition('/home')} style={{ backgroundColor: '#28a745', cursor: 'pointer', userSelect: 'none' }}>
              Sign in
            </div>
          </div>
        </div>
      </Header>
      <div style={{ position: 'relative', height: 'calc(100vh - 46px)', overflow: 'hidden' }}>
        <div style={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          opacity: (isTransitioning || !isVisible) ? 0 : 1,
          transform: (isTransitioning || !isVisible) ? 'translateY(20px)' : 'translateY(0)',
          transition: 'opacity 0.3s ease, transform 0.3s ease'
        }}>
          <DocsComponent styles={docsStyles} />
        </div>
      </div>
    </div>
  );
}