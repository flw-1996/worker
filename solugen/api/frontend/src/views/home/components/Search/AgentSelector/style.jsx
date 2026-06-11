import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    agentSelectorWrapper: css`
      
    `,
    
    agentModal: css`
      .ant-modal-content {
        background: ${token.colorBgLayout};
        border-radius: 16px;
        overflow: hidden;
      }
      
      .ant-modal-header {
        background: ${token.colorBgLayout};
        border-bottom: 1px solid ${token.colorBorder};
        padding: 16px 24px;
        
        .ant-modal-title {
          font-weight: 600;
          font-size: 16px;
          font-family: ${token.fontFamily};
          color: ${token.colorText};
        }
      }
      
      .ant-modal-body {
        background: ${token.colorBgLayout};
        padding: 12px 24px 20px 24px;
      }
      
      .agent-card {
        position: relative;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        background: ${token.colorBgLayout};
        border: 1px solid rgba(128, 128, 128, 0.12);
        border-radius: 12px;
        overflow: hidden;
        cursor: pointer;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        height: 100px;
        display: flex;
        flex-direction: column;
        box-sizing: border-box;
        margin-top: 5px;
        
        &:nth-child(4n+1) { background: ${token.agentCardBg1}; }
        &:nth-child(4n+2) { background: ${token.agentCardBg2}; }
        &:nth-child(4n+3) { background: ${token.agentCardBg3}; }
        &:nth-child(4n)   { background: ${token.agentCardBg4}; }
        
        .card-header {
          height: 6px;
          position: relative;
          background: ${token.colorBgContainer};
        }
        
        .card-body {
          padding: 10px 12px;
          flex: 1;
          display: flex;
          align-items: center;
          
          .card-meta {
            display: flex;
            align-items: center;
            gap: 12px;
            
            .card-avatar {
              background: linear-gradient(135deg, #3f60f4 0%, #6d7c9d 30%, #baa7ef 60%, #764ba2 100%);
              font-weight: 600;
              width: 38px;
              height: 38px;
              flex-shrink: 0;
              transition: transform 0.4s ease;
            }
            
            .card-content {
              flex: 1;
              min-width: 0;
              
              .card-title {
                color: ${token.agentCardTextColor || token.colorText};
                font-family: ${token.fontFamily};
                font-size: 14px;
                font-weight: 600;
                margin-bottom: 3px;
                line-height: 1.3;
              }
              
              .card-description {
                color: ${token.agentCardTextColor || token.colorTextSecondary};
                font-family: ${token.fontFamily};
                font-size: 11px;
                line-height: 1.4;
                word-break: break-word;
                display: -webkit-box;
                -webkit-line-clamp: 2;
                -webkit-box-orient: vertical;
                overflow: hidden;
              }
            }
          }
        }
        
        &::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          width: 100%;
          height: 2px;
          background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
          background-size: 200% auto;
          transform: scaleX(0);
          transform-origin: center center;
          transition: transform 0.4s ease;
          will-change: transform;
          z-index: 1;
        }
        
        @keyframes bounce {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-4px); }
        }
        
        &:hover {
          transform: translateY(-4px);
          box-shadow: 0 10px 24px rgba(102, 126, 234, 0.18);
          border-color: rgba(102, 126, 234, 0.3);
          
          &::before {
            transform: scaleX(1);
            animation: gradient-shift 2s linear infinite;
          }
          
          .card-avatar {
            animation: bounce 0.5s ease;
          }
        }
        
        &.selected {
          border-color: #764ba2;
          box-shadow: 0 0 0 2px rgba(118, 75, 162, 0.25);
          background: linear-gradient(135deg, rgba(102, 126, 234, 0.08) 0%, rgba(118, 75, 162, 0.08) 100%) !important;
          
          &::before {
            transform: scaleX(1);
            animation: gradient-shift 2s linear infinite;
          }
          
          .card-title {
            color: #764ba2 !important;
          }
        }
      }
      
      @keyframes gradient-shift {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
      }
    `,
    
    customTabs: css`
      .ant-tabs-nav {
        margin-bottom: 16px;
      }
      
      .ant-tabs-nav::before {
        border-bottom: none !important;
      }
      
      .ant-tabs-tab {
        padding: 8px 20px;
        font-size: 15px;
        font-weight: 500;
        color: ${token.colorTextSecondary};
        transition: all 0.3s ease;
        border-radius: 8px 8px 0 0;
        
        &:hover {
          color: ${token.colorText};
          background: ${token.colorBgTextHover};
        }
      }
      
      .ant-tabs-tab-active {
        .ant-tabs-tab-btn {
          color: #764ba2 !important;
          font-weight: 600;
        }
      }
      
      .ant-tabs-ink-bar {
        display: block !important;
        height: 3px !important;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%) !important;
        border-radius: 3px 3px 0 0;
      }
    `,
    
    tabContent: css`
      max-height: 400px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 4px;
      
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
    
    agentGrid: css`
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 4px;
    `,
    
    promptDescription: css`
      white-space: pre-wrap;
      word-break: break-word;
    `,
    
    tooltipTitle: css`
      font-weight: bold;
      margin-bottom: 8px;
      font-size: 16px;
    `,
    
    tooltipDescription: css`
      margin-bottom: 8px;
      font-size: 14px;
    `,
    
    tooltipPrompt: css`
      font-size: 12px;
      color: #d9d9d9;
      white-space: pre-wrap;
      word-break: break-word;
    `
  };
});
