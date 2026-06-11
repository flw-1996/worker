import React, { useState, useEffect } from "react";
import ReactDOM from "react-dom/client";
import PropTypes from "prop-types";
import { Dialog, Button, Loading } from "@dsi/react-eds";
// import "./dialog.less";
import { useTranslation } from "react-i18next";
import classNames from "classnames";

/**
 * 对话框
 * @param {*} props
 * @returns
 */
function Modal(props) {
  const {
    isShow,
    title,
    subtitle,
    content,
    footer,
    hideSubmitButton,
    hideCloseButton = false,
    onCancel,
    onSubmit,
    loading,
    fullscreen,
  } = props;
  const { t } = useTranslation();
  return (
    <Dialog
      className={classNames("model-dialog", fullscreen && "dialog-fullscreen")}
      show={isShow}
      title={title}
      subtitle={subtitle}
      fullscreen={fullscreen}
      hideCloseButton={hideCloseButton}
      bottom={
        hideSubmitButton ? (
          footer
        ) : (
          <Button loading={loading} primary onClick={() => onSubmit()}>
            {t("submit")}
          </Button>
        )
      }
      closeButtonLabel={t("cancel")}
      onClose={() => onCancel(false)}
    >
      <>
        {content}
        {loading && <Loading className="table-loading" />}
      </>
    </Dialog>
  );
}

Modal.propTypes = {
  isShow: PropTypes.bool,
  title: PropTypes.string,
  subtitle: PropTypes.string,
  content: PropTypes.oneOfType([PropTypes.object, PropTypes.string]),
  footer: PropTypes.object,
  hideSubmitButton: PropTypes.bool,
  hideCloseButton: PropTypes.bool,
  onCancel: PropTypes.func,
  onSubmit: PropTypes.func,
  loading: PropTypes.bool,
  fullscreen: PropTypes.bool,
};

/**
 * 确认框
 * @param {*} param0
 * @returns
 */
function Confirm({ title, content, onOk, onCancel }) {
  const { t } = useTranslation();
  const [isVisible, setIsVisible] = useState(true);

  const handleOk = () => {
    setIsVisible(false);
    onOk && onOk();
  };

  const handleCancel = () => {
    setIsVisible(false);
    onCancel && onCancel();
  };

  return (
    <Modal
      isShow={isVisible}
      title={title}
      content={content}
      hideSubmitButton={true}
      footer={
        <>
          <Button primary onClick={handleOk}>
            {t("confirm")}
          </Button>
        </>
      }
      onCancel={handleCancel}
    />
  );
}

Confirm.propTypes = {
  title: PropTypes.string,
  content: PropTypes.node,
  onOk: PropTypes.func,
  onCancel: PropTypes.func,
};

function ConfirmModal({ isVisible, title, content, onOk, onCancel }) {
  if (!isVisible) return null;

  return (
    <Confirm title={title} content={content} onOk={onOk} onCancel={onCancel} />
  );
}

ConfirmModal.propTypes = {
  isVisible: PropTypes.bool,
  title: PropTypes.string,
  content: PropTypes.node,
  onOk: PropTypes.func,
  onCancel: PropTypes.func,
};

// 工厂函数
Modal.$Confirm = (options) => {
  const container = document.createElement("div");
  document.body.appendChild(container);
  const root = ReactDOM.createRoot(container);

  const close = () => {
    root.unmount();
    container.remove();
  };

  root.render(
    <ConfirmModal
      isVisible={true}
      {...options}
      onOk={() => {
        options.onOk && options.onOk();
        close();
      }}
      onCancel={() => {
        options.onCancel && options.onCancel();
        close();
      }}
    />
  );
};

/**
 * 信息对话框
 * @param {*} options
 */
Modal.$Info = (options) => {
  const container = document.createElement("div");
  document.body.appendChild(container);
  const root = ReactDOM.createRoot(container);

  const close = () => {
    root.unmount();
    container.remove();
  };

  root.render(
    <Modal
      isShow={true}
      title={options.title}
      content={options.content}
      hideSubmitButton={true}
      hideCloseButton={true}
      footer={
        <Button primary onClick={close}>
          Ok
        </Button>
      }
    />
  );
};

export default Modal;
