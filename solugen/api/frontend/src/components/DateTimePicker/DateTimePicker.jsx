import { Datepicker, TimePicker } from "@dsi/react-eds";

import React, {
  forwardRef,
  useImperativeHandle,
  useCallback,
  useState,
  useEffect,
} from "react";
import "./DateTimePicker.less";
import dayjs from "dayjs"; // 引入 dayjs
import { DatePicker } from "antd";
import { isEmpty } from "lodash";
const { RangePicker } = DatePicker;

/**
 * 日期时间选择器组件
 * @param {string} value - 当前选择的日期时间，默认格式为 "yyyy-MM-dd HH:mm"
 * @param {string} format - 默认格式为 "yyyy-MM-dd HH:mm", 通过 dayjs 格式化
 * @param {function} onChange - 当日期时间变化时的回调函数
 */

const DateTimePicker = forwardRef((props, ref) => {
  const { value, type, onChange } = props;
  const [dateTime, setDateTime] = useState(value);

  const onChangeFn = useCallback((date, dateString) => {
    setDateTime(date);
    onChange && onChange({ target: { value: date } });
  });

  useImperativeHandle(ref, () => ({
    dateTime,
  }));
  return (
    <>
      {type === "RangePicker" ? (
        <RangePicker className="datepicker" {...props} defaultValue={dateTime} onChange={onChangeFn} />
      ) : (
        <DatePicker className="datepicker" {...props} defaultValue={dateTime} onChange={onChangeFn} />
      )}
    </>
  );
});

export default DateTimePicker;
