import React, { useState } from "react";
import { useTranslation } from "react-i18next";
import { RadioButton } from "@dsi/react-eds";

const RadioGroup = (props) => {
  const { options, name, label, required } = props;
  const { t } = useTranslation();

  return (
    <>
      <label htmlFor={name} required={required}>
        {label}
      </label>
      {options.map((option) => (
        <RadioButton name={name} value={option.value}>
          {option.label}
        </RadioButton>
      ))}
    </>
  );
};

export default RadioGroup;
