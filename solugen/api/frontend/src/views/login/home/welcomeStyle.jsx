import { createStyles } from "antd-style";

export const useWelcomeStyles = createStyles(({ token, css }) => {
    return {
        container: css`
            display: flex;
            flex-direction: column;
            height: calc(100vh - 46px);
            background: transparent;
            padding: 48px 40px 24px;
            box-sizing: border-box;
            overflow-y: auto;
            position: relative;
            z-index: 1;
            scrollbar-width: thin;
            scrollbar-color: ${token.colorBorder} transparent;
            &::-webkit-scrollbar { width: 4px; }
            &::-webkit-scrollbar-track { background: transparent; }
            &::-webkit-scrollbar-thumb { background: ${token.colorBorder}; border-radius: 4px; }
        `,

        content: css`
            text-align: center;
            max-width: 820px;
            margin: 0 auto;
            width: 100%;
            position: relative;
            z-index: 1;
            animation: welcomeFadeIn 0.6s ease-out;
            @keyframes welcomeFadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to   { opacity: 1; transform: translateY(0); }
            }
        `,

        badge: css`
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 5px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            background: ${token.homeAccentColor}15;
            border: 1px solid ${token.homeAccentColor}40;
            color: ${token.homeAccentColor};
            margin-bottom: 20px;
        `,

        title: css`
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 2px;
            margin-bottom: 14px;
            user-select: none;
        `,

        titleLine1: css`
            font-size: 28px;
            font-weight: 300;
            letter-spacing: -0.5px;
            font-family: 'Inter', 'Space Grotesk', sans-serif;
            color: ${token.colorTextSecondary};
        `,

        titleLine2: css`
            font-size: 36px;
            font-weight: 800;
            letter-spacing: -1.5px;
            font-family: 'Inter', 'Space Grotesk', sans-serif;
            color: ${token.pageHeaderTitleColor};
            line-height: 1.1;
        `,

        subtitle: css`
            font-size: 14px;
            font-family: 'Inter', sans-serif;
            color: ${token.colorTextSecondary};
            margin-bottom: 32px;
            line-height: 1.7;
            letter-spacing: 0.01em;
            max-width: 480px;
            margin-left: auto;
            margin-right: auto;
        `,

        statsRow: css`
            display: flex;
            justify-content: center;
            gap: 8px;
            margin-bottom: 32px;
            flex-wrap: wrap;
        `,

        statItem: css`
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px 18px;
            border-radius: 12px;
            background: ${token.colorBgContainer};
            border: 1px solid ${token.colorBorder};
            transition: all 0.2s ease;
            text-align: left;
            &:hover {
                border-color: ${token.homeAccentColor}60;
                background: ${token.homeAccentColor}08;
                transform: translateY(-2px);
                box-shadow: 0 4px 12px ${token.homeAccentColor}18;
            }
        `,

        statIcon: css`
            font-size: 20px;
            line-height: 1;
        `,

        statValue: css`
            font-size: 13px;
            font-weight: 700;
            color: ${token.colorText};
            line-height: 1.3;
        `,

        statLabel: css`
            font-size: 11px;
            color: ${token.colorTextSecondary};
            line-height: 1.2;
        `,


        sectionDivider: css`
            width: 100%;
            height: 1px;
            background: linear-gradient(90deg, transparent, ${token.colorBorder}, transparent);
            margin: 24px 0;
        `,

        features: css`
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 8px;
        `,

        featureCard: css`
            padding: 16px;
            background: ${token.colorBgContainer};
            border-radius: 12px;
            border: 1px solid ${token.colorBorder};
            display: flex;
            align-items: flex-start;
            gap: 12px;
            animation: welcomeFadeIn 0.5s ease-out both;
            transition: border-color 0.2s, box-shadow 0.2s;
            &:hover {
                border-color: ${token.homeAccentColor}50;
                box-shadow: 0 4px 16px ${token.homeAccentColor}12;
            }
        `,

        featureIconWrap: css`
            font-size: 20px;
            width: 36px;
            height: 36px;
            border-radius: 8px;
            background: ${token.homeAccentColor}12;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        `,

        featureTitle: css`
            font-size: 13px;
            font-weight: 700;
            color: ${token.colorText};
            margin: 0 0 4px;
            font-family: 'Inter', sans-serif;
        `,

        featureDesc: css`
            font-size: 11px;
            color: ${token.colorTextSecondary};
            line-height: 1.6;
            margin: 0;
            font-family: 'Inter', sans-serif;
        `,

        grid: css`
            display: flex;
            justify-content: center;
            gap: 16px;
            flex-wrap: wrap;
        `,

        card: css`
            padding: 24px;
            background: ${token.colorBgContainer};
            border-radius: 16px;
            border: 1px solid ${token.colorBorder};
            text-align: left;
            box-sizing: border-box;
            width: 360px;
            display: flex;
            flex-direction: column;
            gap: 16px;
            position: relative;
            overflow: hidden;
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            box-shadow: 0 2px 12px ${token.homeAccentColor}0a;

            &::before {
                content: '';
                position: absolute;
                top: 0; left: 0; right: 0;
                height: 2px;
                background: linear-gradient(90deg, ${token.homeAccentColor}, ${token.homeAccentColor}60);
            }

            &:hover {
                border-color: ${token.homeAccentColor}50;
                box-shadow: 0 12px 32px ${token.homeAccentColor}20;
            }
        `,

        cardHeader: css`
            display: flex;
            align-items: center;
            gap: 14px;
        `,

        cardIcon: css`
            font-size: 32px;
            line-height: 1;
            flex-shrink: 0;
        `,

        cardTitle: css`
            color: ${token.colorText};
            margin: 0 0 3px;
            font-size: 16px;
            font-weight: 700;
            font-family: 'Inter', sans-serif;
        `,

        cardText: css`
            color: ${token.colorTextSecondary};
            margin: 0;
            font-size: 12px;
            line-height: 1.5;
            font-family: 'Inter', sans-serif;
        `,

        urlContainer: css`
            display: flex;
            align-items: center;
            gap: 8px;
            border-radius: 10px;
            border: 1px solid ${token.colorBorder};
            padding: 10px 12px;
            background: ${token.colorBgLayout};
        `,

        urlContent: css`
            overflow-x: auto;
            flex: 1;
            scrollbar-width: none;
            &::-webkit-scrollbar { display: none; }
        `,

        urlCode: css`
            white-space: nowrap;
            font-family: monospace;
            font-size: 11px;
            color: ${token.colorTextSecondary};
        `,

        btnGroup: css`
            flex-shrink: 0;
            display: flex;
            gap: 6px;
            align-items: center;
        `,

        iconBtn: css`
            display: flex;
            height: 30px;
            width: 30px;
            align-items: center;
            justify-content: center;
            border-radius: 8px;
            border: none;
            background: ${token.colorBgContainer};
            color: ${token.colorTextSecondary};
            cursor: pointer;
            transition: all 0.2s;
            &:hover {
                background: ${token.homeAccentColor}15;
                border-color: ${token.homeAccentColor}50;
                color: ${token.homeAccentColor};
            }
        `,

        primaryBtn: css`
            height: 30px;
            padding: 0 14px;
            border-radius: 8px;
            border: none;
            background: ${token.homeBtnBg};
            color: ${token.homeBtnTextColor};
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
            span { color: ${token.homeBtnTextColor}; -webkit-text-fill-color: ${token.homeBtnTextColor}; }
            &:hover { opacity: 0.88; transform: translateY(-1px); }
        `,

        loginButton: css`
            width: 100%;
            height: 42px;
            border-radius: 10px;
            border: none;
            background: ${token.homeBtnBg};
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
            span { color: ${token.homeBtnTextColor}; -webkit-text-fill-color: ${token.homeBtnTextColor}; }
            &:hover { opacity: 0.88; transform: translateY(-1px); box-shadow: 0 4px 14px ${token.homeAccentColor}40; }
        `,
    };
});
