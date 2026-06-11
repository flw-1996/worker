import React from "react";
import PropTypes from "prop-types";
import { forwardRef } from "react";
import { Tooltip } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { useCallback, useState, useImperativeHandle } from "react";
import { CreateNotification } from "@/components";
import { forIn } from "lodash";
import classNames from "classnames";

/**
 * 上传按钮组件
 * @param {string} label - 按钮标签
 * @param {function} api - 上传文件的API
 * @param {function} params - 上传时的参数
 * @param {string} tip - 提示信息
 * @param {boolean} iconOnly - 是否仅显示图标
 * @param {function} onBeforeUpload - 上传前的回调
 * @param {function} onUploadSuccess - 上传成功的回调
 * @param {function} onUploadError - 上传失败的回调
 */
const UploadButton = forwardRef((props, ref) => {
  const { t } = useTranslation();
  const {
    label,
    api,
    params,
    tip,
    iconOnly,
    onBeforeUpload,
    onUploadSuccess,
    onUploadError,
  } = props;
  const [loading, setLoading] = useState(false);
  const [title, setTitle] = useState(label || t("upload"));

  const onFileSelectedFn = useCallback(
    (e) => {
      onBeforeUpload && onBeforeUpload(e.target.files[0]);
      if (!api) {
        return;
      }
      setLoading(true);
      const formData = new FormData();
      formData.append("file", e.target.files[0]);
      if (params) {
        forIn(params(), (value, key) => {
          formData.append(key, value);
        });
      }
      api(formData).then(async (res) => {
        if (res && res.code === 200) {
          onUploadSuccess && onUploadSuccess(res.result);
        } else {
          CreateNotification({
            title: "Error",
            description: "Export Fail",
            icon: "icon-fault",
            stripeColor: "red",
            timeout: 5000, // 5 seconds
          });
          onUploadError && onUploadError();
        }
        setLoading(false);
      });
    },
    [api, onBeforeUpload, onUploadSuccess, onUploadError, params]
  );

  useImperativeHandle(ref, () => ({}));

  return (
    <div style={{ marginLeft: "8px", display: "inline-block" }} title={title}>
      {tip ? (
        <Tooltip
          position="top-end"
          dotted
          message={tip}
        >
          <label>
            <input
              type="file"
              aria-label="file upload"
              onChange={onFileSelectedFn}
            />
            {iconOnly ? (
              <span
                className={classNames(
                  "btn icon-btn primary",
                  loading && "loading"
                )}
              >
                <i className="icon icon-upload"></i>
              </span>
            ) : (
              <span className={classNames("btn primary", loading && "loading")}>
                <i className="icon icon-upload"></i>
                {title}
              </span>
            )}
          </label>
        </Tooltip>
      ) : (
        <label>
          <input
            type="file"
            aria-label="file upload"
            onChange={onFileSelectedFn}
          />
          {iconOnly ? (
            <span
              className={classNames(
                "btn icon-btn primary",
                loading && "loading"
              )}
            >
              <i className="icon icon-upload"></i>
            </span>
          ) : (
            <span className={classNames("btn primary", loading && "loading")}>
              <i className="icon icon-upload"></i>
              {title}
            </span>
          )}
        </label>
      )}
    </div>
  );
});

UploadButton.propTypes = {
  label: PropTypes.string,
  api: PropTypes.func,
  params: PropTypes.func,
  tip: PropTypes.string,
  iconOnly: PropTypes.bool,
  onBeforeUpload: PropTypes.func,
  onUploadSuccess: PropTypes.func,
  onUploadError: PropTypes.func,
};

export default UploadButton;
