import { createSlice } from '@reduxjs/toolkit';

const menuSlice = createSlice({
  name: 'menu',
  initialState: {
    menuList: [], // 菜单列表数据
    openMenus: [], // 打开的菜单名
  },
  reducers: {
    setOpenMenus: (state, action) => {
      state.openMenus = action.payload;
    },
    setMenuList: (state, action) => {
      state.menuList = action.payload;
    },
  }
});

export const {
  setMenuList,
  setOpenMenus
} = menuSlice.actions;

export default menuSlice.reducer;