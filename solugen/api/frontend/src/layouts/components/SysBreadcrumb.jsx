import React, { useState, useEffect, useCallback } from "react";
import { Breadcrumb } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { useNavigate, useLocation } from "react-router-dom";
import { setOpenMenus } from "@/stores/menu";
import { setStorage } from "@/utils/storage";
import { useDispatch } from "react-redux";
import { useCommonStore } from "#/useCommonStore";
import { filter } from "lodash";

function SysBreadcrumb() {
  const { t } = useTranslation();
  const [data, setData] = useState([]);

  const loaction = useLocation();
  const { permissions } = useCommonStore();
  const navigate = useNavigate();
  const dispatch = useDispatch();

  const getMenuTitle = useCallback(() => {
    let openMenus = [
      {
        title: t("home"),
        path: "/",
        action: () => {
          navigate("/");
          dispatch(setOpenMenus([]));
          setStorage("openMenus", JSON.stringify([]));
        },
      },
    ];
    // 过滤获取当前路由信息
    const menuRoute = filter(permissions, { mixinPath: loaction.pathname })[0];
    // 判断是否是首页
    if (menuRoute && loaction.pathname !== "/") {
      // 判断是否有父级路由
      if (menuRoute.parentId) {
        const parentRoute = filter(permissions, { id: menuRoute.parentId })[0];
        // 添加父级路由
        openMenus.push({
          title: t(`menu.${parentRoute.path}`),
          path: parentRoute.path,
          action: () => {},
        });
      }
      // 添加当前路由
      openMenus.push({
        title: t(`menu.${menuRoute.path}`),
        path: menuRoute.path,
        action: () => {},
      });
    }
    // 保存
    setStorage("openMenus", JSON.stringify(openMenus.map((i) => i.path)));
    // 更新Breadcrumb
    setData(openMenus);
  }, [t, loaction.pathname, permissions, navigate, dispatch]);

  useEffect(() => {
    getMenuTitle();
  }, [getMenuTitle]);

  return <Breadcrumb data={data} />;
}

export default SysBreadcrumb;
