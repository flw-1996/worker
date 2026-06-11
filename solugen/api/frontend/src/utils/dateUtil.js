import { DateTime } from 'luxon';
/**
 * 格式化时间戳（数字/字符串）为可读的日期格式
 *
 * @param {*} timestamp,1559455122319
 * @returns "2019-06-02 12:00:00"
 */
export function timestamp2Date(timestamp) {
  if (!timestamp) {
    return ''
  }
  var date = new Date(timestamp)
  var Y = date.getFullYear()
  var M =
    date.getMonth() + 1 < 10 ? '0' + (date.getMonth() + 1) : date.getMonth() + 1
  var D = date.getDate() < 10 ? '0' + date.getDate() : date.getDate()
  var h = date.getHours() < 10 ? '0' + date.getHours() : date.getHours()
  var m = date.getMinutes() < 10 ? '0' + date.getMinutes() : date.getMinutes()
  var s = date.getSeconds() < 10 ? '0' + date.getSeconds() : date.getSeconds()
  return Y + '-' + M + '-' + D + ' ' + h + ':' + m + ':' + s
}
/**
* 格式化时间戳（数字/字符串）为可读的日期格式
*
* @param {*} timestamp,1559455122319
* @returns "2019-06-02 12:00"
*/
export function timestamp2Date2(timestamp) {
  if (!timestamp) {
    return ''
  }
  var date = new Date(timestamp)
  var Y = date.getFullYear()
  var M =
    date.getMonth() + 1 < 10 ? '0' + (date.getMonth() + 1) : date.getMonth() + 1
  var D = date.getDate() < 10 ? '0' + date.getDate() : date.getDate()
  var h = date.getHours() < 10 ? '0' + date.getHours() : date.getHours()
  var m = date.getMinutes() < 10 ? '0' + date.getMinutes() : date.getMinutes()
  return Y + '-' + M + '-' + D + ' ' + h + ':' + m
}

/**
* 格式化时间戳（数字/字符串）为可读的时间格式，忽略日期
*
* @param {*} timestamp,1559455122319
* @returns "12:00"
*/
export function timestamp2Time(timestamp) {
  if (!timestamp) {
    return ''
  }
  var date = new Date(timestamp)
  var h = date.getHours() < 10 ? '0' + date.getHours() : date.getHours()
  var m = date.getMinutes() < 10 ? '0' + date.getMinutes() : date.getMinutes()
  return h + ':' + m
}

/**
* 格式化时间戳（数字/字符串）为可读的日期格式
*
* @param {*} timestamp,1559455122319
* @returns "2019-06-02"
*/
export function timestamp2Dateonly(timestamp) {
  if (!timestamp) {
    return ''
  }
  var date = new Date(timestamp)
  var Y = date.getFullYear()
  var M =
    date.getMonth() + 1 < 10 ? '0' + (date.getMonth() + 1) : date.getMonth() + 1
  var D = date.getDate() < 10 ? '0' + date.getDate() : date.getDate()
  return Y + '-' + M + '-' + D
}

/**
* 格式化时间戳（数字/字符串）为可读的日期格式
*
* @param {*} timestamp,1559455122319
* @returns "20190602"
*/
export function timestamp2Dateonly2(timestamp) {
  if (!timestamp) {
    return ''
  }
  var date = new Date(timestamp)
  var Y = date.getFullYear()
  var M =
    date.getMonth() + 1 < 10 ? '0' + (date.getMonth() + 1) : date.getMonth() + 1
  var D = date.getDate() < 10 ? '0' + date.getDate() : date.getDate()
  return Y + M + D
}

/**
* 把Date对象或者是格式化的时间字符串的时间转化为时间戳
* @param {Date} date Date / "2019-06-02 12:00:00"
* @returns 1559455122319
*/
export function date2Timestamp(date) {
  if (date instanceof Date) return date.getTime()
  return new Date(date).getTime()
}

/**
* 获取当前时间
* @returns Date
*/
export function getCurrentDate() {
  return new Date()
}


/**
* 时间格式转换
* @param {Date} date /*2019-07-23T23:46:15.000+0000
* @returns 2019-7-24 7:46:15
*/
export function formatDateTime(date) {
  var d = new Date(date);
  var times = d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate() + ' ' + d.getHours() + ':' + d.getMinutes() + ':' + d.getSeconds();
  return times
}

/**
 * 将UTC时间格式的字符串转换为本地时间格式，并返回一个包含格式化时间的React元素
 * @param {string} value - UTC时间格式的字符串，例如"2023-09-28T12:00:00Z"
 * @returns {React.Element} 返回一个span元素，包含格式为"yyyy-MM-dd HH:mm:ss"的本地时间字符串
 */
export const toFormatTime = (value, pattern = "yyyy-MM-dd HH:mm:ss") => {

  const YMD_HYPHEN = "yyyy-MM-dd"
  const MDHMS_HYPHEN = "yyyy-MM-dd HH:mm:ss"
  const YMD_SPRIT = "yyyy/MM/dd"
  const YMDHMS_SPRIT = "yyyy/MM/dd HH:mm:ss"
  const YMDHM_SPRIT = "yy/MM/dd HH:mm"


  let date = ''
  if (value) {
    date = new Date(value);
  } else {
    return date
  }

  let y = date.getFullYear();
  let MM = date.getMonth() + 1;
  MM = MM < 10 ? ('0' + MM) : MM;
  let d = date.getDate();
  d = d < 10 ? ('0' + d) : d;
  let h = date.getHours();
  h = h < 10 ? ('0' + h) : h;
  let m = date.getMinutes();
  m = m < 10 ? ('0' + m) : m;
  let s = date.getSeconds();
  s = s < 10 ? ('0' + s) : s;
  switch (pattern) {
    case YMD_HYPHEN:
      return y + '-' + MM + '-' + d;
    case MDHMS_HYPHEN:
      return y + '-' + MM + '-' + d + ' ' + h + ':' + m + ':' + s;
    case YMD_SPRIT:
      return y + '/' + MM + '/' + d;
    case YMDHMS_SPRIT:
      return y + '/' + MM + '/' + d + ' ' + h + ':' + m + ':' + s;
    case "yyyyMMddHHmmss":
      return "" + y + MM + d + h + m + s;
    case "yyyyMMdd_HHmm":
      return "" + y + MM + d + '_' + h + m;
    case YMDHM_SPRIT:
      return "" + y + '/' + MM + '/' + d + ' ' + h + ':' + m;
    case "yyyy-MM-dd HH:mm":
      return y + '-' + MM + '-' + d + ' ' + h + ':' + m;
    default:
      return date
  }
};

/**
* 根据传入的数据获取距离当前时间的时间节点
* @param {Date} date /*10
* @returns
*/
export function PreviousTime(distance) {
  var now = new Date;
  now.setMinutes(now.getMinutes() - distance);
  return now;
}

/**
* 根据传入的数据获取距离当前时间的时间节点
* @param {Date} date /*10
* @returns
*/
export function PreviousTime2(distance) {
  var now = new Date;

  var an = date2Timestamp(now);
  var jk = date2Timestamp(now.setMinutes(now.getMinutes() - distance))
  var data = an - jk
  return data;
}

/**
* 判断两个Date相差几天
* @param {Date} date
* @returns
*/
export function betweenDays(end, start) {
  var dateA = new Date(end);
  var dateB = new Date(start);
  dateB.setHours(0, 0, 0, 0);
  var ends = dateA.getTime()
  var s = dateB.getTime()
  var c = ends - s;
  if (c !== 0) {
    ends = ends + 1
  }

  return parseInt((ends - s) / 1000 / 60 / 60 / 24);

}

/**
* 判断两个Date是不是同一天
* @param {Date} date
* @returns
*/
export function isSameDay(timeStampA, timeStampB) {
  var dateA = new Date(timeStampA);
  var dateB = new Date(timeStampB);
  return (dateA.setHours(0, 0, 0, 0) == dateB.setHours(0, 0, 0, 0));
}

// 最近多少刻钟
export function PreviousLastTime(min) {
  let now = new Date;
  if (parseInt(min) > 0) now.setMinutes(min * parseInt((now.getMinutes()) / min));
  now.setSeconds(0);
  now.setMilliseconds(0);

  return now;
}

/**
 * 获取当前月份有多少天
 * @returns 
 */
export function getDays() {
  let year = new Date().getFullYear()
  let month = new Date().getMonth(0) + 1;
  let days = 0;
  //当月份为二月时，根据闰年还是非闰年判断天数
  if (month == 2) {
    days = year % 4 === 0 ? 29 : 28;
  }
  else if (month == 1 || month == 3 || month == 5 || month == 7 || month == 8 || month == 10 || month == 12) {
    //月份为：1,3,5,7,8,10,12 时，为大月.则天数为31；
    days = 31;
  }
  else {
    //其他月份，天数为：30.
    days = 30;
  }
  return days;
}

export function getDayList() {
  let days = getDays();
  let dayArr = [];
  for (let int = 1; int <= days; int++) {
    dayArr[int - 1] = { "id": int, "value": int, "label": int, "name": int };
  }
  return dayArr;
}
