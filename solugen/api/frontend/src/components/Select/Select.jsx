import React, { useState } from "react";
import "./Select.less";
import { useTranslation } from "react-i18next";

const Select = (props) => {
  const { options, name, label, required } = props;
  const { t } = useTranslation();

  return (
    <>
      <label htmlFor={name} required={required}>{label}</label>
      <select className="select" {...props}>
        <option value="" className="placeholder">
          {t("selectPrompt")}
        </option>
        {options.map((option) => (
          <option className="item" key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>
    </>
  );
};

export default Select;
