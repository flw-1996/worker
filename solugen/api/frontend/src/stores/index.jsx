import { configureStore } from "@reduxjs/toolkit";
import publicReducer from "./public";
import userReducer from "./user";
import menuReducer from "./menu";

export const store = configureStore({
  reducer: {
    public: publicReducer,
    user: userReducer,
    menu: menuReducer,
  },
});
