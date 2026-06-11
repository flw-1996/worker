import React from "react";
import PropTypes from "prop-types";
import { useState } from "react";
import { useEffect } from "react";
import { uniqueId } from "lodash";

function TbodyTrTd(props) {
  const { columns, rows, parentid, isChildren, trLevel } = props;
  const [tds, setTds] = useState();
  const initTd = () => {
    let tds = [];
    columns.forEach((column, index) => {
      let uId = uniqueId();
      if (index == 0) {
        tds.push(
          <td td-key={rows.id + uId} parentid={parentid} key={rows.id + uId}>
            <span style={{ paddingLeft: `${trLevel*15}px` }}></span>
            {isChildren ? (
              <>
                <button
                  aria-label="Settings"
                  className="btn-icon tr-td-btn-icon"
                >
                  <i className="icon icon-plus-small"></i>
                </button>
              </>
            ) : (
              <></>
            )}

            {rows[column.key]}
          </td>
        );
      } else {
        tds.push(
          <td td-key={rows.id + uId} parentid={parentid} key={rows.id + uId}>
            {rows[column.key]}
          </td>
        );
      }
    });
    setTds(tds);
  };

  useEffect(() => {
    initTd();
  }, [columns, rows]);

  return <>{tds}</>;
}

TbodyTrTd.propTypes = {
  columns: PropTypes.array,
  row: PropTypes.object,
  parentid: PropTypes.number,
  isChildren: PropTypes.bool,
  trLevel: PropTypes.number,
};

export default TbodyTrTd;
