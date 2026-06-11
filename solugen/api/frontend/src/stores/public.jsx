import { createSlice } from '@reduxjs/toolkit';

export const publicSlice = createSlice({
  name: 'public',
  initialState: {
    theme: 'light', // 主题 'dark' | 'light'
    isFullscreen: false, // 是否全屏
    language:'en-US'
  },
  reducers: {
    /** 设置主题 */
    setThemeValue: (state, action) => {
      state.theme = action.payload;
    },
    /** 设置全屏 */
    setFullscreen: (state, action) => {
      state.isFullscreen = action.payload;
    },
    /** 设置语言 */
    setLanguage: (state, action) => {
      state.language = action.payload;
    }
  }
});

export const {
  setThemeValue,
  setFullscreen,
  setLanguage
} = publicSlice.actions;

export default publicSlice.reducer;