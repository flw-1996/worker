import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {

    return {

        leftNavPanel: css`
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(6px); }
                to { opacity: 1; transform: translateY(0); }
            }
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            padding: 12px 8px;
            box-sizing: border-box;
            background-color: ${token.leftNavBgColor};
            
            .menuItem {
                width: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
                margin-bottom: 2px;
                user-select: none;

                a {
                    width: 100%;
                    height: 38px;
                    display: flex;
                    align-items: center;
                    justify-content: flex-start;
                    gap: 12px;
                    padding: 0 12px;
                    border-radius: 8px;
                    background: transparent;
                    color: ${token.leftNavFontColor || token.colorText};
                    text-decoration: none;
                    font-family: ${token.fontFamily} !important;
                    font-size: 13.5px;
                    font-weight: 420;
                    cursor: pointer;
                    position: relative;
                    transition: transform 0.2s cubic-bezier(0.4, 0, 0.2, 1);
                    outline: none;
                    border: none;
                    
                    &:has(i:only-child) {
                        justify-content: center;
                        padding: 0;
                    }

                    i {
                        width: 20px;
                        height: 20px;
                        font-size: 18px;
                        flex-shrink: 0;
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                        line-height: 1;
                        transition: transform 0.2s ease;
                    }
                    
                    span {
                        flex: 1;
                        overflow: hidden;
                        text-overflow: ellipsis;
                        white-space: nowrap;
                    }

                    &:hover {
                        background: ${token.primaryGradient};
                        background-size: 200% auto;
                        color: white;
                        opacity: 1;
                        
                        i {
                            transform: scale(1.1);
                        }
                    }
                    
                    @keyframes gradient-shift {
                        0% {
                            background-position: 0% center;
                        }
                        100% {
                            background-position: 200% center;
                        }
                    }

                    &.active {
                        font-weight: 700;
                        color: white;
                        background: ${token.primaryGradient};
                        background-size: 200% auto;
                        opacity: 1;
                        
                        &::before {
                            content: '';
                            position: absolute;
                            left: -8px;
                            width: 3px;
                            height: 24px;
                            background: ${token.primaryGradient};
                            border-radius: 0 2px 2px 0;
                            opacity: 1;
                        }
                    }
                    
                    @keyframes gradient-shift-vertical {
                        0% {
                            background-position: center 0%;
                        }
                        100% {
                            background-position: center 200%;
                        }
                    }
                }
            }



            .newChat {
                a {
                    font-weight: 500;
                    font-size: 12px;
                    font-family: 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
                    letter-spacing: 0.3px;
                    opacity: 1 !important;
                    
                    &:has(span) {
                        color: ${token.leftNavFontColor || token.colorText};
                    }
                }
            }

            .collapse {
                &::before {
                    display: none !important;
                }
                justify-content: flex-end;
                margin-bottom: 6px;
            }
            
            .collapse a {
                position: relative;
                text-decoration: none;
                width: 24px !important;
                height: 24px !important;
                min-width: 24px;
                padding: 0 !important;
                border-radius: 50% !important;
                background: transparent !important;
                border: none !important;
                box-shadow: none !important;
                display: flex;
                align-items: center;
                justify-content: center;
                
                &:hover {
                    background: transparent !important;
                    color: inherit !important;
                    animation: none !important;
                    text-decoration: none;
                    opacity: 1;
                    box-shadow: none !important;
                }
                
                span {
                    font-size: 14px;
                    color: ${token.leftNavFontColor || token.colorText};
                    opacity: 0.4;
                    flex: none !important;
                }
            }
            
            @keyframes gradientShift {
                0% {
                    background-position: 0% 50%;
                }
                50% {
                    background-position: 100% 50%;
                }
                100% {
                    background-position: 0% 50%;
                }
            }
            
            .ant-divider {
                margin: 12px 0;
                border-color: ${token.colorBorder};
            }
        `,

    };
});

export default useStyles;