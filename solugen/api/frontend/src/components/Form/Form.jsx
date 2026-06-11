import dayjs from "dayjs";
import React, {
  useState,
  useCallback,
  useEffect,
  useImperativeHandle,
  forwardRef,
  useMemo,
} from "react";
import "./Form.less";
import { TIME_FORMAT, DATE_FORMAT, DATE_TIME_FORMAT } from "@/utils/constants";
import classNames from "classnames";
import {
  MenuItem,
  Select,
  Input,
  TextArea,
  withValidation,
  RadioButton,
  Checkbox,
  Switch,
  FileUploadPlaceholder
} from "@dsi/react-eds";
import WangEditor from "../WangEditor/WangEditor";
import { cloneDeep, uniqueId } from "lodash";

import { Controlled as CodeMirror } from "react-codemirror2";
import { loadPyodide } from "pyodide";

export const EInput = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <Input id={name} name={name} {...props} />
    </div>
  )
);

export const ESingleSelect = withValidation(
  ({
    label,
    name,
    options,
    isShow = true,
    dependsOn,
    formData,
    span,
    children,
    onChange,
    ...props
  }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name}>{label}</label>
      <select
        id={name}
        name={name}
        {...props}
        className="basic-single-select"
        onChange={(e) => {
          if (onChange) {
            onChange(e);
          }
        }}
      >
        <option value=""></option>
        {children.map((option) => (
          <option key={option.value} value={option.value}>
            {option.name}
          </option>
        ))}
      </select>
    </div>
  )
);

export const ESelect = withValidation(
  ({
    label,
    name,
    options,
    isShow = true,
    dependsOn,
    formData,
    span,
    type = "input-single",
    ...props
  }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <Select
        id={name}
        name={name}
        type={type}
        {...props}
        className="basic-select"
      />
    </div>
  )
);

export const ETextarea = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <TextArea id={name} name={name} {...props} />
    </div>
  )
);

export const ERadio = withValidation(
  ({
    label,
    name,
    options,
    isShow = true,
    dependsOn,
    formData,
    span,
    ...props
  }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>

      {options.map((option) => (
        <RadioButton
          id={option.value}
          value={option.value}
          name={name}
          defaultChecked={option.value === formData[name]}
          {...props}
        >
          {option.name}
        </RadioButton>
      ))}
    </div>
  )
);

export const ETreeSelect = withValidation(
  ({
    label,
    name,
    options,
    isShow = true,
    dependsOn,
    formData,
    span,
    ...props
  }) => <div>{/* TreeSelect的实现 */}</div>
);

export const ETimePicker = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <input
        type="time"
        id={name}
        name={name}
        {...props}
        style={{ margin: 0, padding: "4px 7px 3px" }}
      />
    </div>
  )
);

export const EDatePicker = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <input type="date" id={name} name={name} {...props} />
    </div>
  )
);

export const EDateTimePicker = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <input type="datetime-local" id={name} name={name} {...props} />
    </div>
  )
);

export const EWangEditor = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <WangEditor type="datetime-local" id={name} name={name} {...props} />
    </div>
  )
);

export const ECodeMirror = withValidation(
  ({
    label,
    name,
    isShow = true,
    dependsOn,
    formData,
    span,
    language = "python",
    onChange,
    readOnly = false,
    ...props
  }) => {
    const [pyodide, setPyodide] = useState(null);

    useEffect(() => {
      let isMounted = true; // 用于跟踪组件是否仍然挂载
      async function loadPyodideInstance() {
        if (language === "python") {
          const pyodideInstance = await loadPyodide({
            indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.3/full/",
          });
          if (isMounted) {
            setPyodide(pyodideInstance);
          }
        }
      }
      loadPyodideInstance();
      return () => {
        isMounted = false; // 清理函数，防止内存泄漏
        setPyodide(null); // 清理 pyodide 实例
      };
    }, [language]);

    const lintPython = (text) => {
      if (!pyodide || language !== "python") return [];
      try {
        pyodide.runPython(text);
        return [];
      } catch (err) {
        const lineIndex = err.lineNumber - 1;
        const lines = text.split("\n");
        return [
          {
            from: { line: lineIndex, ch: 0 }, // 更新这里
            to: {
              line: lineIndex,
              ch: lines[lineIndex] ? lines[lineIndex].length : 0, // 更新这里，添加检查
            },
            message: err.message,
            severity: "error",
          },
        ];
      }
    };

    const getLintOption = () => {
      switch (language) {
        case "python":
          return { getAnnotations: lintPython, async: true };
        case "javascript":
        case "json":
        case "css":
        case "html":
          return true;
        default:
          return false;
      }
    };

    const codeMirrorOptions = useMemo(() => ({
      mode: language,
      theme: "material",
      lineNumbers: true,
      viewportMargin: Infinity,
      lint: getLintOption(),
      foldGutter: true, // 启用折叠按钮
      gutters: ["CodeMirror-lint-markers", "CodeMirror-foldgutter"], // 添加折叠标记
      readOnly,
    }), [language, readOnly]);

    const handleBeforeChange = useCallback((editor, data, value) => {
      onChange({
        target: {
          name,
          value,
        },
      });
    }, [name, onChange]);

    return (
      <div className={classNames("form-group")}>
        <label htmlFor={name} className="form-label">
          {label}
        </label>
        <CodeMirror
          className="custom-codemirror"
          value={formData[name] || ""}
          options={codeMirrorOptions} // 使用缓存的选项
          onBeforeChange={handleBeforeChange} // 使用缓存的处理函数
          {...props}
        />
      </div>
    );
  }
);

export const ECheckbox = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <Checkbox id={name} name={name} {...props} />
    </div>
  )
);

export const ESwitch = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <label htmlFor={name} className="form-label">
        {label}
      </label>
      <Switch id={name} name={name} {...props} />
    </div>
  )
);

export const EFileUploadPlaceholder = withValidation(
  ({ label, name, isShow = true, dependsOn, formData, span, ...props }) => (
    <div className={classNames("form-group")}>
      <FileUploadPlaceholder
        id={name}
        name={name}
        {...props}
        className="margin-0"
        onFileSelected={(file) => {
          console.log(file)
          // onChange({
          //   target: {
          //     name,
          //     value: file,
          //   },
          // });
        }}
      />
    </div>
  )
);

const Form = forwardRef(
  (
    {
      initialValues,
      onSubmit,
      validationRules,
      children,
      onReset,
      className,
      onChange,
    },
    ref
  ) => {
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

        setFormData((prevData) => {
          const newData = {
            ...prevData,
            [name]: formattedValue,
          };
          if (onChange) {
            onChange(name, formattedValue, newData);
          }
          return newData;
        });

        const fieldErrors = validateField(name, formattedValue);
        setErrors((prevErrors) => ({
          ...prevErrors,
          [name]: fieldErrors,
        }));
      },
      [validateField, onChange]
    );

    const resetFields = useCallback(() => {
      setFormData(initValues || {});
      setErrors({});
      if (onReset) {
        onReset();
      }
    }, [onReset]);

    useImperativeHandle(ref, () => ({
      getFieldsValue: () => formData,
      resetFields: () => {
        resetFields();
        // validateFields();
      },
      validateFields: validateFields,
    }));

    const FormItem = useMemo(() => {
      return ({ isShow = true, dependsOn, formData, children }) => {
        const shouldShow =
          typeof dependsOn === "function" ? dependsOn(formData) : isShow;
        if (!shouldShow) return null;
        return children;
      };
    }, []);

    const comp = [
      EInput,
      ESelect,
      ESingleSelect,
      ETextarea,
      ERadio,
      ECheckbox,
      ETreeSelect,
      ETimePicker,
      EDatePicker,
      EWangEditor,
      EDateTimePicker,
      ECodeMirror,
      ESwitch,
      EFileUploadPlaceholder
    ];
    const renderChildren = useCallback(() => {
      return React.Children.map(children, (child) => {
        if (React.isValidElement(child) && comp.includes(child.type)) {
          const fieldName = child.props.name;
          const options = {
            value: formData[fieldName] || "",
            checked:
              child.type === ECheckbox ? !!formData[fieldName] : undefined,
            onChange: (e) => {
              console.log(e);
              let value =
                e && e.target
                  ? e.target.type === "checkbox"
                    ? e.target.checked
                    : e.target.value
                  : e;
              handleChange({
                target: {
                  value,
                  name: fieldName,
                  type: child.type === ESingleSelect ? "select" : "change",
                  child,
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
            <FormItem
              isShow={child.props.isShow}
              dependsOn={child.props.dependsOn}
              formData={formData}
            >
              {/* <div className={child.props.span}>
                {React.cloneElement(child, options)}
              </div> */}
              {child.props.span ? (
                <div className={child.props.span}>
                  {React.cloneElement(child, options)}
                </div>
              ) : (
                React.cloneElement(child, options)
              )}
            </FormItem>
          );
        }
        return child;
      });
    }, [children, formData, handleChange, errors, FormItem]);

    return (
      <form noValidate className={className}>
        {renderChildren()}
      </form>
    );
  }
);

export default Form;
