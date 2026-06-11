import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {

    return {
        notificationIconStyle: css`
            font-size: 24px !important;
            transform: scale(0.7) !important;
            animation: colorGradient 3s linear infinite !important;
            transition: transform 0.3s ease !important;
            cursor: pointer !important;
            
            &:hover {
                transform: scale(0.84) !important;
            }
            
            @keyframes colorGradient {
                0% {
                    color: #065eeb;
                }
                25% {
                    color: #6c9ff7;
                }
                50% {
                    color: #56dcfe;
                }
                75% {
                    color: #a9b6f8;
                }
                100% {
                    color: #065eeb;
                }
            }
        `,

        sysPanelContainer: css`
            padding: 16px;
            width: 280px;
            display: flex;
            flex-direction: column;
            gap: 12px;
            height: 100%;
            box-sizing: border-box;
            //background: ${token.colorBgLayout} !important;
            border-radius: 8px;

            > div:first-child {
                flex: 1;
                overflow-y: auto;
            }
        `,

        sysPanel: css`
            box-sizing: border-box;
            display: flex;
            flex-direction: column;
            position: relative;
            bottom: 0;
            overflow-y: auto;
            height: 100%;
            
            @keyframes gradient-shift {
                0% {
                    background-position: 0% center;
                }
                100% {
                    background-position: 200% center;
                }
            }
            `,

            sysPanelSetting: css`
                flex: 1; 
                display: flex;
                flex-direction: column;
                overflow: hidden;
                box-sizing: border-box;

                .sysPanelTop {
                    font-size: 18px;
                    color: ${token.colorText} !important;
                    display: flex;
                    align-items: center;
                    padding: 1px;
                    height: 25px;
                    box-sizing: border-box;

                    .sysPanelTitle {
                        color: ${token.colorText} !important;
                        width: 97%;
                    }

                    .syspanelClose {
                        color: ${token.colorText} !important;
                        font-family: "Ericsson Icons"!important;
                        font-style: normal;
                        cursor: pointer;
                        opacity: .9;
                        //float: left;
                    }
                }
            `,

            sysPanelContent: css`
                display: flex;
                flex-direction: column;
                width: 100%;
                flex: 1; 
                overflow-y: auto;
                box-sizing: border-box;

                .profile {
                    width: 100%;
                    height: 50px;
                    display: flex;
                    flex-direction: row;
                    justify-content: space-between;
                    padding: 0 85px;
                    align-items: center;
                    color: ${token.colorText} !important;

                    .icon {
                    font-size: 50px;
                    }

                    .username {
                    font-size: 16px;
                    }
                }

                .content {
                    width: 100%;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    color: ${token.colorText} !important;

                    .setting {
                    font-size: 20px;
                    font-weight: 600;
                    height: 50px;
                    width: 100%;
                    align-items: center;
                    display: flex;
                    justify-content: center;
                    margin-top: 20px;
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 25%, #667eea 50%, #764ba2 75%, #667eea 100%);
                    background-size: 200% auto;
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                    animation: gradient-shift 3s linear infinite;
                    }
                    
                    @keyframes gradient-shift {
                        0% {
                            background-position: 0% center;
                        }
                        100% {
                            background-position: 200% center;
                        }
                    }

                    .sysItem {
                        font-size: 16px;
                        height: 50px;
                        width: 100%;
                        align-items: center;
                        display: flex;
                        padding: 0 20px;
                        box-sizing: border-box;
                        justify-content: space-between;
                        border-radius: 8px;
                        margin-bottom: 10px;

                    .setting-tools {
                        width: 100%;
                        display: flex;
                        flex-direction: row;
                        justify-content: space-between;
                        align-items: center;
                        box-sizing: border-box;
                        padding: 15px; /* 减小 padding */
                        //gap: 2%;

                        .left {
                        width: 40%;
                        }

                        .right {
                        border: none;
                        color: ${token.colorText} !important;
                        width: 50%;

                        label span:after {
                            color: transparent;
                        }

                        .select .btn {
                            background-color: ${token.colorBgLayout} !important;
                            border: 1px solid ${token.colorBorder} !important;
                            color: ${token.colorText} !important;
                        }
                        }
                    }
                    }
                }

                .bottom {
                    width: 100%;
                    height: 40px;
                    color: ${token.colorText} !important;
                    padding: 0 10px;
                    //padding-bottom: 10px;
                    box-sizing: border-box;
                    margin-top: auto;
                    background-color: inherit;
                    //display: flex-end;

                    .btn {
                        background-color: ${token.colorPrimaryBg} !important;
                        border: 1px solid ${token.colorBorder} !important;
                        color: ${token.colorText} !important;
                        justify-content: center;
                        align-items: center;
                        width: 100%;
                    }
                    .btn:hover {
                        background-color: ${token.colorPrimaryBgHover} !important;
                        color: ${token.colorText} !important;
                    }
                }
            `,

        elogo: css`
            font-size: 50px;
            padding-top: 50px;
            margin-left: 50px;
            width: 200px;
            color: ${token.colorText} !important;
            `,

        sysLanguage: css`
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 8px;
            font-family: ${token.fontFamily} !important;

            .language-label {
                font-size: 14px;
                font-weight: 400;
                color: ${token.colorText} !important;
            }

            .language-switch {
                display: flex;
                gap: 8px;
            }
        `,

        sysTheme: css`
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 8px;
            font-family: ${token.fontFamily} !important;

            .theme-label {
                font-size: 14px;
                font-weight: 400;
                color: ${token.colorText} !important;
            }

            .theme-row {
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
            }
        `,

        themeBox: css`
            width: 24px;
            height: 24px;
            border-radius: 4px;
            cursor: pointer;
            border: 1px solid ${token.colorBorder};
            transition: all 0.3s ease;

            &:hover {
                transform: scale(1.05);
            }
        `,

        themeBoxActive: css`
            border: 2px solid ${token.colorPrimary} !important;
            box-shadow: 0 0 8px ${token.colorPrimary};
        `,

        languageBox: css`
            width: 32px;
            height: 24px;
            border-radius: 4px;
            cursor: pointer;
            border: 1px solid ${token.colorBorder};
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            font-weight: 500;
            color: ${token.colorText};
            background: ${token.colorBgContainer};

            &:hover {
                transform: scale(1.05);
                border-color: ${token.colorPrimary};
            }
        `,

        languageBoxActive: css`
            border: 2px solid ${token.colorPrimary} !important;
            box-shadow: 0 0 8px ${token.colorPrimary};
            color: ${token.colorPrimary} !important;
        `,

        userInfo: css`
            display: flex;
            align-items: center;
            gap: 8px;
            padding-bottom: 8px;
            font-family: ${token.fontFamily} !important;

            .user-avatar {
                width: 32px;
                height: 32px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #fff;
                font-size: 12px;
                font-weight: 300;
                flex-shrink: 0;

                i {
                    transition: transform 0.3s ease !important;
                    transform: scale(1.2) !important;
                }

                &:hover i {
                    transform: scale(1.3) !important;
                }
            }

            .user-name {
                font-size: 14px;
                font-weight: 400;
                color: ${token.colorText} !important;
            }

            .notification {
                font-size: 14px;
                font-weight: 400;
                color: ${token.colorText} !important;
            }
        `,

        notificationIcon: css`
            width: 26px !important;
            height: 26px !important;
            font-size: 26px !important;
            cursor: pointer !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            line-height: 1 !important;
        `,

        logoutBtn: css`
            @keyframes gradientShift {
                0% {
                    background-position: 0% center;
                }
                100% {
                    background-position: 200% center;
                }
            }
            font-family: ${token.fontFamily} !important;
            height: 32px !important;
            font-size: 14px !important;
            font-weight: 400 !important;
            border-radius: 6px !important;
            border: 1px solid transparent !important;
            background: ${token.primaryGradient} !important;
            background-size: 200% auto !important;
            animation: gradientShift 10s linear infinite !important;
            color: white !important;
            transition: all 0.3s ease !important;
            flex-shrink: 0;

            i {
                font-size: 16px !important;
            }

            &:hover {
                animation: gradientShift 1s linear infinite !important;
                box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
                transform: scale(1.02) !important;
            }
        `,

    };
});
