import React from 'react';
import Form, {
  Input,
  Select,
  ETextarea,
  Radio,
  TreeSelect,
  TimePicker,
  DatePicker,
  DateTimePicker
} from './Form';

const componentMap = {
  input: Input,
  select: Select,
  textarea: ETextarea,
  radio: Radio,
  treeSelect: TreeSelect,
  timePicker: TimePicker,
  datePicker: DatePicker,
  dateTimePicker: DateTimePicker
};

// 新增的布局组件
const Row = ({ children, gutter }) => (
  <div style={{ display: 'flex', marginLeft: -gutter / 2, marginRight: -gutter / 2 }}>
    {children}
  </div>
);

const Col = ({ children, span, gutter }) => (
  <div style={{ 
    flexBasis: `${(span / 24) * 100}%`, 
    maxWidth: `${(span / 24) * 100}%`,
    paddingLeft: gutter / 2,
    paddingRight: gutter / 2
  }}>
    {children}
  </div>
);

// 新增的分组组件
const FieldGroup = ({ title, children }) => (
  <div style={{ marginBottom: '20px' }}>
    <h3>{title}</h3>
    {children}
  </div>
);

const ConfigurableForm = ({ config, ...formProps }) => {
  const renderFields = (fields, formData) => {
    return fields.map((fieldConfig, index) => {
      const { type, layout, groupTitle, fields: subFields, condition, ...rest } = fieldConfig;

      // 条件渲染
      if (condition && !condition(formData)) {
        return null;
      }

      if (groupTitle) {
        return (
          <FieldGroup key={index} title={groupTitle}>
            {renderFields(subFields, formData)}
          </FieldGroup>
        );
      }

      if (layout) {
        return (
          <Row key={index} gutter={layout.gutter || 0}>
            {layout.fields.map((colConfig, colIndex) => (
              <Col key={colIndex} span={colConfig.span || 24} gutter={layout.gutter || 0}>
                {renderFields([colConfig], formData)}
              </Col>
            ))}
          </Row>
        );
      }

      const Component = componentMap[type];
      if (!Component) {
        console.warn(`未知的表单组件类型: ${type}`);
        return null;
      }
      return <Component key={index} {...rest} />;
    });
  };

  return (
    <Form {...formProps}>
      {({ formData }) => renderFields(config, formData)}
    </Form>
  );
};

export default ConfigurableForm;