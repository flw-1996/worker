import { useState, useEffect, useCallback } from "react";
import { useStyles } from "./style.jsx";
import { THEME_KEY, LANGUAGE } from "@/utils/config";
import { setThemeValue, setLanguage } from "@/stores/public";
import { getMarkdownFiles, getMarkdownContent } from "@/servers/api";
import { useTranslation } from "react-i18next";
import { useNavigate, useLocation } from "react-router-dom";
import { useDispatch } from "react-redux";
import { setStorage, getStorage } from "@/utils/storage";
import { Form, theme, Layout } from "antd";
import LoginPanel from "./login/login.jsx";
import RegisterPanel from "./login/register.jsx";
import LoginSSOPanel from "./login/loginSSO.jsx";
import WelcomeComponent from "./home/welcomeComponent.jsx";
import DocsComponent from "./docs/docsComponent.jsx";

const { Header } = Layout;
const { useToken } = theme;
const DARK_VARIANT_KEY = "DARK_VARIANT_KEY";

export default function LoginComp() {
  const { t, i18n } = useTranslation();
  const navigate = useNavigate();
  const location = useLocation();
  const dispatch = useDispatch();
  const themeCache = getStorage(THEME_KEY) || "dark";
  const darkVariant = getStorage("DARK_VARIANT_KEY") || "0";
  const languageCache = getStorage(LANGUAGE) || "en-EN";
  const [isRegister, setIsRegister] = useState(false);
  const [isSSO, setIsSSO] = useState(true);
  const [isFormTransitioning, setIsFormTransitioning] = useState(false);
  const [loading, setLoading] = useState(false);
  const [formAnimationPhase, setFormAnimationPhase] = useState('idle');
  const [prevFormType, setPrevFormType] = useState('login');

  const getCurrentFormType = () => {
    if (isSSO) return 'sso';
    if (isRegister) return 'register';
    return 'login';
  };

  const getCardHeight = () => {
    if (isSSO) return '280px';
    if (isRegister) return '400px';
    return '320px';
  };

  const getFormTransformStyle = () => {
    const baseStyle = {
      transition: 'all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55)',
      width: '100%',
      willChange: 'transform, opacity'
    };

    switch (formAnimationPhase) {
      case 'exit':
        return {
          ...baseStyle,
          opacity: 0,
          transform: 'translateY(-12px) scale(0.97)'
        };
      case 'enter':
        return {
          ...baseStyle,
          opacity: 0,
          transform: 'translateY(12px) scale(0.97)'
        };
      default:
        return {
          ...baseStyle,
          opacity: 1,
          transform: 'translateY(0) scale(1)'
        };
    }
  };

  const handleFormSwitch = (callback) => {
    setFormAnimationPhase('exit');
    setIsFormTransitioning(true);
    
    setTimeout(() => {
      callback();
      setPrevFormType(getCurrentFormType());
      setFormAnimationPhase('enter');
      
      setTimeout(() => {
        setFormAnimationPhase('idle');
        setIsFormTransitioning(false);
      }, 250);
    }, 250);
  };

  const token_theme = useToken()
  const { styles } = useStyles(token_theme);
  const [loginForm] = Form.useForm();
  const [registerForm] = Form.useForm();
  const [errorMsg, setErrorMsg] = useState([""])
  const [isTransitioning, setIsTransitioning] = useState(false);
  const [docsCache, setDocsCache] = useState(new Map());
  const [docsLoaded, setDocsLoaded] = useState(false);
  
  const currentPath = location.pathname.split('/').pop() || 'home';
  const [prevPath, setPrevPath] = useState(currentPath);
  const [animationPhase, setAnimationPhase] = useState('idle'); // 'idle', 'exit', 'enter'

  useEffect(() => {
    if (prevPath !== currentPath) {
      setAnimationPhase('exit');
      setIsTransitioning(true);
      
      const exitTimer = setTimeout(() => {
        setPrevPath(currentPath);
        setAnimationPhase('enter');
        
        const enterTimer = setTimeout(() => {
          setAnimationPhase('idle');
          setIsTransitioning(false);
        }, 150);
        
        return () => clearTimeout(enterTimer);
      }, 150);
      
      return () => clearTimeout(exitTimer);
    }
  }, [currentPath, prevPath]);

  const init = useCallback(() => {
    setStorage(THEME_KEY, themeCache);
    const currentDarkVariant = getStorage(DARK_VARIANT_KEY);
    if (!currentDarkVariant && currentDarkVariant !== "0") {
      setStorage(DARK_VARIANT_KEY, "0");
    }
    document.body.className = themeCache;
    dispatch(setThemeValue(themeCache));
    setStorage(LANGUAGE, languageCache);
    i18n.changeLanguage(languageCache);
    dispatch(setLanguage(languageCache));
  }, [dispatch, i18n, themeCache, languageCache]);

  const preloadDocs = useCallback(async () => {
    if (docsLoaded || docsCache.size > 0) return;
    
    // 使用sessionStorage实现6小时缓存，关闭浏览器会清除
    const cachedDocs = sessionStorage.getItem('docs_cache');
    const cacheTimestamp = sessionStorage.getItem('docs_cache_timestamp');
    const CACHE_DURATION = 6 * 60 * 60 * 1000; // 6小时
    
    if (cachedDocs && cacheTimestamp && (Date.now() - parseInt(cacheTimestamp)) < CACHE_DURATION) {
      try {
        const parsedCache = JSON.parse(cachedDocs);
        const cacheMap = new Map(parsedCache);
        setDocsCache(cacheMap);
        setDocsLoaded(true);
        return;
      } catch (error) {
        console.error('Failed to parse cached docs:', error);
      }
    }
    
    setDocsLoaded(true);
    
    try {
      const result = await getMarkdownFiles();
      if (result.code === 200) {
        const files = result.data;
        const cache = new Map();

        const priorityFiles = files.filter(file => 
          file.name === 'Introduction' || 
          file.name === 'Getting Started' ||
          file.name === 'README'
        );
        const otherFiles = files.filter(file => !priorityFiles.includes(file));

        for (const file of priorityFiles) {
          try {
            const contentResult = await getMarkdownContent({ file: file.path });
            if (contentResult.code === 200) {
              let content = contentResult.data;
              content = content.replace(/^---[\s\S]*?---\n?/, '');
              content = content.replace(/\\n/g, '\n');
              cache.set(file.path, content);
            }
          } catch (error) {
            console.error(`Failed to preload priority file ${file.path}:`, error);
          }
        }
        
        const batchSize = 3;
        for (let i = 0; i < otherFiles.length; i += batchSize) {
          const batch = otherFiles.slice(i, i + batchSize);
          await Promise.all(batch.map(async (file) => {
            try {
              const contentResult = await getMarkdownContent({ file: file.path });
              if (contentResult.code === 200) {
                let content = contentResult.data;
                content = content.replace(/^---[\s\S]*?---\n?/, '');
                content = content.replace(/\\n/g, '\n');
                cache.set(file.path, content);
              }
            } catch (error) {
              console.error(`Failed to preload ${file.path}:`, error);
            }
          }));
          if (i + batchSize < otherFiles.length) {
            await new Promise(resolve => setTimeout(resolve, 20));
          }
        }
        
        // 保存到sessionStorage（6小时有效期，关闭浏览器会清除）
        sessionStorage.setItem('docs_cache', JSON.stringify([...cache]));
        sessionStorage.setItem('docs_cache_timestamp', Date.now().toString());
        setDocsCache(cache);
      }
    } catch (error) {
      console.error('Failed to preload docs:', error);
      setDocsLoaded(false);
    }
  }, [docsLoaded, docsCache.size]);

  useEffect(() => {
    init();
  }, []);

  useEffect(() => {
    // 检查是否有SSO错误，如果有则立即切换到SSO界面
    const ssoError = sessionStorage.getItem('sso_error');
    if (ssoError) {
      setIsSSO(true);
      setIsRegister(false);
    }
  }, []);

  useEffect(() => {
    if (!docsLoaded && docsCache.size === 0) {
      const timer = setTimeout(() => {
        preloadDocs();
      }, 200);
      return () => clearTimeout(timer);
    }
  }, [docsLoaded, docsCache.size]);

  const getTransformStyle = () => {
    const baseStyle = {
      transition: 'all 0.25s cubic-bezier(0.25, 0.46, 0.45, 0.94)',
      width: '100%',
      height: '100%',
      willChange: 'transform, opacity, filter'
    };

    switch (animationPhase) {
      case 'exit':
        return {
          ...baseStyle,
          opacity: 0,
          transform: 'translateX(-40px) scale(0.96)',
          filter: 'blur(3px)'
        };
      case 'enter':
        return {
          ...baseStyle,
          opacity: 0,
          transform: 'translateX(40px) scale(0.96)',
          filter: 'blur(3px)'
        };
      default:
        return {
          ...baseStyle,
          opacity: 1,
          transform: 'translateX(0) scale(1)',
          filter: 'blur(0px)'
        };
    }
  };

  const renderContent = () => {
    const pathToRender = animationPhase === 'enter' ? currentPath : prevPath;
    
    if (pathToRender === 'docs') {
      return <DocsComponent styles={styles} docsCache={docsCache} />;
    }
    if (pathToRender === 'login') {
      return (
        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', paddingBottom: '80px', height: '100%' }}>
          <div style={{
            width: '350px', 
            position: 'relative',
          }}>
            <div style={getFormTransformStyle()}>
              {isSSO ? <LoginSSOPanel styles={styles} setErrorMsg={setErrorMsg} onSwitchToLogin={() => {
                handleFormSwitch(() => {
                  setIsSSO(false);
                  setIsRegister(false);
                  setErrorMsg(['']);
                });
              }} /> : (isRegister ? <RegisterPanel styles={styles} registerForm={registerForm} setErrorMsg={setErrorMsg} setLoading={setLoading} onSwitchToLogin={() => {
                handleFormSwitch(() => {
                  setIsRegister(false);
                  setIsSSO(false);
                  setErrorMsg(['']);
                });
              }} /> : <LoginPanel styles={styles} loginForm={loginForm} setErrorMsg={setErrorMsg} setLoading={setLoading} onSwitchToRegister={() => {
                handleFormSwitch(() => {
                  setIsRegister(true);
                  setIsSSO(false);
                  setErrorMsg(['']);
                });
              }} onSwitchToSSO={() => {
                handleFormSwitch(() => {
                  setIsSSO(true);
                  setIsRegister(false);
                  setErrorMsg(['']);
                });
              }} />)}
            </div>
            <Form.Item style={{ textAlign: 'center' }}>
              <Form.ErrorList errors={errorMsg} className="warning" style={{ color: '#ff7875' }} />
            </Form.Item>
          </div>
        </div>
      );
    }
    return <WelcomeComponent styles={styles} onClose={() => {
      setAnimationPhase('exit');
      setIsTransitioning(true);
      setTimeout(() => navigate('/app/login'), 150);
    }} onDocs={() => {
      setAnimationPhase('exit');
      setIsTransitioning(true);
      setTimeout(() => navigate('/app/docs'), 150);
    }} />;
  };

  return (
    <div className={styles.aiBg}>
      <Header className={styles.header}>
        <div className={styles.headerLeft}>
          <div>eSoluGen</div>
        </div>
        <div className={styles.headerCenter}>
          <div className={`${styles.cliButton} ${currentPath === 'home' ? 'active' : ''}`} onClick={() => {
            if (currentPath !== 'home') {
              setAnimationPhase('exit');
              setIsTransitioning(true);
              setTimeout(() => navigate('/app/home'), 150);
            }
          }} style={{ userSelect: 'none' }}>HOME</div>
          <div className={`${styles.cliButton} ${currentPath === 'docs' ? 'active' : ''}`} onClick={() => {
            if (currentPath !== 'docs') {
              setAnimationPhase('exit');
              setIsTransitioning(true);
              setTimeout(() => navigate('/app/docs'), 150);
            }
          }} style={{ userSelect: 'none' }}>DOCS</div>
        </div>
        <div className={styles.headerRight}>
          <div className={styles.headerRightContainer}>
            <div className={styles.userAvatar} onClick={() => {
              if (currentPath === 'login') {
                handleFormSwitch(() => {
                  if (isSSO) {
                    setIsSSO(false);
                    setIsRegister(false);
                  } else {
                    setIsSSO(true);
                    setIsRegister(false);
                  }
                  setErrorMsg(['']);
                });
              } else {
                setAnimationPhase('exit');
                setIsTransitioning(true);
                setIsRegister(false);
                setIsSSO(true);
                setTimeout(() => navigate('/app/login'), 150);
                setErrorMsg(['']);
              }
            }} style={{ backgroundColor: '#28a745', cursor: 'pointer', userSelect: 'none' }}>
              {currentPath === 'login' ? (isSSO ? 'Sign in' : 'SSO Login') : 'Sign in'}
            </div>
          </div>
        </div>
      </Header>
      <div style={{ position: 'relative', height: 'calc(100vh - 46px)', overflow: 'hidden' }}>
        <div style={getTransformStyle()}>
          {renderContent()}
        </div>
        <div style={{ position: 'absolute', bottom: '16px', left: 0, right: 0, textAlign: 'center', fontSize: '10px', color: '#999', lineHeight: '1.6', zIndex: 1 }}>
          <div>© Ericsson AB 2025-2026 - All Rights Reserved.</div>
          <div>No part of this software may be reproduced in any form without the written permission of the copyright holder.</div>
        </div>
      </div>
    </div>
  );
}