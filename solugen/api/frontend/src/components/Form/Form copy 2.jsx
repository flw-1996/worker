import dayjs from "dayjs";
import React, {
  useState,
  useCallback,
  useEffect,
  useImperativeHandle,
  forwardRef,
  useMemo
} from "react";
import "./Select.less";
import { TIME_FORMAT, DATE_FORMAT, DATE_TIME_FORMAT } from "@/utils/constants";
import classNames from "classnames";
import {
  MenuItem,
  Select,
  Input,
  TextArea,
  withValidation,
  RadioButton,
} from "@dsi/react-eds";
import { cloneDeep, isEqual } from "lodash";

const MemoizedFormItem = React.memo(({ children, isShow, dependsOn, formData }) => {
  const shouldShow = useMemo(() => {
    return typeof dependsOn === "function" ? dependsOn(formData) : isShow;
  }, [dependsOn, formData, isShow]);
  console.log(shouldShow)

  if (!shouldShow) return null;
  return children;
}, (prevProps, nextProps) => {
  return isEqual(prevProps.formData, nextProps.formData) &&
         prevProps.isShow === nextProps.isShow &&
         prevProps.dependsOn === nextProps.dependsOn;
});

export const EInput = React.memo(withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, invalid, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <Input id={name} name={name} {...props} style={{ width: "100%", maxWidth: "100%" }} />
      </div>
    </MemoizedFormItem>
  )
));

export const ESelect = React.memo(withValidation(
  ({ label, name, options, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <Select id={name} name={name} {...props} className="basic-select" />
      </div>
    </MemoizedFormItem>
  )
));

export const ETextarea = React.memo(withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <TextArea id={name} name={name} {...props} style={{ width: "100%", maxWidth: "100%" }} />
      </div>
    </MemoizedFormItem>
  )
));

export const ERadio = React.memo(withValidation(
  ({ label, name, options, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        {options.map((option) => (
          <RadioButton key={option.value} id={option.value} value={option.value} name={name} {...props}>
            {option.name}
          </RadioButton>
        ))}
      </div>
    </MemoizedFormItem>
  )
));

export const ETreeSelect = React.memo(withValidation(
  ({ label, name, options, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      {/* TreeSelect的实现 */}
    </MemoizedFormItem>
  )
));

export const ETimePicker = React.memo(withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <input type="time" id={name} name={name} {...props} style={{ margin: 0, padding: "4px 7px 3px" }} />
      </div>
    </MemoizedFormItem>
  )
));

export const EDatePicker = React.memo(withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <input type="date" id={name} name={name} {...props} />
      </div>
    </MemoizedFormItem>
  )
));

export const EDateTimePicker = React.memo(withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <MemoizedFormItem isShow={isShow} dependsOn={dependsOn} formData={formData}>
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">{label}</label>
        <input type="datetime-local" id={name} name={name} {...props} />
      </div>
    </MemoizedFormItem>
  )
));

const Form = forwardRef(
  ({ initialValues, onSubmit, validationRules, children, onReset, className }, ref) => {
    const initValues = cloneDeep(initialValues);
    const [formData, setFormData] = useState(initialValues || {});
    const [errors, setErrors] = useState({});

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
      let isValid = true;
      Object.keys(formData).forEach((name) => {
        const fieldErrors = validateField(name, formData[name]);
        if (fieldErrors) {
          newErrors[name] = fieldErrors;
          isValid = false;
        }
      });
      setErrors(newErrors);
      return { isValid, errors: newErrors };
    }, [formData, validateField]);

    const handleChange = useCallback(
      (e) => {
        const { name, value, type } = e.target;
        let formattedValue = value;

        if (type === "date") {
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

    const resetFields = useCallback(() => {
      setFormData(initValues || {});
      setErrors({});
      if (onReset) {
        onReset();
      }
    }, [onReset, initValues]);

    useImperativeHandle(ref, () => ({
      getFieldsValue: () => formData,
      resetFields: () => {
        resetFields();
        validateFields();
      },
      validateFields: validateFields,
    }));

    const memoizedChildren = useMemo(() => {
      return React.Children.map(children, (child) => {
        if (
          React.isValidElement(child) &&
          (child.type === EInput ||
            child.type === ESelect ||
            child.type === ETextarea ||
            child.type === ERadio ||
            child.type === ETreeSelect ||
            child.type === ETimePicker ||
            child.type === EDatePicker ||
            child.type === EDateTimePicker)
        ) {
          const fieldName = child.props.name;
          const options = {
            value: formData[fieldName] || "",
            onChange: (e) => {
              let value = e && e.target ? e.target.value : e;
              handleChange({
                target: {
                  value,
                  name: fieldName,
                  type: "change",
                },
              });
            },
            "aria-invalid": errors[fieldName] ? "true" : "false",
            validationMsg: errors[fieldName],
            error: errors[fieldName],
            formData: formData,
            invalid: !!errors[fieldName],
          };

          return (
            <div className={child.props.span}>
              {React.cloneElement(child, options)}
            </div>
          );
        }
        return child;
      });
    }, [children, formData, handleChange, errors]);

    return (
      <form noValidate className={className}>
        {memoizedChildren}
      </form>
    );
  }
);

export default Form;