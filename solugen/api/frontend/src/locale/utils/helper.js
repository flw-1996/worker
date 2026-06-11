import { assignIn } from "lodash";

/** 获取中文翻译文件 */
export const getZhLang = () => {
  const langFiles = import.meta.glob('../../views/**/zhCN.js', { import: 'default', eager: true });
  // console.log(langFiles);
  const result = handleFileList(langFiles);
  return result;
};

/** 获取英文翻译文件 */
export const getEnLang = () => {
  const langFiles = import.meta.glob('../../views/**/enUS.js', { import: 'default', eager: true });
  // console.log(langFiles)
  const result = handleFileList(langFiles);
  return result;
};

/** 获取繁体翻译文件 */
export const getTwLang = () => {
  const langFiles = import.meta.glob('../../views/**/zhTW.js', { import: 'default', eager: true });
  const result = handleFileList(langFiles);
  return result;
};
/**
 * 处理文件转为对应格式
 * @param files - 文件集
 */
export const handleFileList = (files) => {
  let result = {};

  for (const key in files) {
    const data = files[key];
    result = assignIn({}, result, data);
  }

  return result;
};

