import { RadioButton, Donut, LineChart, Gauge, BarChart, AverageRating, Switch, RadarChart } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { ColorScale, Table } from '@eds/vanilla';
import { useMemo, useState, useEffect, useRef } from "react";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { useStyles } from "./GradeStyle.jsx";

const donutColor = new ColorScale({
    groupBy: null,
    length: 10,
    offset: 5,
});

function AgentProportion({ agentProportion, selectedRateRadio, setSelectedRateRadio, theme }) {

    const { t } = useTranslation();
    const { styles, cx } = useStyles();

    return (
        <div className={cx(styles.statisticContainerGradeAgentRateCommentStats, theme)}>
            <div className="statistic-donut-name">
                {t("genAi.agentProportion")}
            </div>

            <div className="statistic-donut">
                <Donut
                    id="agentProportion"
                    data={agentProportion}
                    showValue
                    unit="Item"
                    colorScale={donutColor}
                    legend={{ isHidden: false }}
                    showAbsoluteValue={true}
                />
            </div>
            <div className="radio-group">
                <RadioButton
                    id="rb3"
                    name="group2"
                    checked={selectedRateRadio === 'rb3'}
                    onChange={(e) => { setSelectedRateRadio(e.target.id) }}
                >
                    {t("genAi.rate")}
                </RadioButton>
                <RadioButton
                    id="rb4"
                    name="group2"
                    checked={selectedRateRadio === 'rb4'}
                    onChange={(e) => { setSelectedRateRadio(e.target.id) }}
                >
                    {t("genAi.comment")}
                </RadioButton>
            </div>
        </div>
    )
}


function Grade({
    feedbackData,
    agentComment,
    agentRate,
    agentRateTrend,
    aveRateData,
    aveRateHunData,
    rateCount,
    commentCount,
    agentAverageGrade,
    selectedDropdownValue,
    feedbackDataRadar,
    agentRateWeek }) {

    const { t } = useTranslation();
    const { styles, cx } = useStyles();
    const [selectedRateRadio, setSelectedRateRadio] = useState('rb3');
    const [agentProportion, setAgentProportion] = useState(agentRate);
    const [switchChecked, setSwitchChecked] = useState(false);

    const { usedTheme } = useThemeContext();
    const tableRef = useRef(null);

    useEffect(() => {
        if (selectedRateRadio === "rb3") {
            setAgentProportion(agentRate)
        } else {
            setAgentProportion(agentComment)
        }
    }, [selectedRateRadio])

    const themeEdsConfig = useMemo(() => {
        const theme = usedTheme[0] === 0 ? "light" : "dark"
        return theme;
    }, [usedTheme]);

    useEffect(() => {
            const tableDOM = document.querySelector('#single-sorting-grade');
            if (tableDOM && !tableRef.current) {
                const table = new Table(tableDOM, {
                    data: agentRateWeek,
                    columns: [
                        {
                            key: 'agent',
                            title: 'Agent',
                            sort: 'asc',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        },
                        {
                            key: 'poor',
                            title: 'Poor',
                            sort: 'none',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        },
                        {
                            key: 'fair',
                            title: 'Fair',
                            sort: 'none',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        },
                        {
                            key: 'good',
                            title: 'Good',
                            sort: 'none',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        },
                        {
                            key: 'excellent',
                            title: 'Excellent',
                            sort: 'none',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        },
                        {
                            key: 'perfect',
                            title: 'Perfect',
                            sort: 'none',
                            width: '20%',
                            cellStyle: 'text-align: center',
                        }
                    ],
                    sortable: true
                });
                table.init();
                tableRef.current = table;
            }
        }, []);

    return (
        <div className="row">
            <div className="row g-1">
                <div className="column sm-6" style={{ boxSizing: 'border-box', display: 'flex', gap: '1px', flexWrap: 'wrap', flex: 1, width: '100%' }}>
                    <div className={cx("column sm-6", styles.fadeInContainer)} style={{ boxSizing: 'border-box', flex: '0 0 calc(50% - 0.5px)' }}>
                        <div className={styles.statisticContainerGradeRateCommentCount}>
                            <div className="statistic-name ">{t("genAi.feedbackCount")}</div>
                            <div className="user-session-content">
                                <div className="rate-comment">
                                    {t("genAi.rate")}
                                    <div
                                        className="rate-comment-count "
                                    >
                                        {rateCount}</div>
                                </div>
                                <div className="rate-comment">
                                    {t("genAi.comment")}
                                    <div className="rate-comment-count">{commentCount}</div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div className={cx("column sm-6", styles.fadeInContainer)} style={{ boxSizing: 'border-box', flex: '0 0 calc(50% - 0.5px)' }}>
                        <div className={styles.statisticContainerGradeAverage}>
                            <div className="statistic-name">{t("genAi.averageGrade")}</div>
                            <div className="user-session-content">
                                <div className="rate-comment">
                                    <div className="grade-name">
                                        {t("genAi.grade")}
                                    </div>
                                    <div className="rate-comment-count">{aveRateData}</div>
                                </div>
                                <div className="rate-comment">
                                    <div className="grade-name">
                                        {t("genAi.grade")}
                                    </div>
                                    <div className="rate-comment-count">{aveRateHunData}</div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div className={cx("sm-12", styles.fadeInContainer)} style={{ boxSizing: 'border-box', flex: '0 0 100%', height: '100%', display: 'flex', flexDirection: 'column' }}>
                        <div className={cx(styles.statisticContainerGradeRateCommentCountWeek)} style={{ height: '100%', display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
                            <div className="statistic-name ">{t("genAi.agentRateWeek")}</div>
                            <table id="single-sorting-grade" className={cx('table compact', styles.singleSortingTable)} style={{ marginLeft: '5px', width: 'calc(100% - 5px)' }}></table>
                        </div>
                    </div>
                </div>

                <div className={cx("column sm-6", styles.fadeInContainer)} style={{ paddingRight: '1px' }}>
                    <div className={cx(styles.statisticContainerGradeAllagentGradeVbar, themeEdsConfig)}>
                        <div className="statistic-name">{t("genAi.agentAverageGrade")}</div>
                        <BarChart
                            id="allagentGradeVbar"
                            data={agentAverageGrade}
                            vertical
                            height={240}
                            margin={{ left: 45 }}
                            legend={{ isHidden: true }}
                            y={{ unit: 'Grade' }}
                        />
                    </div>
                </div>
            </div>

            <div className="row g-1">
                <div className={cx("column sm-6", styles.fadeInContainer)}>
                    <AgentProportion
                        agentProportion={agentProportion}
                        selectedRateRadio={selectedRateRadio}
                        setSelectedRateRadio={setSelectedRateRadio}
                        theme={themeEdsConfig}
                    />
                </div>

                <div className={cx("column sm-6", styles.fadeInContainer)} style={{ paddingRight: "1px" }}>
                    <div className={cx(styles.statisticContainerGradeAllagentRateHbar, themeEdsConfig)}>
                        <div className="statistic-feedback-name">
                            <span>{t("genAi.rateLevelDetail")}</span>
                            <div className="feedback-switch">
                                <Switch
                                    enabledLabel="Rador"
                                    disabledLabel="HBar"
                                    id="rateLevelSwith"
                                    onChange={(e) => {
                                        const isChecked = e.target.checked;
                                        setSwitchChecked(isChecked)
                                    }}
                                />
                            </div>
                        </div>
                        {!switchChecked ? (
                            <BarChart
                                id="allagentRateHbar"
                                data={feedbackData}
                                horizontal
                                stacked
                                colorScale={donutColor}
                                x={{ unit: 'Shares(%)' }}
                            />
                        ) : (
                            <RadarChart
                                id="statistic-container-basic-rate-radar"
                                data={feedbackDataRadar}
                                height={340}
                                colorScale={donutColor}
                                y={{
                                    unit: 'Rank',
                                }}
                                tooltip={{
                                    format: {
                                        value: '1.0f',
                                    },
                                }}
                            />
                        )}

                    </div>
                </div>
            </div>

            <div className="row g-1">
                <div className={cx("column sm-12", styles.fadeInContainer)}>
                    <div className={cx(styles.statisticContainerGradeAllagentRateLine, themeEdsConfig)}>
                        <div className="statistic-name ">{t("genAi.feedbackTrend")}</div>
                        <LineChart
                            id="allagentRateLine"
                            data={agentRateTrend}
                            height={200}
                            colorScale={donutColor}
                            y={{ unit: 'Count' }}
                            margin={{ left: 35 }}
                            x={{
                                tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0
                                    ? '%b %d'
                                    : selectedDropdownValue['selectedDropdownValue'] === 4
                                        ? '%y %b'
                                        : 'W%V %y',
                                isTime: true
                            }}
                            tooltip={{
                                format: selectedDropdownValue['selectedDropdownValue'] === 0
                                    ? {
                                        title: '%d %B',
                                        value: 'd',
                                    }
                                    : selectedDropdownValue['selectedDropdownValue'] === 4
                                        ? {
                                            title: '%B %Y',
                                            value: 'd',
                                        }
                                        : {
                                            title: 'Week%V %Y %B %d',
                                            value: 'd',
                                        },
                            }}
                            legend={{
                                isTruncated: false,
                            }}
                            interpolation={{
                                name: 'curve-monotone-x',
                                showMarkers: true
                            }}
                        />
                    </div>
                </div>
            </div>
        </div>
    )
}

export default Grade;
