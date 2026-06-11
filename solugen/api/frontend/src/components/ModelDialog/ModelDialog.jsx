import React from "react";
import PropTypes from "prop-types";
import { useState } from "react";
import { useEffect } from "react";
import { uniqueId } from "lodash";
import classNames from "classnames";
import "./dialog.less";
import { Dialog } from "@eds/vanilla";
import { useTranslation } from "react-i18next";

function Confirm(props) {
  const { title, content, onConfirm, onCancel } = props;
  const [isVisible, setIsVisible] = useState(false);

  const handleConfirm = () => {
    onConfirm && onConfirm();
    setIsVisible(false);
  };

  const handleCancel = () => {
    onCancel && onCancel();
    setIsVisible(false);
  };

  return (
    <ModelDialog
      isShow={isVisible}
      title={title}
      content={content}
      onSubmit={handleConfirm}
      onCancel={handleCancel}
    />
  );
}

Confirm.propTypes = {
  title: PropTypes.string,
  content: PropTypes.node,
  onConfirm: PropTypes.func.isRequired,
  onCancel: PropTypes.func.isRequired,
};

function ModelDialog(props) {
  const { t } = useTranslation();
  const {
    isShow,
    title,
    content,
    footer,
    onCancel,
    onSubmit,
    loading,
    fullscreen,
    style,
    extendBtn,
    className = "",
    okText = t("submit"),
    cancelText = t("cancel"),
  } = props;
  const [dialog, setDialog] = useState();
  const uid = uniqueId();

  const initModalDialog = () => {
    const dialogDOM = document.querySelectorAll(`#dialog${uid}`)[0];
    if (dialogDOM) {
      const edsdialog = new Dialog(dialogDOM);
      edsdialog.init();
      setDialog(edsdialog);
      // dialog.hide();
    }
  };

  const dialogShow = () => {
    if (isShow) {
      dialog && dialog.show();
    }
    if (!isShow) {
      dialog && dialog.hide();
    }
  };

  useEffect(() => {
    dialogShow();
  }, [isShow]);

  useEffect(() => {
    initModalDialog();
  }, []);

  return (
    <div
      className={classNames("model-dialog", fullscreen && "dialog-fullscreen", className)}
      id={`dialog${uid}`}
      data-type="simple"
    >
      <div className="content">
        {title ? (
          <div className="top">
            <div className="title">{title}</div>
            <div className="right">{extendBtn}<i className="icon icon-cross" title={t("close")} onClick={onCancel}></i></div>
          </div>
        ) : (
          <></>
        )}
        <div className="body" style={style}>
          {content}
          {loading ? (
            <div
              aria-live="polite"
              role="status"
              className="loading table-loading"
            ></div>
          ) : (
            ""
          )}
        </div>
        <div className="bottom">
          {footer ? (
            footer
          ) : (
            <>
              <button
                className={`btn ghost ${loading ? "disabled loading" : ""}`}
                onClick={onCancel}
              >
                {cancelText}
              </button>
              <button
                className={`btn primary ${loading ? "disabled loading" : ""}`}
                onClick={onSubmit}
              >
                {okText}
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  );
}

ModelDialog.propTypes = {
  title: PropTypes.string,
  content: PropTypes.object,
  footer: PropTypes.object,
  onCancel: PropTypes.func,
  onSubmit: PropTypes.func,
  loading: PropTypes.bool,
  fullscreen: PropTypes.bool,
};

ModelDialog.$Confirm = Confirm;

export default ModelDialog;
