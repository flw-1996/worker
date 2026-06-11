import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    tabBar: css`
        display: flex;
        align-items: center;
        background: ${token.terminalTabBarBg};
        border-bottom: 1px solid ${token.colorBorder};
            color: ${token.pageHeaderTitleColor};
        flex-shrink: 0;
        overflow-x: auto;
        scrollbar-width: none;
        width: 100%;
    `,

    tabItem: css`
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        cursor: pointer;
        flex-shrink: 0;
        font-size: 13px;
        border-bottom: 2px solid transparent;
        color: ${token.terminalTabTextColor} !important;
        &.active {
            border-bottom: 2px solid rgb(157, 96, 249);
            color: rgb(157, 96, 249);
        }
    `,

    headerActions: css`
        display: flex;
        align-items: center;
        gap: 8px;
        .ant-input-affix-wrapper { display: flex; align-items: center; }
        .ant-input-affix-wrapper input { line-height: 1; }
    `,

    toolContainer: css`
        margin: 0 auto;
        width: 75vw;
        overflow: scroll;
        scrollbar-width: none;
        animation: slideInFromRight 0.35s ease-out forwards;

        @keyframes slideInFromRight {
            from { opacity: 0; transform: translateX(30px); }
            to { opacity: 1; transform: translateX(0); }
        }

        .tool-header {
            height: 80px;
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            justify-content: space-between;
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

        .tool-flex {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            max-width: 980px;
            margin: 0 auto;

            .ant-card {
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

                .ant-card-body {
                    padding: 16px 24px 52px;
                }

                .card-type-label {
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
                }
            }
        }
    `,
    avatar: css`
        background: linear-gradient(135deg, #f46b45 0%, #eea849 50%, #f46b45 100%);
        font-weight: 300;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        font-size: 20px;
        color: white;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        user-select: none;
        pointer-events: none;
    `
  };
});
