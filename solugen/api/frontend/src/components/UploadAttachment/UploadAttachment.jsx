import React, {
  forwardRef,
  useImperativeHandle,
  useState,
  useCallback,
} from "react";
import PropTypes from "prop-types";
import classNames from "classnames";
import { useTranslation } from "react-i18next";
import "./UploadAttachment.less";
import { uniqueId } from "lodash";
import { extractFileNames, isType } from "@/utils/helper";

/**
 * 上传附件
 * @param {string} accept - 限制文件类型，默认值为 ".xlsx,.xlsb,.xls"
 * @param {boolean} multiple - 是否支持多选，默认值为 false
 * @param {number} max - 最大文件数量，默认值为 5
 * @param {string} className - 自定义样式类名
 * @param {function} onChange - 文件变化时的回调函数
 * @param {Array} value - 已上传的文件数组
 */

const UploadAttachment = forwardRef((props, ref) => {
  const { t } = useTranslation();
  const {
    accept = ".xlsx,.xlsb,.xls", // 限制文件
    multiple = false, // 是否多选
    max = 5, // 最大数量
    className, //
    onChange,
    value = [],
  } = props;
  // 初始化文件，必须以传入文件初始化，不然外部更新时获取不到
  const [files, setFiles] = useState(isType(value, "string") ? extractFileNames(value) : value || []);
  const id = uniqueId();
  // 暴露文件
  useImperativeHandle(ref, () => ({ files }));

  // 获取文件
  const onChangeFn = useCallback(
    (e) => {
      // 文件格式化
      const newFiles = Array.from(e.target.files);
      // 更新存储文件
      setFiles((prev) => {
        let updatedFiles;
        if (multiple) {
          // 如果支持多选，添加新文件
          updatedFiles = [...prev, ...newFiles];
        } else {
          // 如果不支持多选，替换文件
          updatedFiles = newFiles;
        }
        // 去重复
        const data = Array.from(
          new Set(updatedFiles.map((file) => file.name))
        ).map((name) => updatedFiles.find((file) => file.name === name));
        // 执行抛出文件方法
        onChange && onChange({ target: { files: data } });
        return data;
      });
    },
    [onChange, multiple] // 添加 multiple 作为依赖
  );

  return (
    <div
      className={classNames(
        "card drag-and-drop",
        `drag-and-drop${id}`,
        className
      )}
      style={{ margin: 0 }}
    >
      <div className="content">
        <div className="drag-and-drop-area">
          <i className="icon icon-upload"></i>
          <p>
            {t("uploadAttachment.dragDropYourFileSHereOr")}&nbsp;
            <label>
              {t("uploadAttachment.selectToBrowse")}
              <input
                className="files"
                type="file"
                multiple={multiple}
                accept={accept}
                onChange={onChangeFn}
              />
            </label>
          </p>
          <p>
            {t("uploadAttachment.supportedFormats")} {accept}
            <br />
            {t("uploadAttachment.maxFiles", { max })}
          </p>
        </div>
      </div>

      <div
        className={classNames(
          "header header-files",
          files.length ? "" : "hidden"
        )}
      >
        <div className="left">{t("uploadAttachment.uploadedFiles")}</div>
      </div>
      <div
        className={classNames(
          "content content-files",
          files.length ? "" : "hidden"
        )}
      >
        <div className="file-pills">
          {files.map((file) => (
            <span className="pill" key={uniqueId()}>
              <i className="icon icon-check"></i>
              {file.name}
              <i
                className="icon icon-cross-small pointer"
                onClick={() => {
                  // 处理文件删除逻辑
                  setFiles((prev) => {
                    const updatedFiles = prev.filter(
                      (f) => f.name !== file.name
                    );
                    onChange && onChange({ target: { files: updatedFiles } });
                    return updatedFiles;
                  });
                }}
              ></i>
            </span>
          ))}
        </div>
        <table className="upload-table"></table>
      </div>
    </div>
  );
});

UploadAttachment.propTypes = {
  accept: PropTypes.string,
  multiple: PropTypes.bool,
  max: PropTypes.number,
  className: PropTypes.string,
  onChange: PropTypes.func,
  value: PropTypes.oneOfType([PropTypes.array, PropTypes.string]),
};

export default UploadAttachment;
