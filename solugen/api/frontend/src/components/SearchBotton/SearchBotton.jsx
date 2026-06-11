import React from "react";
import PropTypes from "prop-types";
import { useState } from "react";
import classNames from "classnames";

function SearchButton(props) {
  const { onSearch, onReset, loading, pageOpt, setPageOpt } = props;
  // const [loading, setLoading] = useState(false);
  const searchFn = () => {
    setPageOpt({
      ...pageOpt,
      pageNumber: 1,
    });
    onSearch && onSearch();
  };
  const resetFn = () => {
    setPageOpt({
      ...pageOpt,
      pageNumber: 1,
    });
    onReset && onReset();
    onSearch && onSearch();
  };
  return (
    <>
      <button
        title="Search"
        className={classNames("btn icon-btn primary", loading && "loading")}
        onClick={searchFn}
      >
        <i className="icon icon-search"></i>
      </button>
      <button title="Reset" className="btn icon-btn" onClick={resetFn}>
        <i className="icon icon-restore"></i>
      </button>
    </>
  );
}

SearchButton.propTypes = {
  onSearch: PropTypes.func.isRequired,
  onReset: PropTypes.func.isRequired,
  pageOpt: PropTypes.object,
  setPageOpt: PropTypes.func,
};

export default SearchButton;
