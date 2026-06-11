import { useSelector } from 'react-redux';
import Cookies from "js-cookie";

// import { getStorage } from '@/utils/storage';
/**
 * 获取常用的状态数据
 */
export const useCommonStore = () => {
  let userInfo = Cookies.get('userInfo')
  if(userInfo && userInfo !== 'undefined'){
    userInfo = JSON.parse(userInfo)
  } else {
    userInfo = null
  }
  // 权限
  const permissions = useSelector((state) => {
    return state.user.permissions
  });
  // 按钮权限
  const permTypes = useSelector((state) => {
    return state.user.permTypes
  });
  const userId = useSelector((state) => state.user.userInfo.id || userInfo?.id);
  // 用户名
  const username = useSelector((state) => state.user.userInfo.username || userInfo?.user_name);
  // EID
  const eid = useSelector((state) => state.user.userInfo.eid || userInfo?.eid);
  // 是否全屏
  const isFullscreen = useSelector((state) => state.public.isFullscreen);
  // 打开的菜单名
  const openMenus = useSelector((state) => state.menu.openMenus);
  // 主题
  const theme = useSelector((state) => state.public.theme);
  // 菜单数据
  const menuList = useSelector((state) => state.menu.menuList);
  // 语言
  const language = useSelector((state) => state.public.language);
  // 角色
  const roles  = useSelector((state) => state.user.userInfo.solu_group || userInfo?.solu_group);
  // 所属组
  const group  = useSelector((state) => state.user.userInfo.solu_group || userInfo?.solu_group);

  return {
    isFullscreen,
    permissions,
    userId,
    username,
    eid,
    openMenus,
    theme,
    menuList,
    language,
    permTypes,
    roles,
    group
  };
};