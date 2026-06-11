import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { Provider } from "react-redux";
import { I18nextProvider } from "react-i18next";
import Router from "./router";
import { store } from "./stores";
import i18n from "./locale";
import "@eds/vanilla/eds.min.css";
import "@dsi/react-eds/dist/styles.min.css";

let hasReloaded = false;
window.addEventListener('error', (event) => {
  if (!hasReloaded && event.message?.includes('dynamically imported module')) {
    hasReloaded = true;
    window.location.reload();
  }
});

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <Provider store={store}>
      <I18nextProvider i18n={i18n}>
          <Router />
      </I18nextProvider>
    </Provider>
  </StrictMode>
);