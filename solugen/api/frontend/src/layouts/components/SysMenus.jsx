import PropTypes from "prop-types";
import MenuItem from "./MenuItem";
import { useLocation } from "react-router-dom";
import { useTranslation } from "react-i18next";

function getActive(currentPath, menuPath) {
  let paths = currentPath.match(/\/+[^\/]+/g) || [];
  return [
    "title",
    "item",
    paths.indexOf(menuPath) !== -1 ? "active" : "closed",
  ].join(" ");
}

function SysMenus(props) {
  const { t } = useTranslation();
  const location = useLocation();
  const currentPath = location.pathname;
  const menus = props.menus;
  const parentMenuTitle = props.parentMenuTitle || "";
  const parentMenuPath = props.parentMenuPath || "";
  return (
    <ul className="sys-menus-ul">
      {menus.map((menu) => {
        if (!menu.children || menu.children.length <= 0) {
          return (
            <MenuItem
              path={menu.path}
              title={menu.title}
              key={menu.id}
              parentMenuTitle={parentMenuTitle}
              parentMenuPath={parentMenuPath}
            ></MenuItem>
          );
        } else {
          return (
            <li key={menu.id} className="sys-menus">
              <span className={getActive(currentPath, menu.path)}>
                {t(`menu.${menu.path}`)}
              </span>
              <SysMenus
                menus={menu.children}
                parentMenuTitle={menu.title}
                parentMenuPath={menu.path}
              ></SysMenus>
            </li>
          );
        }
      })}
    </ul>
  );
}

SysMenus.propTypes = {
  menus: PropTypes.array,
  parentMenuTitle: PropTypes.string,
};

export default SysMenus;
