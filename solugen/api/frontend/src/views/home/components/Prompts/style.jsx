import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    agentContainer: css`
        margin: 0 auto;
        width: 75vw;
        height: calc(100vh - 120px);
        overflow-y: auto;
        scrollbar-width: none;
        &::-webkit-scrollbar { display: none; }
        animation: slideInFromRight 0.35s ease-out forwards;
        
        @keyframes slideInFromRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .agent-header {
            height: 80px;
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            font-size: 18px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${token.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin-bottom: 24px;
            border-bottom: 1px solid ${token.colorBorder};
            color: ${token.pageHeaderTitleColor};
        }

        .agent-flex {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            max-width: 980px;
            margin: 0 auto;

            .ant-card {
                position: relative;
                transition: all 0.3s ease;
                background: ${token.colorBgLayout};
                border: 1px solid rgba(128, 128, 128, 0.12);
                border-radius: 12px;
                overflow: hidden;
                min-height: 220px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
                opacity: 0;
                
                @keyframes slideUp {
                    from { opacity: 0; transform: translateY(30px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                
                @keyframes slideLeft {
                    from { opacity: 0; transform: translateX(30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes slideRight {
                    from { opacity: 0; transform: translateX(-30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes scaleIn {
                    from { opacity: 0; transform: scale(0.85); }
                    to { opacity: 1; transform: scale(1); }
                }
                
                &:nth-child(4n+1) { 
                    animation: slideUp 0.4s ease-out 0.4s forwards;
                    background: ${token.agentCardBg1};
                }
                &:nth-child(4n+2) { 
                    animation: slideLeft 0.4s ease-out 0.45s forwards;
                    background: ${token.agentCardBg2};
                }
                &:nth-child(4n+3) { 
                    animation: scaleIn 0.4s ease-out 0.5s forwards;
                    background: ${token.agentCardBg3};
                }
                &:nth-child(4n) { 
                    animation: slideRight 0.4s ease-out 0.55s forwards;
                    background: ${token.agentCardBg4};
                }
                
                @keyframes gradient-shift {
                    0% {
                        background-position: 0% center;
                    }
                    100% {
                        background-position: 200% center;
                    }
                }
                
                &::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(135deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite;
                    z-index: 2;
                    clip-path: polygon(0 0, 100% 0, 100% 2px, 2px 2px, 2px 100%, 0 100%);
                }
                
                &::after {
                    content: '';
                    position: absolute;
                    bottom: 0;
                    right: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(315deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite reverse;
                    z-index: 2;
                    clip-path: polygon(100% 100%, 0 100%, 0 calc(100% - 2px), calc(100% - 2px) calc(100% - 2px), calc(100% - 2px) 0, 100% 0);
                }
                
                @keyframes bounce {
                    0%, 100% { transform: translateY(0); }
                    50% { transform: translateY(-8px); }
                }
                
                &:hover {
                    transform: translateY(-6px);
                    box-shadow: 0 12px 32px rgba(102, 126, 234, 0.15);
                    border-color: rgba(102, 126, 234, 0.3);
                }
                
                .card-header {
                    height: 10px;
                    background: ${token.colorBgContainer};
                }

                .ant-card-body {
                    padding: 24px 24px 47px;
                }
                
                .floating-actions {
                    position: absolute;
                    bottom: 0px;
                    left: 12px;
                    display: flex;
                    gap: 8px;
                    z-index: 3;
                    
                    .floating-btn {
                        width: 36px;
                        height: 36px;
                        border-radius: 50%;
                        background: transparent;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        
                        .anticon {
                            color: ${token.colorTextTertiary};
                            font-size: 16px;
                            transition: all 0.2s ease;
                        }
                        
                        &:hover {
                            transform: scale(1.1);
                            
                            .anticon {
                                color: #667eea;
                            }
                        }
                    }
                }
                
                .card-public-label {
                    position: absolute;
                    top: 16px;
                    right: 16px;
                    padding: 4px 10px;
                    background: transparent;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    border-radius: 12px;
                    z-index: 3;
                    font-size: 11px;
                    color: ${token.pageHeaderTitleColor};
                    font-weight: 500;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                    letter-spacing: 0.5px;
                    
                    &.pending {
                        background-color: #faad14;
                        color: #fff;
                        border-color: #faad14;
                    }
                    
                    &.rejected {
                        background-color: #ff4d4f;
                        color: #fff;
                        border-color: #ff4d4f;
                    }
                }
            }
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
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
      
      button {
        border: 1px solid transparent !important;
        background: ${token.primaryGradient};
        background-size: 100% auto !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        span {
          width: 100% !important;
          height: 100% !important;
          display: flex !important;
          align-items: center !important;
          justify-content: center !important;
          text-align: center;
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
        
        &.delete-btn {
          background: transparent !important;
          border: 1px solid ${token.colorBorder} !important;
          animation: none !important;
          
          &:hover {
            background: transparent !important;
            border: 1px solid #ff4d4f !important;
            animation: none !important;
            
            span {
              color: #ff4d4f !important;
              -webkit-text-fill-color: #ff4d4f !important;
            }
          }
          
          span {
            color: ${token.colorText} !important;
            -webkit-text-fill-color: ${token.colorText} !important;
          }
        }
        
        &.delete-active {
          background: transparent !important;
          border: 1px solid #ff4d4f !important;
          animation: none !important;
          
          &:hover {
            background: transparent !important;
            border: 1px solid #ff4d4f !important;
            animation: none !important;
          }
          
          span {
            color: #ff4d4f !important;
            -webkit-text-fill-color: #ff4d4f !important;
          }
        }
      }
    `,
    pendingBadge: css`
      position: absolute;
      top: 16px;
      right: 16px;
      background-color: #faad14;
      color: #fff;
      padding: 4px 10px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 500;
      z-index: 10;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    `,
    cardContent: css`
      display: flex;
      flex-direction: column;
      margin-top: 14px;
      width: 100%;
    `,
    cardTitle: css`
      font-size: 16px;
      font-weight: 500;
      color: ${token.colorTextDefineAgentName};
      white-space: nowrap;
      width: 100%;
      user-select: none;
    `,
    cardDescription: css`
      max-height: 66px;
      overflow: hidden;
      text-overflow: ellipsis;
      font-size: 13px;
      line-height: 1.2;
      color: ${token.colorTextDefineAgentDesc};
      white-space: pre-wrap;
      width: 100%;
      margin-top: 12px;
    `,
    cardDivider: css`
      position: absolute;
      bottom: 41px;
      left: 20px;
      right: 20px;
      margin: 5px 0;
      opacity: 0.5;
      width: auto;
    `,
    modalLabel: css`
      display: block;
      margin-bottom: 8px;
      font-weight: 500;
    `,
    modalItemsHeader: css`
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    `,
    modalItemRow: css`
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    `,
    modalItemContent: css`
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 4px;
      width: 100%;
    `,
    modalItemLabel: css`
      font-size: 12px;
      color: #888;
    `,
    removeIcon: css`
      color: red;
      font-size: 20px;
      cursor: pointer;
      margin-top: 24px;
    `,
    detailModal: css`
      display: flex;
      flex-direction: column;
      gap: 16px;
    `,
    detailTitle: css`
      margin: 0;
    `,
    detailSectionTitle: css`
      font-size: 16px;
      font-weight: bold;
      margin-bottom: 4px;
    `,
    detailContent: css`
      white-space: pre-wrap;
      background-color: ${token.colorBgContainer};
      padding: 12px;
      border-radius: 4px;
    `,
    modalContainer: css`
      display: flex;
      flex-direction: column;
      gap: 16px;
    `,
    modalTitle: css`
      margin: 0;
    `,
    modalSections: css`
      display: flex;
      flex-direction: column;
      gap: 12px;
    `,
    modalSectionTitle: css`
      font-size: 16px;
      font-weight: bold;
      margin-bottom: 4px;
    `,
    modalPromptContent: css`
      white-space: pre-wrap;
      line-height: 2;
      padding-left: 1em;
    `,
    
    customInput: css`
      background: ${token.colorBgLayout} !important;
      border-color: #d9d9d9 !important;
      font-size: 12px !important;
      
      & textarea {
        font-size: 12px !important;
      }
    `,
    
    customSelect: css`
      & .ant-select-selector {
        background: ${token.colorBgLayout} !important;
        border-color: #d9d9d9 !important;
      }
    `,
    
    addPromptBtn: css`
      /* 样式已在 headerActions 中定义 */
    `,
    
    modalOkBtn: css`
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
      
      &.ant-btn-primary {
        border: 1px solid transparent !important;
        background: ${token.primaryGradient} !important;
        background-size: 200% auto !important;
        animation: gradient-shift 10s linear infinite !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        span {
          width: 100% !important;
          height: 100% !important;
          display: flex !important;
          align-items: center !important;
          justify-content: center !important;
          color: white !important;
          -webkit-text-fill-color: white !important;
          background: none !important;
          -webkit-background-clip: unset !important;
          background-clip: unset !important;
        }
        
        &:hover {
          background: ${token.primaryGradient} !important;
          background-size: 200% auto !important;
          animation: gradient-shift 1s linear infinite !important;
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
    
    deleteModeBtn: css`
      border: 1px solid #4762f9 !important;
      color: #4762f9 !important;
      
      .anticon {
        color: #4762f9 !important;
      }
      
      &:hover {
        border-color: #4762f9 !important;
        color: #4762f9 !important;
        background: transparent !important;
        
        .anticon {
          color: #4762f9 !important;
        }
      }
    `,
    
    headerDeleteBtn: css`
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      
      .ant-btn-icon {
        margin-inline-end: 8px !important;
      }
    `
  }
})
