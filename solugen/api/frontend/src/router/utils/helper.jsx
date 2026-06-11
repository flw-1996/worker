import { ROUTER_EXCLUDE } from "./config";
import loadable from "@loadable/component";

/**
 * 路由添加layout
 * @param routes - 路由数据
 */
export function layoutRoutes(routes) {
  const layouts = []; // layout内部组件

  for (let i = 0; i < routes.length; i++) {
    const { path } = routes[i];
    // 路径为登录页不添加layouts
    if (path !== "login") {
      layouts.push(routes[i]);
    }
  }

  return layouts;
}

/**
 * 处理路由
 * @param routes - 路由数据
 */
export function handleRoutes(routes) {
  const layouts = []; // layout内部组件

  for (const key in routes) {
    // 是否在排除名单中
    const isExclude = handleRouterExclude(key);
    if (isExclude) continue;

    const path = getRouterPage(key);
    // console.log(path);
    if (path === "/login") continue;

    const ComponentNode = loadable(routes[key], {
      // 骨架屏
      fallback: (
        <div
          aria-live="polite"
          role="status"
          className="loading medium"
          style={{
            position: "absolute",
            left: "50%",
            top: "50%",
            transform: "translate(-50%, -50%)",
          }}
        ></div>
      ),
    });

    layouts.push({
      path,
      element: <ComponentNode />,
    });
  }

  return layouts;
}

/**
 * 匹配路由是否在排查名单中
 * @param path - 路径
 */
function handleRouterExclude(path) {
  for (let i = 0; i < ROUTER_EXCLUDE.length; i++) {
    let item = ROUTER_EXCLUDE[i];

    // 如果不是文件类型则转为文件夹
    if (!item.includes(".")) {
      item = `/${item}/`;
    }

    if (path.includes(item)) return true;
  }

  return false;
}

function getRouterPage(path) {
  // 获取page数据后面数据
  const pageIndex = path.indexOf('views_v2') + 5;
  // 文件后缀
  const lastIndex = path.lastIndexOf('/');
  // 去除pages和文件后缀
  let result = path.substring(pageIndex, lastIndex);

  // 如果是首页则直接返回/
  if (result === '/index') return '/';

  return result;
}
