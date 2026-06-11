import React from "react";
import PropTypes from "prop-types";
import "./table.less";
import TbodyTr from "./component/TbodyTr";
import { useEffect } from "react";
import { useState } from "react";
import { throttle } from "@/utils/helper";
import { Pagination } from "@dsi/react-eds";
import { useCommonStore } from "#/useCommonStore";
import { useLocation } from "react-router-dom";
import { checkPermType } from "@/utils/permissions";
import { useTranslation } from "react-i18next";
import { uniqueId } from "lodash";

function TreeTable(props) {
  const { t } = useTranslation();
  const {
    tableData, // 表格数据
    tableColumns, // 表头
    sortable, // 排序
    selectable, // 选择框
    expandable, // 展开
    total, // 总数
    pageOpt, // 查询条件
    loading, // 加载状态
    setPageOpt, // 更新查询条件的方法
    tableFilter, // 表格条件过滤（对于不是异步加载的数据）
    slots, // 插槽

    getList, // 数据获取方法
    onAdd, // 添加方法
    onEdit, // 编辑方法
    onDelete, // 删除方法

    actionsCell, // 单行其他操作
  } = props;
  const { pathname } = useLocation();
  const { permTypes } = useCommonStore();
  // 权限
  const pagePermission = {
    add: checkPermType(`add`, permTypes[pathname]),
    edit: checkPermType(`edit`, permTypes[pathname]),
    delete: checkPermType(`delete`, permTypes[pathname]),
    refresh: checkPermType(`refresh`, permTypes[pathname]),
  };

  function onAddFn() {
    onAdd && onAdd();
  }
  function onChangPageNumber(page, pageSize) {
    console.log(page, pageSize);
    setPageOpt({
      ...pageOpt,
      pageNumber: page,
      pageSize: pageSize,
    });
  }

  return (
    <div style={{ position: "relative" }}>
      <div className="table-top">
        <div className="table-top-right">
          {" "}
          <div className="table-actions">
            {/* 插槽 */}
            {slots}
            {pagePermission.add ? (
              <button title="Add" className="btn icon-btn" onClick={onAddFn}>
                <i className="icon icon-plus"></i>
              </button>
            ) : (
              ""
            )}
            {pagePermission.refresh && (
              <button title="Refresh" className="btn icon-btn" onClick={getList}>
                <i className="icon icon-reload"></i>
              </button>
            )}
          </div>
        </div>
      </div>
      <table className="table compact common-table">
        <thead>
          <tr>
          {tableColumns.map((column, index) => {
        return <th key={column.key || `column-${uniqueId()}`}>{column.title}</th>;
      })}
          </tr>
        </thead>
        <tbody>
          <TbodyTr columns={tableColumns} data={tableData}></TbodyTr>
        </tbody>
      </table>
      {/* loading */}
      {loading ? (
        <div
          aria-live="polite"
          role="status"
          className="loading table-loading"
        ></div>
      ) : (
        ""
      )}
      <div
        className="table-bottom"
        // style={{ display: "flex", justifyContent: "right" }}
      >
        {/* <Pagination
          size="small"
          current={pageOpt["pageNumber"]}
          pageSize={pageOpt["pageSize"]}
          total={total}
          showTotal={(total) => `Total ${total}`}
          pageSizeOptions={[10, 20, 30]}
          onChange={onChangPageNumber}
          showSizeChanger
          showQuickJumper
          hideOnSinglePage
        /> */}
        <Pagination
          goToLabel={t("goto")}
          pageSizeLabel={t("show")}
          numPages={Math.ceil(total / pageOpt.pageSize)}
          selectedPage={pageOpt.pageNumber}
          withActions
          optionsList={[
            { value: 10, label: "10", active: pageOpt.pageSize === 10 },
            { value: 20, label: "20", active: pageOpt.pageSize === 20 },
            { value: 50, label: "50", active: pageOpt.pageSize === 50 },
          ]}
          onPaginationChangePage={(pageNumber) => {
            // console.log(pageNumber);
            setPageOpt({
              ...pageOpt,
              pageNumber,
            });
            getList();
          }}
          onPaginationChangeSelect={(pageSize) => {
            // console.log(pageSize);
            setPageOpt({
              ...pageOpt,
              pageNumber: 1,
              pageSize,
            });
            getList();
            //   setPageSize(value);
          }}
        />
      </div>
    </div>
  );
}

TreeTable.propTypes = {
  tableData: PropTypes.array,
  tableColumns: PropTypes.array,
  sortable: PropTypes.bool,
  expandable: PropTypes.bool,
  selectable: PropTypes.string,
  total: PropTypes.number,
  pageOpt: PropTypes.object,
  setPageOpt: PropTypes.func,
  getList: PropTypes.func,
  loading: PropTypes.bool,
  tableFilter: PropTypes.bool,
  slots: PropTypes.object,
  onAdd: PropTypes.func, // 添加方法
  onEdit: PropTypes.func, // 编辑方法
  onDelete: PropTypes.func, // 删除方法
};

export default TreeTable;
