import { useDispatch } from "react-redux";
import { useTranslation } from "react-i18next";
import { THEME_KEY } from "@/utils/config";
import { setStorage, getStorage } from "@/utils/storage";
import { setThemeValue } from "@/stores/public";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { theme } from "antd";
const { useToken } = theme;
import { useStyles } from "@/layouts/components/style.jsx";

const DARK_VARIANT_KEY = "DARK_VARIANT_KEY";

function SysTheme() {
  const { t } = useTranslation();
  const dispatch = useDispatch();
  const { updateTheme, usedTheme } = useThemeContext();
  const token_theme = useToken();
  const { styles, cx } = useStyles(token_theme);

  const handleThemeChange = (newTheme, variant = 0) => {
    setStorage(THEME_KEY, newTheme);
    dispatch(setThemeValue(newTheme));
    document.documentElement.setAttribute('data-theme', newTheme);
    if (newTheme === "light") {
      setStorage(DARK_VARIANT_KEY, variant.toString());
      updateTheme([0, variant]);
    } else if (newTheme === "dark") {
      setStorage(DARK_VARIANT_KEY, variant.toString());
      updateTheme([1, variant]);
    }
  };

  return (
    <div className={styles.sysTheme}>
      <div className="theme-label">{t("switchTheme")}</div>
      <div className="theme-row">
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 0 && usedTheme[1] === 0 })}
          onClick={() => handleThemeChange("light", 0)}
          style={{ backgroundColor: '#f5f0e8' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 0 && usedTheme[1] === 3 })}
          onClick={() => handleThemeChange("light", 3)}
          style={{ backgroundColor: '#f0f2f5' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 0 && usedTheme[1] === 2 })}
          onClick={() => handleThemeChange("light", 2)}
          style={{ backgroundColor: '#ffffff', border: '1px solid #e0e0e0' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 0 && usedTheme[1] === 1 })}
          onClick={() => handleThemeChange("light", 1)}
          style={{ backgroundColor: '#FDF6E3' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 0 && usedTheme[1] === 6 })}
          onClick={() => handleThemeChange("light", 6)}
          style={{ backgroundColor: '#f4f4f6' }}
        />
      </div>
      <div className="theme-row">
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 1 && usedTheme[1] === 0 })}
          onClick={() => handleThemeChange("dark", 0)}
          style={{ backgroundColor: '#1a1428' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 1 && usedTheme[1] === 2 })}
          onClick={() => handleThemeChange("dark", 2)}
          style={{ backgroundColor: '#1a1918' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 1 && usedTheme[1] === 3 })}
          onClick={() => handleThemeChange("dark", 3)}
          style={{ backgroundColor: '#1a2828' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 1 && usedTheme[1] === 4 })}
          onClick={() => handleThemeChange("dark", 4)}
          style={{ backgroundColor: '#313338' }}
        />
        <div
          className={cx(styles.themeBox, { [styles.themeBoxActive]: usedTheme[0] === 1 && usedTheme[1] === 1 })}
          onClick={() => handleThemeChange("dark", 1)}
          style={{ backgroundColor: '#3a3a3c' }}
        />
      </div>
    </div>
  );
}

export default SysTheme;
