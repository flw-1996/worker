import PropTypes from "prop-types";
import { useDispatch } from "react-redux";
import { useLocation, NavLink } from "react-router-dom";
import { setOpenMenus } from "@/stores/menu";
import { setStorage,getStorage} from "@/utils/storage";
import { useTranslation } from "react-i18next";
function getActive(currentPath, targetRoute) {
  return ["item", currentPath === targetRoute ? "active" : ""].join(" ");
}
function MenuItem(props) {
  const { t } = useTranslation();
  // console.log(props);
  const dispatch = useDispatch();
  const location = useLocation();
  const currentPath = location.pathname;
  const { path, title, parentMenuTitle, parentMenuPath } = props;
  const mixinPath = `${parentMenuPath}${path}`;
  const handleEES = ()=>{
    const token = getStorage("accessToken")
    const eesUrl = window.location.protocol + "//" + (window.location.hostname == "localhost" ? "10.170.50.101" : window.location.hostname) + ":8008/#/main/flow?accessToken=" + token
    window.open(eesUrl,"ees_another_window")
  }
  return (
    <li className="sys-menus">
      {path == "/ees" ? (
        <div onClick={handleEES} className={getActive(currentPath, mixinPath)}>{t(`menu.${path}`)}</div>
      ) : (
        <NavLink to={mixinPath} className={getActive(currentPath, mixinPath)}>
          {t(`menu.${path}`)}
        </NavLink>
      )}
    </li>
  );
}

MenuItem.propTypes = {
  path: PropTypes.string,
  title: PropTypes.string,
  parentMenuTitle: PropTypes.string,
  parentMenuPath: PropTypes.string,
};

export default MenuItem;
