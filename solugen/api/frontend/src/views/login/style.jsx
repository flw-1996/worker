import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {

    return {
        aiBg: css`
            background-color: ${token.colorBgBase} !important;
            height:100%;
            width:100%;
            box-sizing: border-box;
            padding-top: 0px;
            position: relative;
            overflow: hidden;

            &::before {
                content: '';
                position: fixed;
                inset: -50%;
                background:
                    radial-gradient(ellipse 80% 60% at 10% 20%, rgba(102, 205, 170, 0.2) 0%, transparent 50%),
                    radial-gradient(ellipse 70% 55% at 90% 10%, rgba(32, 178, 170, 0.16) 0%, transparent 50%),
                    radial-gradient(ellipse 75% 60% at 50% 90%, rgba(102, 205, 170, 0.14) 0%, transparent 50%),
                    radial-gradient(ellipse 60% 50% at 80% 60%, rgba(60, 180, 138, 0.1) 0%, transparent 45%);
                pointer-events: none;
                z-index: 0;
                animation: aurora1 12s ease-in-out infinite alternate;
            }

            &::after {
                content: '';
                position: fixed;
                inset: -50%;
                background:
                    radial-gradient(ellipse 65% 55% at 70% 30%, rgba(102, 205, 170, 0.16) 0%, transparent 50%),
                    radial-gradient(ellipse 70% 50% at 20% 70%, rgba(32, 178, 170, 0.12) 0%, transparent 50%),
                    radial-gradient(ellipse 55% 45% at 60% 10%, rgba(102, 205, 170, 0.13) 0%, transparent 45%);
                pointer-events: none;
                z-index: 0;
                animation: aurora2 16s ease-in-out infinite alternate-reverse;
            }

            @keyframes aurora1 {
                0%   { transform: translate(0%, 0%) rotate(0deg) scale(1); }
                33%  { transform: translate(5%, -3%) rotate(3deg) scale(1.05); }
                66%  { transform: translate(-4%, 5%) rotate(-2deg) scale(0.96); }
                100% { transform: translate(3%, 4%) rotate(4deg) scale(1.08); }
            }

            @keyframes aurora2 {
                0%   { transform: translate(0%, 0%) rotate(0deg) scale(1.05); }
                33%  { transform: translate(-6%, 4%) rotate(-4deg) scale(0.95); }
                66%  { transform: translate(5%, -5%) rotate(3deg) scale(1.08); }
                100% { transform: translate(-3%, -4%) rotate(-3deg) scale(0.97); }
            }
        `,
        loginPanel: css`
            background-color: ${token.colorBgBase} !important;
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 820px;
            height: 470px;
            padding: 32px;
            border-radius: ${token.borderRadius}px;
            color: ${token.colorText} !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            overflow: hidden;
            border: 1px solid ${token.colorBorder};
            box-sizing: border-box;
            margin-top: -23px;

            &::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: linear-gradient(135deg, ${token.colorPrimary}15 0%, ${token.colorSuccess}12 25%, ${token.colorWarning}10 50%, ${token.colorPrimary}18 75%, ${token.colorInfo}12 100%);
                transform: scale(0);
                transform-origin: top left;
                transition: transform 0.2s ease-out;
                z-index: 0;
            }

            &:hover {
                transform: translate(-50%, -50%) scale(1.001);
                box-shadow: 0 3px 6px rgba(144, 141, 141, 0.12);
            }

            &:hover::before {
                transform: scale(1);
                transform-origin: top left;
            }
            `,
        loginPanelRight: css`
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding-left: 1%;
            padding-right: 1%;
            width: 400px;
            box-sizing: border-box;

            #register {
                width: 90%;
                font-family: ${token.fontFamily} !important;
                box-sizing: border-box;

                .ant-input  {
                    background-color: ${token.colorBgContainer} !important;
                    color: ${token.colorText} !important;
                    font-family: ${token.fontFamily} !important;
                    border-radius: 5px !important;
                    border: 1px solid ${token.colorBorderSecondary} !important;
                }
                .ant-input-affix-wrapper  {
                    background-color: ${token.colorBgContainer} !important;
                    color: ${token.colorText} !important;
                    font-family: ${token.fontFamily} !important;
                    border-radius: 5px !important;
                    border: 1px solid ${token.colorBorderSecondary} !important;
                    height: 32px;
                    padding-top: 0;
                    padding-bottom: 0;
                    box-sizing: border-box;
                    


                    #register_password, #register_confirm {
                        border: transparent !important;
                        height: 28px;
                        padding: 0;
                    }
                }
            }


            #login {
                width:90%;
                font-family: ${token.fontFamily} !important;
                box-sizing: border-box;

                input {
                    background-color: ${token.colorBgContainer} !important;
                    color: ${token.colorText} !important;
                    font-family: ${token.fontFamily} !important;
                    border-radius: 5px !important;
                }
            }
            .warning {
                color: red;
                text-align:center;
            }
            `,
        loginPanelLeft: css`
            font-size: 18px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding-left: 1%;
            padding-right: 1%;
            padding-top: 0%;
            width: 400px;
            font-family: ${token.fontFamily} !important;
            box-sizing: border-box;

            .logo {
                font-size: 40px;
                padding-bottom: 30px;
            }

            .leftHead {
                font-size: 20px;
                padding: 2%;
                box-sizing: border-box;

            }

            .leftContent {
                text-align: center;
                width: 100%;
                font-size: 14px;
                padding: 2%;
                box-sizing: border-box;
            }

            .leftPanelBtm {
                width: 100%;
                font-size: 14px;
                padding: 2%;
                color: ${token.colorText} !important;
                box-sizing: border-box;

                a {
                    border: none;
                    background-color: transparent;
                    color: inherit;
                    text-decoration: none;
                }
            }
        `,

        checkbox: css`
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;
        `,

        elogo: css`
            //background-color: ${token.colorBgContainer} !important;
            font-size: 50px;
            padding-top: 50px;
            margin-left: 50px;
            width: 200px;
            color: ${token.colorText} !important;
        `,

        loginTitle: css`
            font-size: 24px;
            font-weight: 800;
            padding-bottom: 20px;
            margin-top: 10px;
            font-family: ${token.fontFamily} !important;
            background: linear-gradient(90deg, #66CDAA 0%, #3cb48a 40%, #20b2aa 80%, #66CDAA 100%);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            user-select: none;
        `,

        header: css`
            background: transparent !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
            color: ${token.colorText} !important;
            font-size: 18px !important;
            font-weight: ${token.headerNavFontWeight} !important;
            padding: 0 0 !important;
            border: none !important;
            height: 46px !important;
            text-transform: uppercase;
            font-family: ${token.headerNavFontFamily};
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            border-bottom: none !important;
            box-shadow: 0 1px 20px rgba(102, 205, 170, 0.08) !important;
            box-sizing: border-box !important;
            position: relative;
            z-index: 10;
        `,

        headerCenter: css`
            width: 40%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            box-sizing: border-box !important;
        `,

        headerLeft: css`
            height: 100%;
            width: 30%;
            display: flex;
            justify-content: flex-start;
            align-items: center;
            padding-left: 5px;
            box-sizing: border-box !important;
            cursor: pointer;

            div {
                height: 100%;
                display: flex;
                justify-content:space-between;
                align-items: center;
                font-family: Showcard Gothic !important;
                padding-left: 1%;
                box-sizing: border-box !important;
                user-select: none;
                background: ${token.headerLogoGradient};
                background-size: 200% auto;
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                animation: gradient-shift 30s linear infinite;

                i {
                    font-size: 24px;
                    font-weight: 600;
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
        `,

        headerRight: css`
            height: 100%;
            width: 30%;
            display: flex;
            justify-content: flex-end;
            align-items: center;
            padding-right: 20px;
            box-sizing: border-box !important;
        `,

        headerRightContainer: css`
            display: flex;
            height:100%;
            align-items: center;
            cursor: pointer;
            gap: 8px;
            box-sizing: border-box !important;
        `,

        notificationIconStyle: css`
            background: linear-gradient(90deg, #065eeb 0%, #b683ea 20%, #4c2b50 40%, #b886f0 60%, #66c7ea 80%, #2847f8 100%, #065eeb 120%);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: gradient-shift 5s linear infinite;
            cursor: pointer;
            transition: transform 0.3s ease;

            &:hover {
                transform: scale(1.1);
            }
        `,

        ellipseContainer: css`
            width: 42px;
            height: 80%;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${token.colorText} !important;
            font-size: 12px;
            font-weight: bold;
            background-color: ${token.colorBgLayout} !important;
            border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box !important;
            position: relative;
            overflow: hidden;
            transition: color 0.3s ease;

            &::before {
                content: '';
                position: absolute;
                bottom: 0;
                left: 0;
                width: 100%;
                height: 0;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                border-radius: 16px;
                transition: height 0.3s ease;
                z-index: 1;
            }

            &:hover::before {
                height: 100%;
            }

            &:hover {
                color: white !important;
            }

            &:hover i {
                background: none !important;
                -webkit-text-fill-color: white !important;
                color: white !important;
            }

            i {
                position: relative;
                z-index: 2;
            }
        `,

        userAvatar: css`
            width: 80px;
            height: 80%;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${token.colorText} !important;
            font-size: 10px;
            font-weight: ${token.headerNavFontWeight};
            font-family: ${token.headerNavFontFamily};
            background: transparent !important;
            border: none !important;
            box-sizing: border-box !important;
            position: relative;
            overflow: hidden;
            transition: color 0.3s ease, transform 0.3s ease;
            z-index: 0;

            &::before {
                content: '';
                position: absolute;
                bottom: 0;
                left: 0;
                width: 100%;
                height: 0;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                border-radius: 16px;
                transition: height 0.3s ease;
                z-index: -1;
            }

            &:hover::before {
                height: 100%;
            }

            &:hover {
                color: white !important;
                transform: scale(1.1);
                -webkit-text-fill-color: white !important;
            }
        `,

        cliButton: css`
            width: 70px;
            min-width: 50px;
            height: 36px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${token.headerNavFontColor} !important;
            font-size: 13px;
            font-weight: 600;
            background: transparent !important;
            border: none !important;
            box-sizing: border-box !important;
            cursor: pointer;
            transition: color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
            position: relative;
            overflow: hidden;

            &::after {
                content: '';
                position: absolute;
                inset: 0;
                border-radius: 12px;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                opacity: 0;
                transform: scale(0.6);
                transition: opacity 0.25s ease, transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
                z-index: -1;
            }

            &:hover::after {
                opacity: 1;
                transform: scale(1);
            }

            &:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(102, 205, 170, 0.2);
                color: whitesmoke !important;
                -webkit-text-fill-color: whitesmoke !important;
            }

            &:active {
                transform: translateY(0);
                box-shadow: none;
            }

            &.active {
                color: #20B2AA !important;
                -webkit-text-fill-color: #20B2AA !important;
                position: relative;
                z-index: 2;
            }

            &.active::after {
                opacity: 0.15;
                transform: scale(1);
            }
        `,
        
        card: css`
            padding: 30px !important;
            background-color: ${token.colorBgContainer} !important;
            border-radius: 12px !important;
            border: 1px solid ${token.colorBorder} !important;
            text-align: center !important;
            box-sizing: border-box !important;
            display: flex !important;
            flex-direction: column !important;
            justify-content: flex-start !important;
        `,
        
        loadingSpinner: css`
            color: ${token.colorText} !important;
        `,
        
        pageTransition: css`
            position: relative;
            width: 100%;
            height: 100%;
            overflow: hidden;
        `,
        
        contentWrapper: css`
            width: 100%;
            height: 100%;
            transition: all 0.25s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            will-change: transform, opacity, filter;
            backface-visibility: hidden;
            perspective: 1000px;
        `,
    };
});