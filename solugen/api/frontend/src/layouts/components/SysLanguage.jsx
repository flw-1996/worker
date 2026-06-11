import React, { useEffect, useState, useMemo } from "react";
import { useTranslation } from "react-i18next";
import { useDispatch } from "react-redux";

import { LANGUAGE } from "@/utils/config";
import { getStorage, setStorage } from '@/utils/storage';
import { useCommonStore } from "#/useCommonStore";
import { setLanguage } from "@/stores/public";
import { theme } from "antd";
const { useToken } = theme;
import { useStyles } from "@/layouts/components/style.jsx";

function SysLanguage() {
  const { t, i18n } = useTranslation();
  const dispatch = useDispatch();
  const { language } = useCommonStore();
  const [currentLanguage, setCurrentLanguage ] = useState("en-US");
  const token_theme = useToken();
  const { styles, cx } = useStyles(token_theme);

  useEffect(() => {
    const lang = getStorage(LANGUAGE);
    if (!lang) {
      setStorage(LANGUAGE, language);
      i18n.changeLanguage(language);
      dispatch(setLanguage(language));
      setCurrentLanguage(language)
    } else if (language !== lang) {
      i18n.changeLanguage(lang);
      dispatch(setLanguage(lang));
      setCurrentLanguage(lang)
    }else{
      setCurrentLanguage(lang)
    }
  }, []);

  // 下拉菜单内容
  const langOptions = [
    { value: "zh-TW", label: '中文繁體' },
    { value: "zh-CN", label: '中文简体' },
    { value: "en-US", label: 'English' },
  ];


  /** 点击方块更换语言 */
  const handleLanguageChange = (value) => {
    i18n.changeLanguage(value);
    dispatch(setLanguage(value));
    setStorage(LANGUAGE, value);
    setCurrentLanguage(value);
  };


  return (
    <div className={styles.sysLanguage}>
      <div className="language-label">{t("switchLang")}</div>
      <div className="language-switch">
        {langOptions.map((option) => (
          <div
            key={option.value}
            className={cx(styles.languageBox, { [styles.languageBoxActive]: currentLanguage === option.value })}
            onClick={() => handleLanguageChange(option.value)}
            title={option.label}
          >
            {option.value === 'zh-CN' ? '简' : option.value === 'zh-TW' ? '繁' : 'EN'}
          </div>
        ))}
      </div>
    </div>
  );
}

export default SysLanguage;
