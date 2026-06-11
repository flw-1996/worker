import React, {
  forwardRef,
  useCallback,
  useState,
  useImperativeHandle,
} from "react";
import PropTypes from "prop-types";
import { debounce } from "lodash";
import classNames from "classnames";
import { FileUploadPlaceholder } from "@dsi/react-eds";
import { isType, isEmpty } from "@/utils/helper";

export const FormItem = ({
  label,
  name,
  span,
  children,
  invalid,
  dependsOn, // 添加 dependsOn 属性
  formData, // 传递 formData 以便在 dependsOn 中使用
  ...options
}) => {
  const shouldShow =
    typeof dependsOn === "function" ? dependsOn(formData) : true; // 判断是否显示

  if (!shouldShow) return null; // 如果不应该显示，返回 null

  let opt = {
    invalid: invalid ? "true" : undefined,
    onChange: options.onChange,
    // FileUploadPlaceholder因为不能直接赋值 value ，所以要单独判断
    ...(children.type === FileUploadPlaceholder
      ? { placeholder: options.value.name }
      : { value: options.value }), // 简化 opt 对象的构建
  };

  const validatedChild = React.cloneElement(children, opt);
  const validationMsg = options.validationMsg;

  return (
    <div className={classNames("form-group", span)}>
      <label
        htmlFor={name}
        className={classNames(
          "form-label",
          children.props?.required && "required"
        )}
      >
        {label}
      </label>
      <div
        className={classNames(
          "field-wrapper",
          !!validationMsg ? "invalid" : ""
        )}
      >
        {validatedChild}
      </div>
      <span
        className={classNames(
          "validation-msg",
          !!validationMsg ? "invalid show" : ""
        )}
      >
        {validationMsg}
      </span>
    </div>
  );
};

const extractFormItemNames = (children) => {
  let names = [];

  React.Children.forEach(children, (child) => {
    // console.log(child)
    if (React.isValidElement(child)) {
      // console.log(child.type, child.props)
      if (child.type === FormItem) {
        // 如果是 FormItem，提取 name
        // console.log(child.props)
        names.push(child.props.name);
      } else if (child.props.children) {
        // 如果有子组件，递归提取
        names = names.concat(extractFormItemNames(child.props.children));
      }
    }
  });

  return names;
};

/**
 * DesignForm 组件
 *
 * @param {Object} initialValues - 表单的初始值对象
 * @param {string} className - 自定义类名
 * @param {React.ReactNode} children - 必须的子组件
 * @param {Object} validationRules - 校验规则对象
 */
const DesignForm = forwardRef(
  ({ initialValues, className, children, validationRules = {} }, ref) => {
    const formItemNames = extractFormItemNames(children);
    const [formData, setFormData] = useState(() => {
      // 只初始化 children 的 name 对应值
      const initialData = {};
      formItemNames.forEach((name) => {
        if (!isEmpty(name)) {
          // console.log(name, initialValues);
          initialData[name] = initialValues?.[name] || ""; // 只初始化对应的值
        }
      });
      // console.log(initialData)
      return initialData;
    });
    const [invalidFields, setInvalidFields] = useState({}); // 使用对象来存储每个字段的 invalid 状态
    const [validationMsgs, setValidationMsgs] = useState({}); // 使用对象来存储每个字段的 validationMsg

    const debouncedValidation = useCallback(
      debounce(async (name, value) => {
        try {
          const rules = validationRules[name];
          if (rules) {
            const validationResults = await Promise.all(
              rules.map(async (rule) => {
                const result = await rule.validate(value);
                return result;
              })
            );
            // 获取validationResults中第一个valid为false的index
            const firstInvalidIndex = validationResults.findIndex(
              (result) => !result
            );
            const invalid = firstInvalidIndex !== -1;
            const validationMsg = invalid
              ? rules[firstInvalidIndex].message
              : "";

            setInvalidFields((prevInvalid) => ({
              ...prevInvalid,
              [name]: invalid,
            }));
            setValidationMsgs((prevMsgs) => ({
              ...prevMsgs,
              [name]: validationMsg,
            }));
          }
        } catch (error) {
          console.error("Validation error:", error);
        }
      }, 500), // 延迟 500ms 执行验证
      [validationRules]
    );

    const handleChange = useCallback(
      (props, e) => {
        const { name, children } = props;
        let value = null;

        if (isType(e, "object") && e.target.files) {
          // 处理文件输入
          if (
            e.target.files.length > 0 &&
            children.props.uploadType === "input-upload"
          ) {
            value = e.target.files[0];
          } else if (e.target.files.length > 0) {
            value = e.target.files;
          } else {
            value = null;
          }
          // 不要直接设置文件输入的值，而是存储文件对象信息
        } else if (isType(e, "object")) {
          value = e.target.value;
        } else if (isType(e, "array")) {
          value = e;
        } else {
          value = e;
        }

        // console.log(name, value);

        setFormData((prevData) => ({
          ...prevData,
          [name]: isEmpty(value) ? "" : value,
        }));

        // 触发防抖验证
        debouncedValidation(name, value);

        children?.props?.onChange?.({ name, value });
      },
      [debouncedValidation]
    );

    useImperativeHandle(ref, () => ({
      setFieldsValue: (newValues) => {
        setFormData((prevData) => ({
          ...prevData,
          ...Object.keys(newValues).reduce((acc, name) => {
            if (
              formItemNames.find((itemName) => itemName && itemName === name)
            ) {
              // console.log(name, newValues[name]);
              acc[name] = newValues[name] || ""; // 只更新 children 的 name 对应值
            }
            return acc;
          }, {}),
        }));
        const updatedInvalidFields = {};
        const updatedValidationMsgs = {};
        Object.keys(newValues).forEach((name) => {
          const value = newValues[name];
          const invalid =
            validationRules[name]?.some((rule) => !rule.validate(value)) ||
            false;
          const validationMsg = invalid
            ? validationRules[name]?.find((rule) => !rule.validate(value))
                ?.message
            : "";
          updatedInvalidFields[name] = invalid; // 更新特定字段的 invalid 状态
          updatedValidationMsgs[name] = validationMsg; // 更新特定字段的 validationMsg
        });
        setInvalidFields((prevInvalid) => ({
          ...prevInvalid,
          ...updatedInvalidFields,
        })); // 合并更新 invalid 状态
        setValidationMsgs((prevMsgs) => ({
          ...prevMsgs,
          ...updatedValidationMsgs,
        })); // 合并更新 validationMsg
      },
      setFieldValue: (name, value) => {
        setFormData((prevData) => ({
          ...prevData,
          [name]: value, // 更新指定字段的值
        }));
        const invalid =
          validationRules[name]?.some((rule) => !rule.validate(value)) || false; // 检查更新后的值是否有效
        const validationMsg = invalid
          ? validationRules[name]?.find((rule) => !rule.validate(value))
              ?.message
          : "";
        setInvalidFields((prevInvalid) => ({
          ...prevInvalid,
          [name]: invalid, // 更新特定字段的 invalid 状态
        }));
        setValidationMsgs((prevMsgs) => ({
          ...prevMsgs,
          [name]: validationMsg, // 更新特定字段的 validationMsg
        }));
      },
      getFieldsValue: () => {
        // console.log(formData);
        return formData;
      },
      // 异步处理验证方法
      validateFields: async () => {
        const validationResults = {};
        const validationMessages = {};
        let isValid = true; // 新增变量来跟踪整个表单的有效性

        await Promise.all(
          Object.keys(validationRules).map(async (name) => {
            const value = formData[name];
            const rules = validationRules[name];
            if (rules) {
              const nameValidationResults = await Promise.all(
                rules.map(async (rule) => {
                  const result = await rule.validate(value);
                  return result;
                })
              );

              const firstInvalidIndex = nameValidationResults.findIndex(
                (result) => !result
              );
              const invalid = firstInvalidIndex !== -1;
              const validationMsg = invalid
                ? rules[firstInvalidIndex].message
                : "";

              validationResults[name] = invalid;
              validationMessages[name] = validationMsg;

              if (invalid) isValid = false; // 如果有任何字段无效，设置 isValid 为 false
            }
          })
        );

        setInvalidFields(validationResults); // 更新所有字段的 invalid 状态
        setValidationMsgs(validationMessages); // 更新所有字段的 validationMsg

        // console.log(validationResults, isValid);
        return { validationResults, isValid }; // 返回校验结果和 isValid
      },
      // 同步处理验证方法（有些EDS组件如Wizard的onBeforeNext方法只接受同步验证）
      validateFieldsSync: () => {
        const validationResults = {};
        const validationMessages = {};
        let isValid = true; // 新增变量来跟踪整个表单的有效性

        // 处理同步验证
        Object.keys(validationRules).forEach((name) => {
          const value = formData[name];
          const rules = validationRules[name];
          if (rules) {
            const nameValidationResults = rules.map((rule) =>
              rule.validate(value)
            );
            const firstInvalidIndex = nameValidationResults.findIndex(
              (result) => !result
            );
            const invalid = firstInvalidIndex !== -1;
            const validationMsg = invalid
              ? rules[firstInvalidIndex].message
              : "";

            validationResults[name] = invalid;
            validationMessages[name] = validationMsg;

            if (invalid) isValid = false; // 如果有任何字段无效，设置 isValid 为 false
          }
        });

        setInvalidFields(validationResults); // 更新所有字段的 invalid 状态
        setValidationMsgs(validationMessages); // 更新所有字段的 validationMsg

        // console.log(validationResults, isValid);
        return { validationResults, isValid }; // 返回校验结果和 isValid
      },
      resetFields: () => {
        setFormData((prevData) => {
          const resetData = {};
          Object.keys(prevData).forEach((key) => {
            resetData[key] = ""; // 为每个字段提供默认值
          });
          return resetData;
        }); // 重置表单数据
        setInvalidFields({}); // 清空 invalid 状态
        setValidationMsgs({}); // 清空 validationMsg
      },
    }));

    const renderChildren = useCallback(
      (children) => {
        return React.Children.map(children, (child) => {
          if (!React.isValidElement(child)) {
            return null; // 如果不是有效的 React 元素，返回 null
          }

          // 判断是否是 FormItem，并处理嵌套
          if (child.type === FormItem) {
            const fieldName = child.props.name || "";
            const childOptions = {
              onChange: (e) => {
                handleChange(child.props, e); // 传递 props 和事件
              },
              ...(fieldName && { value: formData[fieldName] }),
              ...(typeof child?.type !== "string" && { formData }),
              ...child?.props,
              ...(invalidFields[fieldName] && { invalid: true }), // 只在 invalid 为 true 时传递
              ...(typeof child?.type === "string"
                ? {}
                : {
                    validationMsg:
                      validationMsgs && validationMsgs[fieldName]
                        ? validationMsgs[fieldName]
                        : "",
                  }),
            };
            return React.cloneElement(child, childOptions);
          } else if (React.Children.count(child.props.children) > 0) {
            // 仅在有子组件时递归处理
            return React.cloneElement(child, {
              children: renderChildren(child.props.children),
            });
          }

          return child; // 返回其他类型的子组件
        });
      },
      [handleChange, formData, invalidFields, validationMsgs]
    );

    return <form className={className}>{renderChildren(children)}</form>;
  }
);

DesignForm.propTypes = {
  initialValues: PropTypes.object, // 初始值对象
  className: PropTypes.string, // 自定义类名
  children: PropTypes.node.isRequired, // 必须的子组件
  validationRules: PropTypes.object, // 校验规则对象
};

export default React.memo(DesignForm);
