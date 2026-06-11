import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    chatRecordContainer: css`
        margin: 0 auto;
        width: 75vw;
        height: 100%;
        font-family: ${token.fontFamily} !important;
        box-sizing: border-box;
        color: ${token.colorText} !important;
        background-color: ${token.colorBgLayout} !important;
        border-radius: ${token.borderRadius}px;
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

        .chat-records{
            display: flex;
            flex-direction: column;
            height: 100%;
            width: 100%;
            box-sizing: border-box;
            .chat-records-header {
                height: 80px;
                position: relative;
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
                flex-shrink: 0;
                
                color: ${token.pageHeaderTitleColor};
            }
            .chat-records-info {
                display: flex;
                flex:1;
                flex-direction: row;
                justify-content: flex-end;
                align-items: center;
                box-sizing: border-box;
                height: 90%;

                .v-divider {
                    border-color: ${token.colorBorder} !important;
                }

                .records-panel{
                    //border: 1px solid red;
                    display: flex;
                    flex-direction: column;
                    justify-content: space-between;
                    height: 100%;
                    width: 50%;
                    box-sizing: border-box;
                    overflow: hidden;

                    .h-divider {
                        width: 90%;
                        //height: 4%;
                        margin-top: 1%;
                        margin-bottom: 1%;
                        align-items: center;
                        justify-content: center;
                        box-sizing: border-box;
                        border-color: ${token.colorBorder} !important;
                    }

                    .chat-records-subheader {
                        height: 16px;
                        position: relative;
                        display: flex;
                        align-items: center;
                        font-size: 16px;
                        font-weight: 500;
                        line-height: 12px;
                        box-sizing: border-box;
                        user-select: none;
                        flex-shrink: 0;
                        width: 100%;
                        
                        color: ${token.colorText};

                        .ant-checkbox-wrapper {
                            height: 16px;
                            width: 16px;
                            display: flex;
                            align-items: center;
                            margin: 0;
                            -webkit-text-fill-color: initial;
                            pointer-events: auto;
                            
                            .ant-checkbox {
                                height: 100%;
                                display: flex;
                                align-items: center;
                                
                                span {
                                    height: 100%;
                                    display: flex;
                                    align-items: center;
                                    -webkit-text-fill-color: initial;
                                }
                            }
                        }

                        .chat-time {
                            height: 100%;
                            width: fit-content;
                            display: flex;
                            justify-content: flex-end;
                            align-items: center;
                            box-sizing: border-box;
                            padding-right: 50px;
                            margin-left: auto;
                            font-size: 14px
                        }


                        span {
                            height: 10px;
                            font-size: 10px;
                            position: sticky;
                            display: flex;
                            align-self: flex-end;
                        }
                    }

                    .chat-records-today{
                        height: 47%;
                        width: 100%;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }

                    .chat-records-week{
                        height: 47%;
                        width: 100%;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }

                    .chat-records-weekago{
                        height: 96%;
                        width: 100%;
                        //border: 1px solid red;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }
                    .chat-records-month{

                    }

                    .conversations{
                        padding: 5px 0;

                        li {
                            border: 1px solid ${token.colorBorder};
                            background-color: ${token.colorBgLayout};
                            border-radius: 5px !important;
                            transition: opacity 0.2s ease, border-style 0.2s ease, min-height 0.2s ease;
                            opacity: 0;
                            transform: translateX(-20px);
                            animation: slideInList 0.4s cubic-bezier(0.4, 0, 0.2, 1) forwards;
                            min-height: 40px;
                        }
                        
                        @keyframes slideInList {
                            to {
                                opacity: 1;
                                transform: translateX(0);
                            }
                        }
                        
                        li:nth-child(1) { animation-delay: 0.05s; }
                        li:nth-child(2) { animation-delay: 0.08s; }
                        li:nth-child(3) { animation-delay: 0.11s; }
                        li:nth-child(4) { animation-delay: 0.14s; }
                        li:nth-child(5) { animation-delay: 0.17s; }
                        li:nth-child(6) { animation-delay: 0.2s; }
                        li:nth-child(7) { animation-delay: 0.23s; }
                        li:nth-child(8) { animation-delay: 0.26s; }
                        li:nth-child(9) { animation-delay: 0.29s; }
                        li:nth-child(10) { animation-delay: 0.32s; }
                        li:nth-child(n+11) { animation-delay: 0.35s; }

                        .chat-title {
                            color: ${token.colorTextSecondary};
                            font-size: 13px;
                            overflow: hidden;
                            text-overflow: ellipsis;
                            white-space: nowrap;
                            flex: 1;
                            min-width: 0;
                            word-break: break-word;
                        }
                        
                        .chat-time-stamp {
                            flex-shrink: 0;
                            white-space: nowrap;
                        }

                        li:hover .chat-title {
                            color: #5B85D0;
                            opacity: 0.9;
                            white-space: normal;
                            overflow-y: auto;
                            max-height: 110px;
                            line-height: 1.5;
                            scrollbar-width: none;
                            -ms-overflow-style: none;
                        }
                        
                        li:hover .chat-title::-webkit-scrollbar {
                            display: none;
                        }

                        li:hover {
                            opacity: 0.9;
                            border-color: ${token.colorBorderSecondary};
                            border-style: dashed;
                            cursor: pointer;
                            height: auto;
                            max-height: 200px;
                        }
                        
                        &.batch-mode {
                            li:hover {
                                height: auto;
                                max-height: none;
                            }
                            
                            li:hover .chat-title {
                                white-space: nowrap;
                                overflow: hidden;
                                text-overflow: ellipsis;
                                max-height: none;
                            }
                            
                            li[class*="-item-disabled"] {
                                cursor: pointer !important;
                                opacity: 1 !important;
                                
                                [class*="-label"] {
                                    color: inherit !important;
                                }
                            }
                        }
                        
                        .ant-checkbox-wrapper {
                            height: 100%;
                            display: flex;
                            align-items: center;
                        }
                    }
                }
            }
        }
    `,
    loading: css`
        color: ${token.colorTextQuaternary} !important;
    `,
    centerLoading: css`
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
        height: 100%;
    `,
    batchButtons: css`
        display: flex;
        gap: 8px;
        margin-left: auto;
        padding-right: 10px;
        height: 36px;
        
        @keyframes gradient-shift {
            0% { background-position: 0% center; }
            100% { background-position: 200% center; }
        }
        
        button {
            border: 1px solid transparent !important;
            background: ${token.primaryGradient};
            background-size: 100% auto !important;
            height: 36px !important;
            line-height: 34px !important;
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
            
            &.ant-btn-color-dangerous {
                background: transparent !important;
                border: 1px solid ${token.colorBorder} !important;
                
                span {
                    color: ${token.colorText} !important;
                    -webkit-text-fill-color: ${token.colorText} !important;
                }
                
                &:not(:disabled) {
                    border: 1px solid #ff4d4f !important;
                    
                    span {
                        color: #ff4d4f !important;
                        -webkit-text-fill-color: #ff4d4f !important;
                    }
                }
                
                &:hover:not(:disabled) {
                    background: transparent !important;
                    border: 1px solid #ff4d4f !important;
                    transform: translateY(-2px) !important;
                    box-shadow: 0 4px 12px rgba(255, 77, 79, 0.3) !important;
                    
                    span {
                        color: #ff4d4f !important;
                        -webkit-text-fill-color: #ff4d4f !important;
                    }
                }
                
                &:active:not(:disabled) {
                    transform: translateY(0) !important;
                    box-shadow: 0 2px 6px rgba(255, 77, 79, 0.2) !important;
                }
            }
        }
    `,
    }
})