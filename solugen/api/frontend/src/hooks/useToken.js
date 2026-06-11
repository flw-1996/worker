import { TOKEN } from '@/utils/config';
// import { setStorage, getStorage, removeStorage } from '@/utils/storage';
import Cookies from 'js-cookie'
/**
 * token存取方法
 */
export function useToken() {
  /** 获取token */
  const getToken = () => {
    return Cookies.get(TOKEN) || '';
  };

  /**
   * 设置token
   * @param value token值
   */
  const setToken = (value) => {
    Cookies.set(TOKEN, value, {expires:new Date(Date.now() + 8 * 60 * 60 * 1000)});
  };

  /** 删除token */
   const removeToken = () => {
    Cookies.remove(TOKEN);
  };

  return [getToken, setToken, removeToken];
}
