import { createStyles } from "antd-style";

export const useConnectionListStyles = createStyles(({ token, css }) => ({
  container: css`
    margin: 0 auto;
    width: 75vw;
    overflow: auto;
    scrollbar-width: none;
    animation: slideInFromRight 0.35s ease-out forwards;
    @keyframes slideInFromRight {
      from { opacity: 0; transform: translateX(30px); }
      to { opacity: 1; transform: translateX(0); }
    }
    .page-header {
      height: 80px;
      display: flex;
      align-items: center;
      gap: 16px;
      font-size: 18px;
      font-weight: 600;
      margin-bottom: 24px;
      border-bottom: 1px solid ${token.colorBorder};
            color: ${token.pageHeaderTitleColor};
    }
  `,

  headerActions: css`
    position: absolute;
    right: 20px;
    display: flex;
    align-items: center;
    gap: 8px;
    button {
      height: 36px !important;
      line-height: 34px !important;
    }
    .ant-input-affix-wrapper { display: flex; align-items: center; }
    .ant-input-affix-wrapper input { line-height: 1; }
    @keyframes gradient-shift {
      0% { background-position: 0% center; }
      100% { background-position: 200% center; }
    }

    button:not(.ant-btn-default) {
      border: 1px solid transparent !important;
      background: ${token.primaryGradient};
      background-size: 100% auto !important;
      transition: transform 0.2s ease, box-shadow 0.2s ease !important;
      span {
        color: white !important;
        -webkit-text-fill-color: white !important;
        background: none !important;
        -webkit-background-clip: unset !important;
        background-clip: unset !important;
      }
      &:hover {
        background: ${token.primaryGradient} !important;
        background-size: 100% auto !important;
        border: 1px solid transparent !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
      }
      &:active {
        transform: translateY(0) !important;
        box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
      }
    }
  `,

  backBtn: css`
    background: rgba(59, 130, 246, 0.1) !important;
    border: 1px solid rgba(59, 130, 246, 0.3) !important;
    border-radius: 16px !important;
    padding: 0 12px !important;
    height: 28px !important;
    line-height: 26px !important;
    font-size: 12px !important;
    animation: pulse-glow 2s ease-in-out infinite;
    span {
      color: ${token.colorText} !important;
      -webkit-text-fill-color: ${token.colorText} !important;
      background: none !important;
      -webkit-background-clip: unset !important;
      background-clip: unset !important;
    }
    @keyframes pulse-glow {
      0%, 100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.2); }
      50% { box-shadow: 0 0 8px 2px rgba(59, 130, 246, 0.3); }
    }
    &:hover {
      background: rgba(59, 130, 246, 0.2) !important;
      border-color: #3b82f6 !important;
      transform: translateY(-1px) !important;
      animation: none !important;
    }
  `,

  connCardGrid: css`
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    max-width: 980px;
    margin: 0 auto;
  `,

  connCard: css`
    position: relative;
    min-height: 180px;
    border-radius: 12px;
    border: 1px solid rgba(128, 128, 128, 0.12);
    background: ${token.colorBgLayout};
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    overflow: hidden;
    cursor: pointer;
    transition: all 0.3s ease;
    opacity: 0;
    animation: slideUp 0.4s ease-out 0.3s forwards;

    @keyframes slideUp {
      from { opacity: 0; transform: translateY(20px); }
      to { opacity: 1; transform: translateY(0); }
    }

    &::before {
      content: '';
      position: absolute;
      top: 0; left: 0;
      width: 25%; height: 25%;
      background: linear-gradient(135deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
      background-size: 200% 200%;
      animation: grad 5s linear infinite;
      z-index: 2;
      clip-path: polygon(0 0, 100% 0, 100% 2px, 2px 2px, 2px 100%, 0 100%);
    }
    &::after {
      content: '';
      position: absolute;
      bottom: 0; right: 0;
      width: 25%; height: 25%;
      background: linear-gradient(315deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
      background-size: 200% 200%;
      animation: grad 5s linear infinite reverse;
      z-index: 2;
      clip-path: polygon(100% 100%, 0 100%, 0 calc(100% - 2px), calc(100% - 2px) calc(100% - 2px), calc(100% - 2px) 0, 100% 0);
    }
    @keyframes grad {
      0% { background-position: 0% 0%; }
      100% { background-position: 200% 200%; }
    }

    &:hover {
      transform: translateY(-6px);
      box-shadow: 0 12px 32px rgba(102, 126, 234, 0.15);
      border-color: rgba(102, 126, 234, 0.3);
    }

    .conn-top-bar {
      height: 10px;
      background: ${token.colorBgContainer};
    }
    .conn-body {
      padding: 16px 24px 52px;
    }
    .conn-title {
      font-size: 16px;
      font-weight: 500;
      color: ${token.colorTextDefineAgentName};
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      user-select: none;
    }
    .conn-host {
      font-size: 13px;
      color: ${token.colorTextDefineAgentDesc};
      margin-top: 6px;
      user-select: none;
    }
    .conn-meta {
      font-size: 12px;
      color: ${token.colorTextTertiary};
      margin-top: 4px;
      user-select: none;
    }
    .conn-actions {
      position: absolute;
      bottom: 0; left: 12px;
      display: flex;
      gap: 4px;
      z-index: 3;
    }
    .conn-action-btn {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      background: transparent;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.3s ease;
      .anticon { color: ${token.colorTextTertiary}; font-size: 16px; transition: color 0.2s; }
      &:hover { transform: scale(1.1); .anticon { color: #667eea; } }
      &.danger:hover { .anticon { color: #f85149; } }
    }
  `,

  emptyTip: css`
    color: #888;
    grid-column: 1 / -1;
    text-align: center;
    padding-top: 60px;
  `,

  modalFormWrap: css`
    .ant-modal-content { width: 520px; }
    .ant-input,
    .ant-input-password,
    .ant-input-number,
    .ant-input-affix-wrapper,
    .ant-select-selector,
    .ant-input-number-input {
      background-color: ${token.colorBgContainer} !important;
    }
    .ant-input-affix-wrapper,
    .ant-select-selector,
    .ant-input-number {
      height: 32px !important;
      min-height: 32px !important;
      line-height: 30px !important;
    }
    .ant-input-affix-wrapper input.ant-input {
      height: 100% !important;
      line-height: 30px !important;
    }
    .ant-input-number-handler-wrap { background-color: ${token.colorBgContainer} !important; }
    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active {
      -webkit-box-shadow: 0 0 0 1000px ${token.colorBgContainer} inset !important;
      -webkit-text-fill-color: ${token.colorText} !important;
    }
  `,
}));
