// 公开路由配置 - 不需要登录验证的路由
export const PUBLIC_ROUTES = [
  '/login',
  '/app/home',
  '/app/docs'
];

export const isPublicRoute = (path) => {
  return PUBLIC_ROUTES.some(route => path.startsWith(route));
};
