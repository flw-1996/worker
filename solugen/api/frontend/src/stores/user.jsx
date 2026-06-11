import { createSlice } from "@reduxjs/toolkit";
import { setStorage, getStorage, clearStorage } from "@/utils/storage";
import Cookies from "js-cookie";

export const userSlice = createSlice({
  name: "user",
  initialState: {
    // 用户权限
    permissions: [],
    permTypes: {},
    // 用户信息
    userInfo: {
      id: null,
      username: "",
      email: "",
      roles: []
    },
  },
  reducers: {
    /** 设置用户信息 */
    setUserInfo: (state, action) => {
      state.userInfo = action.payload;
    },
    /** 设置权限 */
    setPermissions: (state, action) => {
      state.permissions = action.payload;
      action.payload.forEach((i) => {
        state.permTypes[i.mixinPath] = i.permTypes;
      });
    },
    /** 清除用户信息 */
    clearInfo: (state) => {
      state.userInfo = { id: null, username: "", email: "", roles: [] };
      if (window.__saveXtermStateBeforeLeave) window.__saveXtermStateBeforeLeave();
      const theme = getStorage("theme_key") || "light";
      const darkVariant = getStorage("DARK_VARIANT_KEY") || "0";
      const language = getStorage("language") || "en-US";
      const isRemember = getStorage("_op_isRemember") || "false";
      const _op_username = getStorage("_op_username") || "";
      const _op_password = getStorage("_op_password") || "";
      clearStorage(); // xterm 数据会被自动保留
      Cookies.remove('userInfo');
      Cookies.remove('accessToken');
      setStorage("theme_key", theme);
      setStorage("DARK_VARIANT_KEY", darkVariant);
      setStorage("language", language);
      setStorage("_op_isRemember", isRemember);
      if (isRemember == "true") {
        setStorage("_op_username", _op_username);
        setStorage("_op_password", _op_password);
      }
    },
  },
});

export const { setUserInfo, setPermissions, clearInfo } = userSlice.actions;

export default userSlice.reducer;
