import React, { useState } from "react";

const MultiSelect = ({ options, defaultValue, onChange }) => {
  const [selected, setSelected] = useState(defaultValue || []);

  const handleChange = (event) => {
    const { options } = event.target;
    const selectedValues = [];
    for (let i = 0; i < options.length; i++) {
      if (options[i].selected) {
        selectedValues.push(options[i].value);
      }
    }
    setSelected(selectedValues);
    onChange && onChange(selectedValues);
  };

  return (
    <select multiple value={selected} onChange={handleChange}>
      {options.map((option) => (
        <option key={option.value} value={option.value}>
          {option.label}
        </option>
      ))}
    </select>
  );
};

export default MultiSelect;
