import React, { useCallback, useMemo } from "react";
import PropTypes from "prop-types";
import { uniqueId } from "lodash";

function TbodyTr({ columns, data, extendClass }) {
  const nodeHidden = useCallback((id) => {
    const children = document.querySelectorAll(`[parentid="${id}"]`);
    const icon = document.querySelectorAll(`[i-td-parentid="${id}"]`);
    children.forEach((element) => {
      element.classList = ["tr-hidden"];
    });
    icon.forEach((element) => {
      element.classList = ["icon icon-plus-small"];
    });
  }, []);

  const onOpen = useCallback((rows) => {
    const children = document.querySelectorAll(`[parentid="${rows.id}"]`);
    const icon = document.querySelectorAll(`[i-td-parentid="${rows.id}"]`);
    children.forEach((element) => {
      if (element.classList.value === "tr-hidden") {
        element.classList = [];
      } else {
        element.classList = ["tr-hidden"];
        let id = element.getAttribute("row-key");
        nodeHidden(id);
      }
    });
    icon.forEach((element) => {
      element.classList.toggle("icon-plus-small");
      element.classList.toggle("icon-minus-small");
    });
  }, [nodeHidden]);

  const initTd = useCallback((rows) => {
    return columns.map((column, index) => {
      const key = `${rows.id}-${column.attribute}-${index}`;
      if (column.type === "tree" && index === 0) {
        return (
          <td key={key}>
            <span style={{ paddingLeft: `${rows.level * 15}px` }}></span>
            {rows.children && rows.children.length ? (
              <button
                key={`btn-${key}`}
                aria-label="Settings"
                className="btn-icon tr-td-btn-icon"
                style={{ height: "20px", fontSize: "20px" }}
                onClick={() => onOpen(rows)}
              >
                <i
                  key={`i-${key}`}
                  className="icon icon-plus-small"
                  i-td-parentid={rows.id}
                ></i>
              </button>
            ) : (
              <span key={`span-${key}`} style={{ paddingLeft: `25px` }}></span>
            )}
            {rows[column.attribute]}
          </td>
        );
      } else if (column.cellActions) {
        const cellContent = column.cellActions(rows, index);
        return React.cloneElement(cellContent, { key: `action-${key}` });
      } else {
        return <td key={key}>{rows[column.attribute]}</td>;
      }
    });
  }, [columns, onOpen]);

  const renderRows = useMemo(() => {
    return data.map((rows) => {
      const rowKey = `${rows.id}-${uniqueId()}`;
      return (
        <React.Fragment key={`fragment-${rowKey}`}>
          <tr
            key={`tr-${rowKey}`}
            row-key={rows.id}
            tr-level={rows.level}
            parentid={rows.parentId}
            className={extendClass}
          >
            {initTd(rows)}
          </tr>
          {rows.children && rows.children.length > 0 && (
            <TbodyTr
              key={`child-${rowKey}`}
              columns={columns}
              data={rows.children}
              extendClass="tr-hidden"
            />
          )}
        </React.Fragment>
      );
    });
  }, [data, columns, extendClass, initTd]);

  return <>{renderRows}</>;
}

TbodyTr.propTypes = {
  columns: PropTypes.array.isRequired,
  data: PropTypes.array.isRequired,
  extendClass: PropTypes.string,
};

export default React.memo(TbodyTr);