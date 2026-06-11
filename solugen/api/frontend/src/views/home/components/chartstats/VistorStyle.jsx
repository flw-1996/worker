import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
    return {
        dashboard: css`
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding: 4px;
            max-height: calc(100vh - 260px);
            overflow-y: scroll;

            scrollbar-width: thin;
            scrollbar-color: transparent transparent;

            &.scrollVisible {
                scrollbar-color: ${token.colorBorderSecondary} transparent;
            }

            &::-webkit-scrollbar {
                width: 6px;
            }
            &::-webkit-scrollbar-thumb {
                background: transparent;
                border-radius: 3px;
            }
            &.scrollVisible::-webkit-scrollbar-thumb {
                background: ${token.colorBorderSecondary};
            }
            &::-webkit-scrollbar-track {
                background: transparent;
            }
        `,

        /* ─── Top row: cards + visitor trend ─── */
        topRow: css`
            display: grid;
            grid-template-columns: 340px 1fr;
            gap: 10px;
            align-items: stretch;
        `,

        /* ─── Top stat cards row ─── */
        cardRow: css`
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            grid-template-rows: repeat(2, 1fr);
            gap: 10px;
        `,

        statCard: css`
            position: relative;
            border-radius: 12px;
            border: 1px solid ${token.colorBorderSecondary};
            background: ${token.colorBgContainer};
            padding: 12px 16px 14px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            overflow: hidden;
            min-width: 0;
            cursor: pointer;
            transition: border-color 0.25s, box-shadow 0.25s, transform 0.2s;

            &::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                width: 3px;
                height: 100%;
                background: var(--card-accent, ${token.colorPrimary});
                opacity: 0;
                border-radius: 3px 0 0 3px;
                transition: opacity 0.25s;
            }

            &::after {
                content: '';
                position: absolute;
                bottom: 0;
                left: 16px;
                right: 16px;
                height: 2px;
                border-radius: 2px;
                background: var(--card-accent, ${token.colorPrimary});
                opacity: 0.5;
                transition: opacity 0.25s;
            }

            &:hover {
                border-color: var(--card-accent, ${token.colorPrimary});
                box-shadow: 0 4px 12px rgba(0,0,0,0.08);
                transform: translateY(-2px);
                &::before { opacity: 1; }
                &::after { opacity: 1; }
                .stat-value { color: var(--card-accent, ${token.colorPrimary}); }
            }

            &:focus {
                outline: 1px solid var(--card-accent, ${token.colorPrimary});
                outline-offset: 1px;
            }

            .stat-value {
                font-size: 22px;
                font-weight: 700;
                line-height: 1;
                color: #e6a817;
                font-family: ${token.fontFamily};
                transition: color 0.25s;
            }

            .stat-label {
                font-size: 12px;
                color: ${token.pageHeaderTitleColor};
                font-family: ${token.fontFamily};
                letter-spacing: 0.3px;
                text-transform: uppercase;
                white-space: nowrap;
            }
        `,

        /* ─── Main content: three-column grid ─── */
        mainGrid: css`
            display: grid;
            grid-template-columns: 3fr 2fr;
            gap: 10px;
            min-height: 340px;
            align-items: start;
        `,

        /* ─── Bottom row: donut + bar chart ─── */
        bottomRow: css`
            display: grid;
            grid-template-columns: 1fr 2fr;
            gap: 10px;
        `,

        /* ─── Middle row: 7days table + bar chart ─── */
        middleRow: css`
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
        `,

        /* ─── Donut panel ─── */
        donutPanel: css`
            min-width: 320px;
            overflow: visible;
            #agentMetricSwitch {
                & ~ span {
                    color: #999 !important;
                }
            }
            .switch span {
                color: #999 !important;
            }
            .panel-body {
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                position: relative;
                &.scrollable {
                    overflow-y: auto;
                    align-items: stretch;
                    scrollbar-width: thin;
                    scrollbar-color: ${token.colorBorderSecondary} transparent;
                    &::-webkit-scrollbar { width: 6px; }
                    &::-webkit-scrollbar-thumb { background: ${token.colorBorderSecondary}; border-radius: 3px; }
                    &::-webkit-scrollbar-track { background: transparent; }
                }
            }
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${token.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #agentQuestionDonut {
                .legend { display: none !important; }
                table { display: none !important; }
                [class*="legend"] { display: none !important; }
            }
        `,

        /* ─── Panel base (shared by trend + table/bar) ─── */
        panel: css`
            border-radius: 12px;
            border: 1px solid ${token.colorBorderSecondary};
            background: ${token.colorBgContainer};
            padding: 16px;
            display: flex;
            flex-direction: column;
            overflow: visible;

            .panel-header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 12px;

                .panel-title {
                    font-size: 14px;
                    font-weight: 600;
                    color: ${token.colorText};
                    font-family: ${token.fontFamily};
                }

                .panel-actions {
                    display: flex;
                    gap: 12px;
                    align-items: center;
                    overflow: visible;

                    .radioButton label {
                        font-size: 12px;
                        color: ${token.colorTextSecondary} !important;
                    }

                    .switch label {
                        color: #4ECDC4 !important;
                    }
                }
            }

            .panel-body {
                flex: 1;
                min-height: 0;
            }
        `,

        /* ─── Visitor trend panel (top-right) ─── */
        visitorTrendPanel: css`
            min-width: 0;
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${token.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #visitorCountLine, #kiroQuestionActivityLine, #combinedVisitorLine {
                .chart {
                    text {
                        fill: ${token.colorTextSecondary} !important;
                        font-size: 10px !important;
                        font-weight: 450 !important;
                    }
                }
            }
        `,

        /* ─── Trend chart specific ─── */
        trendPanel: css`
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${token.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #combinedTrendSwitch, #agentMetricSwitch, #webTrendSwitch, #kiroTrendSwitch {
                & ~ span {
                    color: #999 !important;
                }
            }
            .switch span {
                color: #999 !important;
            }
            #visitorSessionLine, #visitorQuestionLine, #visitorUserLine, #combinedSessionLine, #combinedQuestionLine, #combinedVisitorLine, #combinedVisitorAreaLine, #combinedUserLine, #kiroSessionLine, #kiroQuestionLine, #kiroUserLine, #kiroVisitorLine, #combinedAgentQuestionTrendLine, #kiroAgentQuestionTrendLine, #agentQuestionTrendLine {
                .chart {
                    width: 100% !important;
                    height: 100% !important;
                    text {
                        fill: ${token.colorTextSecondary} !important;
                        font-weight: 450 !important;
                        font-size: 10px !important;
                    }
                }
                .legend {
                    .badge, .item {
                        font-size: 10px !important;
                        transform: scale(0.95);
                    }
                }
                .chart-legend .pill {
                    font-size: 10px !important;
                    transform: scale(0.95);
                    transform-origin: left center;
                    margin-right: -4px !important;
                }
                .chart-legend {
                    gap: 2px !important;
                    .pill {
                        font-size: 10px !important;
                        transform: scale(0.95);
                        transform-origin: left center;
                        margin: 0 -2px !important;
                    }
                }
            }
        `,

        /* ─── Right panel: table/bar ─── */
        rightPanel: css`
            .panel-body {
                flex: 1;
                display: flex;
                flex-direction: column;
                justify-content: flex-end;
                padding-bottom: 10px;
            }
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${token.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #agentQuestionBar, #kiroAgentQuestionBar, #combinedAgentQuestionBar, #combinedAgentuserBar, #combinedAgentquestionBar, #combinedAgentUserBar, #combinedAgentQuestionBar, #combinedAgentSessionBar, #combinedAgentVisitorBar, #kiroAgentUserBar, #kiroAgentSessionBar, #kiroAgentVisitorBar, #webAgentUserBar, #webAgentSessionBar, #webAgentVisitorBar, #combinedPeakHoursBar, #kiroPeakHoursBar, #webPeakHoursBar {
                .chart {
                    text {
                        fill: ${token.colorTextSecondary} !important;
                        font-weight: 450 !important;
                        font-size: 10px !important;
                    }
                }
                .bar-chart .bar-group .label.text.hidden {
                    opacity: 1 !important;
                }
            }
        `,

        /* ─── Table styling ─── */
        dataTable: css`
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            font-family: ${token.fontFamily};
            user-select: none;

            thead th {
                font-size: 11px;
                font-weight: 600;
                color: #e6a817;
                text-transform: uppercase;
                letter-spacing: 0.3px;
                padding: 8px 6px;
                text-align: center;
                border-bottom: 1px solid ${token.colorBorderSecondary};
                background: ${token.colorFillSecondary};
                position: sticky;
                top: 0;
                z-index: 1;
            }

            tbody tr {
                transition: background 0.15s;
                &:hover {
                    background: ${token.colorFillSecondary};
                }
            }

            tbody td {
                font-size: 12px;
                padding: 7px 6px;
                text-align: center;
                color: ${token.colorTextSecondary};
                border-bottom: 1px solid ${token.colorBorderSecondary};

                &:first-child {
                    color: ${token.colorText};
                    font-weight: 400;
                }
            }
        `,

        fadeIn: css`
            @keyframes fadeIn {
                from { opacity: 0; }
                to   { opacity: 1; }
            }
            animation: fadeIn 0.4s ease-out both;
        `,

        rankItem: css`
            margin-bottom: 1px;
            padding: 1px 6px;
            border-radius: 6px;
            transition: background 0.2s;
            &:hover {
                background: rgba(69, 113, 209, 0.08);
            }
        `,

        scrollHint: css`
            position: absolute;
            right: 4px;
            font-size: 12px;
            opacity: 0.4;
            cursor: pointer;
            user-select: none;
            span:hover { opacity: 1; }
            animation: bounce 1.5s infinite;
            @keyframes bounce {
                0%, 100% { transform: translateY(0); }
                50% { transform: translateY(3px); }
            }
        `,

        scrollHintUp: css`
            top: 30px;
        `,

        scrollHintDown: css`
            bottom: 8px;
        `,

        sectionTitle: css`
            display: flex;
            align-items: center;
            margin: 16px 0 8px;
            font-size: 11.5px;
            font-weight: 600;
            color: ${token.colorPrimary};
            letter-spacing: 1.5px;
            text-transform: uppercase;
            gap: 8px;
            opacity: 0.9;
            user-select: none;

            &::before {
                content: '';
                width: 14px;
                height: 1.5px;
                border-radius: 1px;
                background: ${token.colorBorderSecondary}80;
            }

            &::after {
                content: '';
                flex: 1;
                height: 1px;
                background: linear-gradient(90deg, ${token.colorBorderSecondary}60 20%, transparent 80%);
                border-radius: 1px;
            }
        `,
    }
})
