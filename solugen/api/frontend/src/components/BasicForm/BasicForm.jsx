import React, { forwardRef, useImperativeHandle, useState, useEffect } from 'react';
import Form, {
  EInput,
  ESelect,
  ETextarea,
  ERadio,
  ETreeSelect,
  ETimePicker,
  EDatePicker,
  EDateTimePicker,
  ESingleSelect,
  ECodeMirror,
  ESwitch,
  EFileUploadPlaceholder
} from '../Form/Form';

const componentMap = {
  EInput,
  ESelect,
  ETextarea,
  ERadio,
  ETreeSelect,
  ETimePicker,
  EDatePicker,
  EDateTimePicker,
  ESingleSelect,
  ECodeMirror,
  ESwitch,
  EFileUploadPlaceholder
};

const BasicForm = forwardRef(({ config, initialValues, ...formProps }, ref) => {
  const formRef = React.useRef();
  const [formData, setFormData] = useState(initialValues || {});

  useEffect(() => {
    setFormData(initialValues || {});
  }, [initialValues]);

  useImperativeHandle(ref, () => ({
    getFieldsValue: () => formRef.current?.getFieldsValue(),
    resetFields: () => {
      formRef.current?.resetFields();
      setFormData(initialValues || {});
    },
    validateFields: () => formRef.current?.validateFields(),
    // 可以根据需要添加更多方法
  }));

  const handleFormChange = (fieldName, fieldValue, newFormData) => {
    setFormData(newFormData);
  };

  return (
    <Form {...formProps} ref={formRef} initialValues={initialValues} onChange={handleFormChange}>
      {config.map((fieldConfig, index) => {
        const { type, componentProps = {}, dependsOn, ...rest } = fieldConfig;
        const Component = componentMap[type];
        if (!Component) {
          console.warn(`未知的表单字段类型: ${type}`);
          return null;
        }

        const shouldRender = typeof dependsOn === 'function' ? dependsOn(formData) : true;

        return shouldRender ? (
          <Component 
            key={index} 
            {...rest} 
            {...componentProps} 
            formData={formData}
            dependsOn={dependsOn}
          />
        ) : null;
      })}
    </Form>
  );
});

export default BasicForm;