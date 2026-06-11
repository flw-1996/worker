import { DATE_FORMAT } from "@/utils/constants"
import dayjs from 'dayjs';

/**
 * @description isDayjs必须使用dayjs.isDayjs形式，否则打包会失败
 */

/**
 * dayjs类型转字符串类型
 * @param value - dayjs时间类型值
 */
 export function dayjs2String(
  value,
  format = DATE_FORMAT
) {
  if (dayjs.isDayjs(value)) {
    return value.format(format);
  }
  return value;
}

/**
 * 字符串类型转dayjs类型
 * @param value - 字符串
 */
export function string2Dayjs(value) {
  if (dayjs.isDayjs(value)) {
    return value;
  }
  return dayjs(value);
}

/**
 * dayjs数组类型转字符串类型
 * @param value - dayjs时间类型值
 */
export function dayjsRang2StringRang(
  value,
  format = DATE_FORMAT
) {
  if (!value) return undefined;

  if (
    value?.length > 1 &&
    dayjs.isDayjs(value?.[0]) &&
    dayjs.isDayjs(value?.[1])
  ) {
    return [
      value[0].format(format),
      value[1].format(format)
    ];
  }
  return value;
}

/**
 * 字符串类型转dayjs类型
 * @param value - 字符串
 */
export function stringRang2DayjsRang(
  value
){
  if (!value) return undefined;

  // 当第一个数据都不为Dayjs
  if (
    value?.length > 1 &&
    !dayjs.isDayjs(value?.[0]) &&
    dayjs.isDayjs(value?.[1])
  ) {
    return [dayjs(value[0]), value[1]];
  }

  // 当最后一个数据都不为Dayjs
  if (
    value?.length > 1 &&
    dayjs.isDayjs(value?.[0]) &&
    !dayjs.isDayjs(value?.[1])
  ) {
    return [value[0], dayjs(value[1])];
  }

  // 当两个数据都不为Dayjs
  if (
    value?.length > 1 &&
    !dayjs.isDayjs(value?.[0]) &&
    !dayjs.isDayjs(value?.[1])
  ) {
    return [dayjs(value[0]), dayjs(value[1])];
  }
  return value;
}

/**
 * 获取列表中改键值数据
 * @param list - 列表值
 * @param key - 键值
 */
function getListKeyParam(list, key) {
  for (let i = 0; i < list.length; i++) {
    if (list[i].name === key) {
      return (list[i].componentProps)?.format
              || DATE_FORMAT;
    }
  }

  return DATE_FORMAT;
}

/**
 * 将Dayjs转为字符串
 * @param obj - 检测对象
 * @param list - 列表值
 */
export function filterDayjs(obj, list){
  for (const key in obj) {
    // 判断是否是时间区间
    if (
      (obj[key])?.length === 2 &&
      dayjs.isDayjs((obj[key])[0]) &&
      dayjs.isDayjs((obj[key])[1]) 
    ) {
      const format = getListKeyParam(list, key);
      obj[key] = dayjsRang2StringRang(
        obj[key],
        format
      );
    }

    // 如果是Dayjs类型则转换成字符串
    if (obj?.[key] && dayjs.isDayjs(obj[key])) {
      const format = getListKeyParam(list, key);
      obj[key] = dayjs2String(obj[key], format);
    }
  }

  return obj;
}
