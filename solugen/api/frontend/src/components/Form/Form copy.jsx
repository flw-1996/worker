import dayjs from "dayjs";
import React, {
  useState,
  useCallback,
  useEffect,
  useImperativeHandle,
  forwardRef,
} from "react";
import "./Select.less";
import { TIME_FORMAT, DATE_FORMAT, DATE_TIME_FORMAT } from "@/utils/constants";
import classNames from "classnames";
import { withValidation } from "@dsi/react-eds";

// 修改FormItem组件,添加dependsOn逻辑
const FormItem = ({ isShow = true, dependsOn, formData, children }) => {
  const shouldShow =
    typeof dependsOn === "function" ? dependsOn(formData) : isShow;
  if (!shouldShow) return null;
  return children;
};
// 修改各个表单控件组件,添加dependsOn属性
export const Input = ({
  label,
  name,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <input
        id={name}
        name={name}
        {...props}
        style={{ width: "100%", maxWidth: "100%" }}
      />
    </div>
  </FormItem>
);

export const Select = ({
  label,
  name,
  options,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <select id={name} name={name} {...props} className="select">
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>
    </div>
  </FormItem>
);

export const ETextarea = ({
  label,
  name,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <textarea
        id={name}
        name={name}
        {...props}
        style={{ width: "100%", maxWidth: "100%" }}
      />
    </div>
  </FormItem>
);

export const Radio = ({
  label,
  name,
  options,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label>{label}</label>
      {options.map((option) => (
        <div key={option.value} className="radio-option">
          <input
            type="radio"
            id={`${name}-${option.value}`}
            name={name}
            value={option.value}
            {...props}
          />
          <label htmlFor={`${name}-${option.value}`}>{option.label}</label>
        </div>
      ))}
    </div>
  </FormItem>
);

export const TreeSelect = ({
  label,
  name,
  options,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    {/* TreeSelect的实现 */}
  </FormItem>
);

export const TimePicker = ({
  label,
  name,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <input
        type="time"
        id={name}
        name={name}
        {...props}
        style={{ margin: 0, padding: "4px 7px 3px" }}
      />
    </div>
  </FormItem>
);

export const DatePicker = ({
  label,
  name,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <input type="date" id={name} name={name} {...props} />
    </div>
  </FormItem>
);

export const DateTimePicker = ({
  label,
  name,
  isShow = true,
  dependsOn,
  formData,
  span,
  ...props
}) => (
  <FormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
    <div className={classNames("form-group", span)}>
      <label htmlFor={name}>{label}</label>
      <input type="datetime-local" id={name} name={name} {...props} />
    </div>
  </FormItem>
);
// 表单组件
const Form = forwardRef(
  (
    { initialValues, onSubmit, validationRules, children, onReset, className },
    ref
  ) => {
    const [formData, setFormData] = useState(initialValues || {});
    const [errors, setErrors] = useState({});

    // 用于表单回显
    useEffect(() => {
      setFormData(initialValues || {});
    }, [initialValues]);

    const validateField = useCallback(
      (name, value) => {
        if (validationRules && validationRules[name]) {
          const fieldErrors = validationRules[name]
            .map((rule) => rule(value, formData))
            .filter((error) => error);
          return fieldErrors.length ? fieldErrors : null;
        }
        return null;
      },
      [formData, validationRules]
    );

    const validateFields = useCallback(() => {
      const newErrors = {};
      Object.keys(formData).forEach((name) => {
        const fieldErrors = validateField(name, formData[name]);
        if (fieldErrors) {
          newErrors[name] = fieldErrors;
        }
      });
      setErrors(newErrors);
      return newErrors;
    }, [formData, validateField]);

    const handleChange = useCallback(
      (e) => {
        const { name, value, type } = e.target;
        let formattedValue = value;

        // 对日期和时间类型的输入进行特殊处理
        if (type === "time") {
          // console.log(value,dayjs(value).format(TIME_FORMAT))
          // formattedValue = dayjs(value).format(TIME_FORMAT);
        } else if (type === "date") {
          formattedValue = dayjs(value).format(DATE_FORMAT);
        } else if (type === "datetime-local") {
          formattedValue = dayjs(value).format(DATE_TIME_FORMAT);
        }

        setFormData((prevData) => ({
          ...prevData,
          [name]: formattedValue,
        }));

        const fieldErrors = validateField(name, formattedValue);
        setErrors((prevErrors) => ({
          ...prevErrors,
          [name]: fieldErrors,
        }));
      },
      [validateField]
    );

    const handleSubmit = useCallback(
      (e) => {
        e.preventDefault();

        // 验证所有字段
        const newErrors = {};
        Object.keys(formData).forEach((name) => {
          const fieldErrors = validateField(name, formData[name]);
          if (fieldErrors) {
            newErrors[name] = fieldErrors;
          }
        });

        setErrors(newErrors);

        // 如果没有错误,则提交表单
        if (Object.keys(newErrors).length === 0) {
          onSubmit(formData);
        }
      },
      [formData, onSubmit, validateField]
    );

    // 表单重置功能
    const resetFields = useCallback(() => {
      setFormData({});
      setErrors({});
      if (onReset) {
        onReset();
      }
    }, [initialValues, onReset]);

    // 抛出表单数据和重置方法
    useImperativeHandle(ref, () => ({
      getFieldsValue: () => formData,
      resetFields: resetFields,
      validateFields: () => {
        const newErrors = validateFields();
        return {
          isValid: Object.keys(newErrors).length === 0,
          errors: newErrors,
        };
      },
    }));

    const renderChildren = useCallback(() => {
      return React.Children.map(children, (child) => {
        if (
          React.isValidElement(child) &&
          (child.type === Input ||
            child.type === Select ||
            child.type === ETextarea ||
            child.type === Radio ||
            child.type === TreeSelect ||
            child.type === TimePicker ||
            child.type === DatePicker ||
            child.type === DateTimePicker)
        ) {
          return React.cloneElement(child, {
            value: formData[child.props.name] || "",
            onChange: handleChange,
            "aria-invalid": errors[child.props.name] ? "true" : "false",
            error: errors[child.props.name],
            formData: formData, // 传递整个formData给子组件
          });
        }
        return child;
      });
    }, [children, formData, handleChange, errors]);

    return (
      <form onSubmit={handleSubmit} noValidate className={className}>
        {renderChildren()}
      </form>
    );
  }
);

export default Form;
