import dayjs from "dayjs";
import { assignIn, cloneDeep, sortBy, trim } from "lodash";

/**
 * 判断空数组，空对象，null，undefined，0，"null"，"undefined"，"[]","{}", "0" 的方法
 * @param {*} value 
 * @returns 
 */
export const isEmpty = (value) => {
  // console.log(value)
  // if (typeof value === "boolean") return value;
  if (value === null || value === undefined) return true; // 判断 null 和 undefined
  if (value === 0) return true; // 判断 0
  if (value instanceof File) return false; // 判断 File 对象，返回 false
  if (typeof value === 'string') {
    if (value.trim() === '' || value === 'null' || value === 'undefined' || value === '[]' || value === '{}' || value === "0") {
      return true; // 判断空字符串、"null"、"undefined"、"[]" 、 "{}" 、 "0"
    }
  }
  if (Array.isArray(value) && value.length === 0) return true; // 判断空数组
  if (typeof value === 'object' && Object.keys(value).length === 0) return true; // 判断空对象
  return false; // 其他情况返回 false
};

/**
 * 首字母大写
 * @param str - 传入英文字符串
 */
export function firstCapitalize(str) {
  if (!str || typeof str !== 'string') return '';
  return str.substring(0, 1).toUpperCase() + str.substring(1).toLowerCase();
}

/**
 * 金额格式化3000->3,000
 * @param amount - 金额
 */
export function amountFormatter(amount) {
  return `${amount}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * 生成随机数
 * @param min - 最小值
 * @param max - 最大值
 */
export function randomNum(min, max) {
  const num = Math.floor(Math.random() * (min - max) + max);
  return num;
}

/**
 * 值转化为label
 * @param value - 值
 * @param arr - 常量值
 */
export function valueToLabel(value, arr) {
  for (let i = 0; i < arr?.length; i++) {
    if (arr[i].value === value) {
      return arr[i].label;
    }
  }

  return '';
}

/**
 * 获取url中参数某个值
 * @param search - url参数
 * @param key - 搜索值
 */
export function getUrlParam(search, key) {
  if (!search || !key) return '';
  // 去除首个字符串问号
  if (search?.[0] === '?') search = search.substring(1, search.length);

  const arr = search.split('&'); // 分割数组
  const pairArr = [];

  for (let i = 0; i < arr.length; i++) {
    const value = arr[i]?.split('=');
    if (value?.length === 2) {
      pairArr.push([value[0], value[1]]);
    }
  }

  for (let i = 0; i < pairArr.length; i++) {
    if (pairArr[i][0] === key) {
      return pairArr[i][1];
    }
  }

  return '';
}

/**
 * 过滤空数据
 * @param obj - 传入对象
 */
export function filterEmptyValue(obj) {
  const res = {};

  for (let key in obj) {
    // 去除key中多余的空格
    key = key.trim();

    // undefined过滤
    if (obj[key] === undefined) continue;

    // null过滤
    if (obj[key] === null) continue;

    // 空数组过滤
    if (
      obj[key]?.constructor === Array &&
      (obj[key]).length === 0
    ) continue;

    // 空字符串过滤
    if (
      obj[key]?.constructor === String &&
      (obj[key]).length === 0
    ) continue;

    // 空对象过滤
    if (
      obj[key]?.constructor === Object &&
      Object.keys(obj[key]).length === 0
    ) continue;

    // 去除字符串多余空格
    if (obj[key]?.constructor === String) {
      res[key] = (obj[key]).trim();
    } else {
      res[key] = obj[key];
    }
  }

  return res;
}

/**
 * 递归数据
 * @param data - 数据源
 */
export function recursiveData(data, callback) {
  if (data.length === 0) return [];
  const res = [];

  for (let i = 0; i < data.length; i++) {
    const element = data[i];
    const filterData = callback(element);
    const children = element.children ? recursiveData(element.children, callback) : undefined;
    res.push({ ...filterData, children });
  }

  return res;
}

/**
 * 设置标题
 * @param t - 国际化
 * @param title - 标题
 */
export function setTitle(t, title) {
  const value = `${title ? title + '-' : ''}${TITLE_SUFFIX(t)}`;
  document.title = value;
}

/**
 * 节流函数
 * @param {*} fn 传入方法
 * @param {*} delay 定时
 * @returns 
 */
export function throttle(fn, delay) {
  let timer = null;
  return function () {
    let context = this;
    let args = arguments;
    if (!timer) {
      timer = setTimeout(function () {
        fn.apply(context, args);
        timer = null;
      }, delay);
    }
  };
}

/**
* 数组对象扁平化
* @param {*} arr 嵌套数组
* const nestedArray = [
  { name: 'item1', children: [
      { name: 'subitem1-1', children: [] },
      { name: 'subitem1-2', children: [] }
  ] },
  { name: 'item3', children: [] }
  ];
* @returns 
*/
export function flattenChildren(arr, parentPath = '') {
  let result = [];
  arr.forEach(item => {
    item['mixinPath'] = parentPath + item.path;
    result.push(item);
    if (Array.isArray(item.children)) {
      result = result.concat(flattenChildren(item.children, item.path));
    }
  });
  return result;
}

/**
 * 格式化树形数据（符合树形数据结构）
 * @param {*} data 
 */
export function getTreeData(data, key) {
  return sortBy(data, key, function (i) {
    i.key = i.id;
    if (i.children && i.children.length > 0) {
      i.children = getTreeData(i.children, key)
    }
    return key ? i[key] : i;
  });
}

/**
 * 根据指定key排序
 * @param {*} data 
 * @param {*} key 
 */
export function getSortData(data, key) {
  return sortBy(data, key, function (i) {
    if (i.children && i.children.length > 0) {
      i.children = getSortData(i.children, key)
    }
    return i[key];
  });
}

/**
 * 双循环数组合并
 * @param {*} arr1 
 * @param {*} arr2 
 * @returns 
 */
export function filterMerge(arr1, arr2) {
  if (arr1.length <= 0 && arr2.length <= 0) { return [] }
  for (let i = 0; i < arr1.length; i++) {
    for (let j = 0; j < arr2.length; j++) {
      if (arr2[j].i == arr1[i].i || arr2[j].i?.includes(arr1[i].id)) {
        arr1[i] = assignIn({}, arr1[i], arr2[j])
      }
    }
  }
  return arr1
}

/**
 * 数组对象去重
 * @param {*} arr 
 * @param {*} attr 
 */
export function unique(arr, attr = 'id') {
  for (let i = 0; i < arr.length; i++) {
    for (let j = i + 1; j < arr.length; j++) {
      if (arr[i][attr] == arr[j][attr]) {
        arr.splice(j, 1)
        j--
      }
    }
  }
}


/**
 * 取出路径中的文件名和完整路径
 * @param {*} filePaths 字符串\数组字符串 文件路径(单个或多个都可以)
 * @returns 输出: [{ name: "1729758435893.py", fullPath: "/path/to/1729758435893.py" }, ...]
 */
export function extractFileNames(filePath) {
  // 检查输入类型并处理
  let filePaths;
  if (!isEmpty(filePath) && Array.isArray(filePath)) {
    filePaths = filePath; // 如果是数组，直接使用
  } else if (!isEmpty(filePath) && typeof filePath === 'string') {
    filePaths = filePath.includes(',') ? filePath.split(',') : [filePath]; // 处理字符串
  } else {
    return []; // 如果不是字符串或数组，返回空数组
  }

  // 提取文件名和完整路径
  const fileNames = filePaths.map(path => {
    const fileName = path.substring(path.lastIndexOf('/') + 1);
    return { name: fileName, fullPath: path }; // 返回文件名和完整路径
  });
  return fileNames;
}

/**
 * 提取文件名
 * @param {*} filePath 文件路径
 */
export function extractFileName(filePath) {
  return filePath ? filePath.substring(filePath.lastIndexOf('/') + 1) : "";
}


/**
 * 数据判断类型
 * @param {*} value 值
 * @param {*} type 类型
 * @returns 
 */
export function isType(value, type) {
  switch (type) {
    case 'object':
      return value !== null && typeof value === 'object' && !Array.isArray(value);
    case 'array':
      return Array.isArray(value);
    case 'number':
      return typeof value === 'number' && !isNaN(value);
    case 'string':
      return typeof value === 'string';
    case 'date':
      return (value instanceof Date && !isNaN(value)) ||
        (typeof value === 'string' && !isNaN(Date.parse(value))) ||
        (Array.isArray(value) && value.every(v => v instanceof Date || !isNaN(Date.parse(v))));
    case 'time':
      // 判断时间字符串格式，例如 "HH:mm:ss"
      return typeof value === 'string' && /^\d{2}:\d{2}:\d{2}$/.test(value);
    case 'file':
      return value instanceof File; // 判断是否为 File 对象
    default:
      return false;
  }
}

/**
 * 对象转字符串
 * @param {*} obj 
 */
export function convertToString(obj, flag = true) {
  const params = cloneDeep(obj) || {};
  for (let it in params) {
    if (isType(params[it], "array")) {
      // 处理数组
      params[it] = params[it].map(item => {
        if (dayjs(item).isValid()) {
          return dayjs(item).valueOf()
        } else {
          return item
        }
      });
      params[it] = params[it].join(','); // 将数组转换为字符串并去掉方括号
    } else if (dayjs(params[it]).isValid()) {
      params[it] = dayjs(params[it]).valueOf(); // 将日期对象转换为时间戳
    } else if (isType(params[it], "object")) {
      params[it] = JSON.stringify(params[it]); // 将对象转换为字符串
    }
  }
  return flag ? JSON.stringify(params) : params; // 返回转换后的参数
}

