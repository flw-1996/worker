import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import * as dayjs from 'dayjs'
import 'dayjs/locale/zh-cn' // 导入本地化语言
import 'dayjs/locale/en' // 导入本地化语言

// 国际化资源文件，例如英文（en）和中文（zh）
import enUS from "./enUS"
import zhCN from "./zhCN"
import zhTW from "./zhTW"
import { getZhLang, getEnLang,getTwLang } from './utils/helper';
import { assignIn } from 'lodash';

const resources = {
  'en-US': {
    translation: assignIn({}, enUS, getEnLang())
  },
  'zh-CN': {
    translation: assignIn({}, zhCN, getZhLang())
  },
  'zh-TW': {
    translation: assignIn({}, zhTW, getTwLang())
  }
};

i18n.use(initReactI18next) // 使用react-i18next
  .init({
    resources, // 资源文件
    lng: 'en-US', // 默认语言
    fallbackLng: 'en-US', // 后备语言
    interpolation: {
      escapeValue: false, // 是否转义值
    },
  });
dayjs.locale('en')

export default i18n;