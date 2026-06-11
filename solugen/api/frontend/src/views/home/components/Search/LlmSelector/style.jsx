import { createStyles } from 'antd-style';

export const useStyles = createStyles(({ token, css }) => {
  return {
    llmModal: css`
      .ant-modal-content {
        background: ${token.colorBgLayout};
      }
      
      .ant-modal-header {
        background: ${token.colorBgLayout};
        border-bottom: 1px solid ${token.colorBorder};
        padding: 1px 24px 16px 24px;
        
        .ant-modal-title {
          font-weight: 420;
        }
      }
      
      .ant-modal-body {
        background: ${token.colorBgLayout};
        padding: 16px 24px;
      }
    `,
    
    modalTitle: css`
      display: flex;
      align-items: center;
    `,
    
    modalTitleIcon: css`
      font-size: 22px;
    `,
    
    modalTitleText: css`
      margin-left: 10px;
    `,
    
    modalContent: css`
      max-height: 400px;
      overflow-y: auto;
      
      scrollbar-width: thin;
      scrollbar-color: ${token.colorFillSecondary} transparent;
      
      &::-webkit-scrollbar {
        width: 6px;
      }
      
      &::-webkit-scrollbar-track {
        background: transparent;
      }
      
      &::-webkit-scrollbar-thumb {
        background: ${token.colorFillSecondary};
        border-radius: 3px;
      }
    `,
    
    llmGrid: css`
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    `,
    
    llmCard: css`
      padding: 16px;
      border: 1px solid ${token.colorBorder};
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.3s;
      background: ${token.colorBgContainer};
      
      &:hover {
        border-color: ${token.colorPrimary};
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
      }
      
      &.selected {
        background-color: ${token.colorBgTextHover};
        border-color: ${token.colorPrimary};
      }
    `,
    
    llmLabel: css`
      color: ${token.colorText};
      font-family: ${token.fontFamily};
      font-size: 14px;
      
      &.selected {
        font-weight: bold;
      }
    `,
    
    llmTokens: css`
      color: ${token.colorTextSecondary};
      font-size: 12px;
      margin-top: 4px;
    `,
  };
});
