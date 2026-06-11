import { Component } from "react";
import PropTypes from "prop-types";
import { useState } from "react";
// class Switch extends Component {
//   state = {};
//   render() {
//     const { value, label, enabledText, disabledText, onSwitch } = this.props;
//     const isChecked = value;
//     function onClick(params) {
//       const { checked } = params.target;
//       onSwitch(checked);
//     }
//     return (
//       <>
//         <label>{label}</label>
//         <label className="switch">
//           <input role="switch" type="checkbox" checked={isChecked} onChange={onClick} />
//           <i className="ball"></i>
//           <span
//             aria-hidden="true"
//             data-enabled={enabledText}
//             data-disabled={disabledText}
//           ></span>
//         </label>
//       </>
//     );
//   }
// }

function Switch(props){
  const { value, label, enabledText, disabledText, onSwitch } = props;
    const [isChecked, setChecked] = useState(value);
    function onClick(params) {
      const { checked } = params.target;
      setChecked(checked)
      onSwitch(checked);
    }
  return (
    <>
      <label>{label}</label>
      <label className="switch">
        <input role="switch" type="checkbox" checked={isChecked} onChange={onClick} />
        <i className="ball"></i>
        <span
          aria-hidden="true"
          data-enabled={enabledText}
          data-disabled={disabledText}
        ></span>
      </label>
    </>
  );
}

Switch.propTypes = {
  value: PropTypes.bool,
  label: PropTypes.string,
  enabledText: PropTypes.string,
  disabledText: PropTypes.string,
  onSwitch: PropTypes.func,
};

export default Switch;
