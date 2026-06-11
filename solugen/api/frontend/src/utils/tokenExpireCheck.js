import { getStorage } from "./storage";
import Cookies from "js-cookie";
import { TOKEN, TOKEN_EXPIRE_TIME } from "./config";

export const isTokenExpired = () => {
  const loginTime = getStorage("loginTime");
  if (!loginTime) return false;
  
  return Date.now() - parseInt(loginTime) > TOKEN_EXPIRE_TIME;
};

export const handleTokenExpire = () => {
  // 在页面跳转前同步保存终端状态
  if (window.__saveXtermStateBeforeLeave) window.__saveXtermStateBeforeLeave();

  Cookies.remove(TOKEN);
  localStorage.removeItem('userInfo');
  localStorage.removeItem('loginTime');
  sessionStorage.removeItem('userInfo');
  
  const currentPath = window.location.hash.slice(1) || '/';
  if (currentPath !== '/login' && !currentPath.startsWith('/app/')) {
    window.location.href = window.location.origin + '/#/login';
  }
};

export const initTokenExpireCheck = () => {
  const checkToken = () => {
    const currentPath = window.location.hash.slice(1) || '/';
    // 在登录相关页面不进行检查
    if (currentPath === '/login' || currentPath.startsWith('/app/')) return;
    
    const token = Cookies.get(TOKEN);
    const loginTime = getStorage("loginTime");
    
    // 如果有登录时间但没有token，说明token被清除了
    if (loginTime && !token) {
      handleTokenExpire();
      return;
    }
    
    // 如果没有token也没有登录时间，不做处理
    if (!token && !loginTime) return;
    
    // 检查token是否过期
    if (token && loginTime && isTokenExpired()) {
      handleTokenExpire();
    }
  };
  
  // 页面可见性变化时检查
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) checkToken();
  });
  
  // 用户活动时检查（节流）
  const events = ['click', 'keydown', 'scroll', 'mousemove', 'touchstart'];
  let lastCheck = 0;
  const throttle = 5000; // 5秒节流
  
  events.forEach(event => {
    document.addEventListener(event, () => {
      const now = Date.now();
      if (now - lastCheck > throttle) {
        lastCheck = now;
        checkToken();
      }
    }, { passive: true });
  });
  
  // 初始检查
  checkToken();
};
