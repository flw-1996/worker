import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {



    return {

        component: css`
            height: 100%;
            width: 100%;
            box-sizing: border-box !important;
        `,

        overallLayout: css`
            @keyframes pageSlideIn {
                from { opacity: 0; transform: translateX(20px); }
                to { opacity: 1; transform: translateX(0); }
            }
            @keyframes pageSlideOnly {
                from { transform: translateX(20px); }
                to { transform: translateX(0); }
            }
            height: 100%;
            width:100vw;
            box-sizing: border-box !important;
        `,

        antLayout: css`
            height: 100%;
            width:100vw;
            box-sizing: border-box !important;
        `,

        header: css`
            background: ${token.colorBgLayout} !important;
            color: ${token.colorText} !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            padding: 0 16px 0 12px !important;
            border: none !important;
            height: 48px !important;
            font-family: ${token.fontFamily} !important;
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            border-bottom: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box !important;
            flex-shrink: 0 !important;
        `,

        headerLeft: css`
            height: 100%;
            display: flex;
            align-items: center;
            gap: 0px;
            cursor: pointer;
            user-select: none;
            box-sizing: border-box !important;

            div {
                height: 100%;
                display: flex;
                align-items: center;
                font-family: Showcard Gothic !important;
                padding-left: 4px;
                box-sizing: border-box !important;
                color: ${token.headerLogoGradient};
                font-size: 15px;
                letter-spacing: 0.03em;

                i {
                    font-size: 20px;
                }
            }
        `,

        headerRight: css`
            height: 100%;
            display: flex;
            justify-content: flex-end;
            align-items: center;
            gap: 4px;
            box-sizing: border-box !important;
        `,


        leftPanel: css`
            background-color: ${token.colorBgLayout} !important;
            width: 100% !important;
            height: 100%;
            box-sizing: border-box !important;
            position: relative !important;
            display:flex !important;
            flex-direction: row !important;
            border: 1px solid ${token.colorBorder} !important;
            border-top: none !important;

            .ant-layout-sider-children {
                width: 100% !important;
                height: 100% !important;
                box-sizing: border-box !important;

                div {
                    box-sizing: border-box !important;
                }
            }

            .ant-layout-sider-trigger {
                flex: 1 !important;
                box-sizing: border-box !important;
                background-color: ${token.leftNavBgColor} !important;
                color: ${token.colorText} !important;
                border: 1px solid ${token.colorBorder} !important;
                border-top: none !important;
                border-bottom: none !important;
                left: 0px !important;
            }
        `,

        settingPanel: css`
            width: 100% !important;
            padding: 10px !important;
            box-sizing: border-box !important;
            position: relative !important;
            height:100% !important;

             :hover {
                transition: all 0.3s ease;
            }
        `,

        content: css`
            flex: 1 !important;
            box-sizing: border-box !important;
            display: flex !important;
            background-color: ${token.colorBgLayout} !important;
            height: 100%;

            .rightContent {
                background-color: ${token.colorBgLayout} !important;
                flex: 1 !important;
                box-sizing: border-box !important ;
                position: relative !important;
                display: flex !important;
                flex-direction: row !important;
                justify-content: flex-start;
                width: 100% !important;
                height: 100% !important;
                min-width: 0 !important;
            }
        `,

        panelTransition: css`
            &-enter {
                transform: translateX(100%);
                opacity: 0;
                transition: none;
            }
            &-enter-active {
                transform: translateX(0);
                opacity: 1;
                transition:
                    transform 500ms ease-in 1000ms,
                    opacity 500ms ease-in 1000ms;
            }

            &-enter-done {
                transform: translateX(0);
                opacity: 1;
            }

            &-exit {
                transform: translateX(0);
                opacity: 1;
            }

            &-exit-active {
                transform: translateX(100%);
                opacity: 0;
                transition:
                    transform 500ms ease-out,
                    opacity 500ms ease-out;
            }

            &-exit-done {
                transform: translateX(100%);
                opacity: 0;
            }
        `,

        rightPanel: css`
            position: fixed !important;
            top: 0 !important;
            right: 0 !important;
            bottom: 0 !important;
            width: 300px !important;
            background-color: ${token.colorBgLayout} !important;
            box-shadow: -2px 0 8px rgba(0, 0, 0, 0.15) !important;
            z-index: 1000 !important;
            overflow-y: auto !important;
            box-sizing: border-box !important;
        `,

        rightPanelTransition: css`
            &-enter {
                transform: translateX(100%);
                opacity: 0;
            }
            &-enter-active {
                transform: translateX(0);
                opacity: 1;
                transition: transform 300ms ease-out;
            }
            &-enter-done {
                transform: translateX(0);
            }
            &-exit {
                transform: translateX(0);
            }
            &-exit-active {
                transform: translateX(100%);
                transition: transform 300ms ease-in;
            }
            &-exit-done {
                transform: translateX(100%);
            }
        `,

        headerIconBtn: css`
            width: 34px;
            height: 34px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            border: none;
            background: ${token.colorFillQuaternary};
            color: ${token.colorTextSecondary};
            transition: all 0.25s ease;
            position: relative;
            flex-shrink: 0;

            i {
                font-size: 16px;
                transition: transform 0.25s ease, color 0.25s ease;
            }

            &:hover {
                background: ${token.colorFillSecondary};
                color: ${token.colorText};
                transform: scale(1.08);
                box-shadow: 0 2px 8px rgba(0,0,0,0.12);

                i {
                    transform: scale(1.1);
                }
            }
        `,

        notifBadge: css`
            position: absolute;
            top: 4px;
            right: 4px;
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #ff4d4f;
            border: 1.5px solid ${token.colorBgLayout};
        `,

        userAvatar: css`
            width: 34px;
            height: 34px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            font-weight: 700;
            color: #fff;
            cursor: pointer;
            flex-shrink: 0;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            letter-spacing: 0.03em;

            &:hover {
                transform: scale(1.08);
                box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            }
        `,

        headerRightContainer: css`
            display: flex;
            height: 100%;
            align-items: center;
            cursor: pointer;
            gap: 4px;
            box-sizing: border-box !important;
        `
    };
});

export default useStyles;