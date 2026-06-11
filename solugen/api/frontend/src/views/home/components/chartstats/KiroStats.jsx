import { LineChart, BarChart, StackedAreaChart, Donut } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { ColorScale } from '@eds/vanilla';
import { useState, useMemo, useRef, useCallback } from "react";
import { Tooltip } from "antd";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { useStyles } from "./VistorStyle.jsx";
import { mergeAgentData, mergeWeekTable, mergeAgentTrendSeries } from "./agentMerge.js";

const COLS = [
    { key: 'agent',        title: 'Agent' },
    { key: 'today',        title: 'Today' },
    { key: 'yesterday',    title: '-1d' },
    { key: 'twoDaysAgo',   title: '-2d' },
    { key: 'threeDaysAgo', title: '-3d' },
    { key: 'fourDaysAgo',  title: '-4d' },
    { key: 'fiveDaysAgo',  title: '-5d' },
    { key: 'sixDaysAgo',   title: '-6d' },
    { key: 'week',         title: 'Week' },
];

const CARD_ACCENTS = ['#2ecc71', '#3498db', '#9b59b6', '#e67e22', '#f5576c'];
const BAR_COLORS = ['#4571d1', '#4ECDC4', '#667eea', '#f5576c', '#ff9a76', '#a29bfe', '#00b894', '#e17055', '#6c5ce7', '#fdcb6e', '#0984e3', '#d63031', '#00cec9', '#e84393', '#2d3436'];
const hasData = (d) => d?.series?.length > 0;

function KiroStats({
    selectedDropdownValue,
    activeTab,
    kiroUserCount,
    kiroQuestionCount,
    kiroSessionCount,
    kiroSessionQuestionCount,
    kiroQuestionForAgent,
    kiroUserForAgent,
    kiroSessionForAgent,
    kiroSessionChatOnlyForAgent,
    kiroSessionCountTrend,
    kiroQuestionCountTrend,
    kiroUserCountTrend,
    kiroVisitorCountTrend,
    kiroAgentQuestionWeek,
    kiroAgentSessionWeek,
    kiroAgentVisitorWeek,
    kiroAgentUserWeek,
    kiroAgentQuestionTrend,
    skillUserCount,
    skillCount,
    skillSessionCount,
    skillInvocationCount,
    skillUserRank,
    skillInvocationRank,
    skillInvocationWeek,
    kiroPeakHours,
}) {
    const { t } = useTranslation();
    const { styles, cx, theme } = useStyles();
    const { usedTheme } = useThemeContext();

    const themeEdsConfig = useMemo(() => usedTheme[0] === 1 ? "dark" : "light", [usedTheme]);
    const durationLabel = useMemo(() => ({ 5: '1D', 6: '7D', 0: '1M', 1: '3M', 2: '6M', 3: '12M', 4: '∞' }[selectedDropdownValue['selectedDropdownValue']] || ''), [selectedDropdownValue]);
    const durationDays = useMemo(() => ({ 5: 1, 0: 30, 1: 90, 2: 180, 3: 360, 4: 1080 }[selectedDropdownValue['selectedDropdownValue']] || 30), [selectedDropdownValue]);
    const donutColor = useMemo(() => new ColorScale({ groupBy: null, length: 10, offset: 5 }), []);

    const [selectedRadio, setSelectedRadio] = useState('question');
    const [agentMetric, setAgentMetric] = useState('question');
    const [weekMetric, setWeekMetric] = useState('question');

    const mergedQuestionForAgent = useMemo(() => mergeAgentData(kiroQuestionForAgent), [kiroQuestionForAgent]);
    const mergedUserForAgent = useMemo(() => mergeAgentData(kiroUserForAgent), [kiroUserForAgent]);
    const mergedSessionForAgent = useMemo(() => mergeAgentData(kiroSessionForAgent), [kiroSessionForAgent]);
    const mergedSessionChatOnlyForAgent = useMemo(() => mergeAgentData(kiroSessionChatOnlyForAgent), [kiroSessionChatOnlyForAgent]);
    const mergedKiroWeek = useMemo(() => mergeWeekTable(kiroAgentQuestionWeek), [kiroAgentQuestionWeek]);
    const mergedKiroSessionWeek = useMemo(() => mergeWeekTable(kiroAgentSessionWeek), [kiroAgentSessionWeek]);
    const mergedKiroVisitorWeek = useMemo(() => mergeWeekTable(kiroAgentVisitorWeek), [kiroAgentVisitorWeek]);
    const mergedKiroUserWeek = useMemo(() => mergeWeekTable(kiroAgentUserWeek), [kiroAgentUserWeek]);
    const mergedKiroAgentTrend = useMemo(() => mergeAgentTrendSeries(kiroAgentQuestionTrend), [kiroAgentQuestionTrend]);

    const totalAgents = mergedQuestionForAgent?.common?.length || 0;

    const [userRankAtTop, setUserRankAtTop] = useState(true);
    const [userRankAtBottom, setUserRankAtBottom] = useState(false);
    const [userRankScrollable, setUserRankScrollable] = useState(false);
    const [questionRankAtTop, setQuestionRankAtTop] = useState(true);
    const [questionRankAtBottom, setQuestionRankAtBottom] = useState(false);
    const [questionRankScrollable, setQuestionRankScrollable] = useState(false);
    const userRankNodeRef = useRef(null);
    const questionRankNodeRef = useRef(null);
    const handleRankScroll = useCallback((e, setAtTop, setAtBottom) => {
        const { scrollTop, scrollHeight, clientHeight } = e.target;
        setAtTop(scrollTop <= 5);
        setAtBottom(scrollTop + clientHeight >= scrollHeight - 5);
    }, []);
    const scrollRank = useCallback((ref, direction) => {
        if (ref.current) ref.current.scrollBy({ top: direction * 80, behavior: 'smooth' });
    }, []);
    const userRankRef = useCallback((node) => {
        userRankNodeRef.current = node;
        if (node) setUserRankScrollable(node.scrollHeight > node.clientHeight);
    }, [mergedUserForAgent]);
    const questionRankRef = useCallback((node) => {
        questionRankNodeRef.current = node;
        if (node) setQuestionRankScrollable(node.scrollHeight > node.clientHeight);
    }, [mergedQuestionForAgent]);

    const [weekTableAtTop, setWeekTableAtTop] = useState(true);
    const [weekTableAtBottom, setWeekTableAtBottom] = useState(false);
    const [weekTableScrollable, setWeekTableScrollable] = useState(false);
    const weekTableNodeRef = useRef(null);
    const weekTableRef = useCallback((node) => {
        weekTableNodeRef.current = node;
        if (node) setWeekTableScrollable(node.scrollHeight > node.clientHeight);
    }, [mergedKiroWeek, mergedKiroSessionWeek, mergedKiroUserWeek, weekMetric]);

    const [skillTableAtTop, setSkillTableAtTop] = useState(true);
    const [skillTableAtBottom, setSkillTableAtBottom] = useState(false);
    const [skillTableScrollable, setSkillTableScrollable] = useState(false);
    const skillTableNodeRef = useRef(null);
    const skillTableRef = useCallback((node) => {
        skillTableNodeRef.current = node;
        if (node) setSkillTableScrollable(node.scrollHeight > node.clientHeight);
    }, [skillInvocationWeek]);

    const totalVisits = (mergedSessionForAgent?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);

    const cards = [
        { label: 'Users', value: kiroUserCount, tooltip: 'Distinct users (eid) from Kiro CLI' },
        { label: 'Visits', value: totalVisits, tooltip: 'Total agent visits (session_id per agent from both tables)' },
        { label: 'Sessions', value: kiroSessionQuestionCount, tooltip: 'Distinct session_id from chat history only' },
        { label: 'Questions', value: kiroQuestionCount, tooltip: 'Total questions asked via Kiro CLI across all available agents' },
    ];

    const [scrollVisible, setScrollVisible] = useState(false);
    const [agentCollapsed, setAgentCollapsed] = useState(false);
    const [skillCollapsed, setSkillCollapsed] = useState(false);
    const dashboardRef = useRef(null);
    const handleDashboardMouseMove = useCallback((e) => {
        const rect = dashboardRef.current?.getBoundingClientRect();
        if (rect) setScrollVisible(rect.right - e.clientX <= 50);
    }, []);
    const handleDashboardMouseLeave = useCallback(() => setScrollVisible(false), []);

    return (
        <div
            ref={dashboardRef}
            className={cx(styles.dashboard, styles.fadeIn, scrollVisible && 'scrollVisible')}
            onMouseMove={handleDashboardMouseMove}
            onMouseLeave={handleDashboardMouseLeave}
        >
            {/* ─── Section Title: Agent ─── */}
            <div className={styles.sectionTitle} onClick={() => setAgentCollapsed(!agentCollapsed)} style={{ cursor: 'pointer' }}>
                Agent Statistics <span style={{ fontSize: 10, opacity: 0.5, marginLeft: 4 }}>{agentCollapsed ? '▶' : '▼'}</span>
            </div>
            {!agentCollapsed && (<>

            {/* ─── Top: Stat Cards (left) + User Rank + Question Rank + Visitor Trend (right) ─── */}
            <div className={styles.topRow} style={{ gridTemplateColumns: '200px 1fr 200px 200px', gridTemplateRows: '320px' }}>
                <div className={styles.cardRow} style={{ gridTemplateColumns: '1fr', gridTemplateRows: 'repeat(3, 1fr)', gap: 8 }}>
                    <div className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[0], padding: '12px 16px 14px', display: 'flex', flexDirection: 'row', alignItems: 'flex-start', justifyContent: 'space-between', gap: 12, overflow: 'hidden' }}>
                        <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                            <div className="stat-label">Agents</div>
                            <div className="stat-value">{totalAgents}</div>
                        </div>
                        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 4, flex: 1, overflow: 'hidden' }}>
                            {(mergedQuestionForAgent?.common || []).slice(0, 5).map((name, i) => (
                                <span key={i} style={{ fontSize: 9, padding: '2px 6px', borderRadius: 3, background: 'transparent', border: '1px dashed rgba(204,204,204,0.7)', color: '#999', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', textAlign: 'center', ...(i === 0 ? { gridColumn: '1 / -1', justifySelf: 'end' } : {}) }}>{name}</span>
                            ))}
                            {(mergedQuestionForAgent?.common || []).length > 5 && <span style={{ fontSize: 9, opacity: 0.5, gridColumn: '1 / -1', justifySelf: 'end' }}>+{(mergedQuestionForAgent?.common || []).length - 5}</span>}
                        </div>
                        <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                    </div>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                        {cards.slice(0, 2).map((card, i) => (
                            <div key={i} className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[i + 1] }}>
                                <div className="stat-label">{card.label}</div>
                                <div className="stat-value">{card.value}</div>
                                <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                            </div>
                        ))}
                    </div>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                        {cards.slice(2, 4).map((card, i) => (
                            <div key={i} className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[i + 3] }}>
                                <div className="stat-label">{card.label}</div>
                                <div className="stat-value">{card.value}</div>
                                <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                            </div>
                        ))}
                    </div>
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, padding: '12px 14px', position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title="Last 7 days from today" placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">Agent 7 Days (Kiro CLI)</span></Tooltip>
                        <div className="panel-actions" style={{ gap: 4 }}>
                            {['question', 'session', 'user'].map(m => (
                                <span key={m} onClick={() => setWeekMetric(m)} style={{ cursor: 'pointer', padding: '3px 10px', borderRadius: 10, fontSize: 11, opacity: 0.7, fontWeight: weekMetric === m ? 600 : 400, border: weekMetric === m ? '1px solid rgba(69,113,209,0.3)' : '1px solid transparent', color: weekMetric === m ? '#e6a817' : theme.pageHeaderTitleColor, userSelect: 'none', transition: 'all 0.2s' }}>
                                    {m.charAt(0).toUpperCase() + m.slice(1) + 's'}
                                </span>
                            ))}
                        </div>
                    </div>
                    <div className="panel-body" ref={weekTableRef} style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }} onScroll={(e) => handleRankScroll(e, setWeekTableAtTop, setWeekTableAtBottom)}>
                        <table className={styles.dataTable}>
                            <thead>
                                <tr>{COLS.map(c => <th key={c.key}>{c.title}</th>)}</tr>
                            </thead>
                            <tbody>
                                {(weekMetric === 'session' ? (mergedKiroSessionWeek || []) : weekMetric === 'user' ? (mergedKiroUserWeek || []) : (mergedKiroWeek || [])).map((row, i) => (
                                    <tr key={i}>
                                        {COLS.map(c => <td key={c.key}>{row[c.key]}</td>)}
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                    {weekTableScrollable && !weekTableAtTop && <span className={cx(styles.scrollHint, styles.scrollHintUp)} onClick={() => scrollRank(weekTableNodeRef, -1)}>↑</span>}
                    {weekTableScrollable && !weekTableAtBottom && <span className={cx(styles.scrollHint, styles.scrollHintDown)} onClick={() => scrollRank(weekTableNodeRef, 1)}>↓</span>}
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ padding: '12px 14px', overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`User Rank (${durationLabel})`}</span></Tooltip>
                    </div>
                    <div className="panel-body scrollable" ref={userRankRef} style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }} onScroll={(e) => handleRankScroll(e, setUserRankAtTop, setUserRankAtBottom)}>
                        {(mergedUserForAgent?.common || []).map((name, i) => {
                            const val = mergedUserForAgent?.series?.[0]?.values?.[i] || 0;
                            const total = (mergedUserForAgent?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const max = Math.max(...(mergedUserForAgent?.series?.[0]?.values || [1]));
                            const pct = total > 0 ? ((val / total) * 100).toFixed(1) : '0.0';
                            return (
                                <div key={i} className={styles.rankItem}>
                                    <div style={{ fontSize: 12, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', color: '#b0a060', marginBottom: 3 }}>{name}</div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                                        <div style={{ width: 110, height: 6, borderRadius: 3, background: 'rgba(69,113,209,0.12)', overflow: 'hidden' }}>
                                            <div style={{ width: `${(val / max) * 100}%`, height: '100%', borderRadius: 3, background: BAR_COLORS[i % BAR_COLORS.length] }} />
                                        </div>
                                        <span style={{ fontWeight: 600, fontSize: 11, opacity: 0.5 }}>{val}<span style={{ color: '#ce93d8' }}>({pct}%)</span></span>
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                    {userRankScrollable && !userRankAtTop && <span className={cx(styles.scrollHint, styles.scrollHintUp)} onClick={() => scrollRank(userRankNodeRef, -1)}>↑</span>}
                    {userRankScrollable && !userRankAtBottom && <span className={cx(styles.scrollHint, styles.scrollHintDown)} onClick={() => scrollRank(userRankNodeRef, 1)}>↓</span>}
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ padding: '12px 14px', overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`Q Rank (${durationLabel})`}</span></Tooltip>
                    </div>
                    <div className="panel-body scrollable" ref={questionRankRef} style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }} onScroll={(e) => handleRankScroll(e, setQuestionRankAtTop, setQuestionRankAtBottom)}>
                        {(mergedQuestionForAgent?.common || []).map((name, i) => {
                            const val = mergedQuestionForAgent?.series?.[0]?.values?.[i] || 0;
                            const total = (mergedQuestionForAgent?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const max = Math.max(...(mergedQuestionForAgent?.series?.[0]?.values || [1]));
                            const pct = total > 0 ? ((val / total) * 100).toFixed(1) : '0.0';
                            return (
                                <div key={i} className={styles.rankItem}>
                                    <div style={{ fontSize: 12, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', color: '#b0a060', marginBottom: 3 }}>{name}</div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                                        <div style={{ width: 110, height: 6, borderRadius: 3, background: 'rgba(69,113,209,0.12)', overflow: 'hidden' }}>
                                            <div style={{ width: `${(val / max) * 100}%`, height: '100%', borderRadius: 3, background: BAR_COLORS[i % BAR_COLORS.length] }} />
                                        </div>
                                        <span style={{ fontWeight: 600, fontSize: 11, opacity: 0.5 }}>{val}<span style={{ color: '#ce93d8' }}>({pct}%)</span></span>
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                    {questionRankScrollable && !questionRankAtTop && <span className={cx(styles.scrollHint, styles.scrollHintUp)} onClick={() => scrollRank(questionRankNodeRef, -1)}>↑</span>}
                    {questionRankScrollable && !questionRankAtBottom && <span className={cx(styles.scrollHint, styles.scrollHintDown)} onClick={() => scrollRank(questionRankNodeRef, 1)}>↓</span>}
                </div>
            </div>

            {/* ─── Row 2: Stacked Area (left) + 7 Days Table (right) ─── */}
            <div className={styles.middleRow}>
                <div className={cx(styles.panel, styles.trendPanel, themeEdsConfig)}>
                    <div className="panel-header">
                        <Tooltip title={[0, 5].includes(selectedDropdownValue['selectedDropdownValue']) ? `Last ${durationDays} days from today` : selectedDropdownValue['selectedDropdownValue'] === 4 ? 'Up to last completed month' : 'Up to last completed week (Mon ~ +6 days)'} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{t('genAi.visitTrend') + ` (Kiro CLI · ${durationLabel})`}</span></Tooltip>
                        <div className="panel-actions" style={{ marginRight: 20, gap: 4 }}>
                            {['question', 'session', 'visitor', 'user'].map(m => (
                                <span key={m} onClick={() => setSelectedRadio(m)} style={{ cursor: 'pointer', padding: '3px 10px', borderRadius: 10, fontSize: 11, opacity: 0.7, fontWeight: selectedRadio === m ? 600 : 400, background: selectedRadio === m ? 'transparent' : 'transparent', border: selectedRadio === m ? '1px solid rgba(69,113,209,0.3)' : '1px solid transparent', color: selectedRadio === m ? '#e6a817' : theme.pageHeaderTitleColor, userSelect: 'none', transition: 'all 0.2s' }}>
                                    {m.charAt(0).toUpperCase() + m.slice(1) + 's'}
                                </span>
                            ))}
                        </div>
                    </div>
                    <div className="panel-body" style={{ minHeight: 260, position: 'relative' }}>
                        <div style={selectedRadio === 'session' ? undefined : { position: 'absolute', top: 0, left: 0, right: 0, visibility: 'hidden', pointerEvents: 'none' }}>
                            {hasData(kiroSessionCountTrend) && <StackedAreaChart
                                id="kiroSessionLine"
                                data={kiroSessionCountTrend}
                                height={260}
                                colorScale={donutColor}
                                y={{ unit: 'Count' }}
                                margin={{ left: 35 }}
                                x={{ scaleType: 'time', tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0 ? '%b %d' : selectedDropdownValue['selectedDropdownValue'] === 4 ? '%y %b' : '%y W%V' }}
                                format={{ input: '%Y-%m-%d' }}
                                tooltip={{ format: selectedDropdownValue['selectedDropdownValue'] === 0 ? { title: '%d %B', value: 'd' } : selectedDropdownValue['selectedDropdownValue'] === 4 ? { title: '%B %Y', value: 'd' } : { title: 'W%V (%b %d ~ +6d)', value: 'd' } }}
                                legend={{ isHidden: true }}
                                interpolation={{ name: 'curve-monotone-x' }}
                            />}
                        </div>
                        <div style={selectedRadio === 'question' ? undefined : { position: 'absolute', top: 0, left: 0, right: 0, visibility: 'hidden', pointerEvents: 'none' }}>
                            {hasData(kiroQuestionCountTrend) && <StackedAreaChart
                                id="kiroQuestionLine"
                                data={kiroQuestionCountTrend}
                                height={260}
                                colorScale={donutColor}
                                y={{ unit: 'Count' }}
                                margin={{ left: 35 }}
                                x={{ scaleType: 'time', tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0 ? '%b %d' : selectedDropdownValue['selectedDropdownValue'] === 4 ? '%y %b' : '%y W%V' }}
                                format={{ input: '%Y-%m-%d' }}
                                tooltip={{ format: selectedDropdownValue['selectedDropdownValue'] === 0 ? { title: '%d %B', value: 'd' } : selectedDropdownValue['selectedDropdownValue'] === 4 ? { title: '%B %Y', value: 'd' } : { title: 'W%V (%b %d ~ +6d)', value: 'd' } }}
                                legend={{ isHidden: true }}
                                interpolation={{ name: 'curve-monotone-x' }}
                            />}
                        </div>
                        <div style={selectedRadio === 'visitor' ? undefined : { position: 'absolute', top: 0, left: 0, right: 0, visibility: 'hidden', pointerEvents: 'none' }}>
                            {hasData(kiroVisitorCountTrend) && <StackedAreaChart
                                id="kiroVisitorLine"
                                data={kiroVisitorCountTrend}
                                height={260}
                                colorScale={donutColor}
                                y={{ unit: 'Count' }}
                                margin={{ left: 35 }}
                                x={{ scaleType: 'time', tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0 ? '%b %d' : selectedDropdownValue['selectedDropdownValue'] === 4 ? '%y %b' : '%y W%V' }}
                                format={{ input: '%Y-%m-%d' }}
                                tooltip={{ format: selectedDropdownValue['selectedDropdownValue'] === 0 ? { title: '%d %B', value: 'd' } : selectedDropdownValue['selectedDropdownValue'] === 4 ? { title: '%B %Y', value: 'd' } : { title: 'W%V (%b %d ~ +6d)', value: 'd' } }}
                                legend={{ isHidden: true }}
                                interpolation={{ name: 'curve-monotone-x' }}
                            />}
                        </div>
                        <div style={selectedRadio === 'user' ? undefined : { position: 'absolute', top: 0, left: 0, right: 0, visibility: 'hidden', pointerEvents: 'none' }}>
                            {hasData(kiroUserCountTrend) && <StackedAreaChart
                                id="kiroUserLine"
                                data={kiroUserCountTrend}
                                height={260}
                                colorScale={donutColor}
                                y={{ unit: 'Count' }}
                                margin={{ left: 35 }}
                                x={{ scaleType: 'time', tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0 ? '%b %d' : selectedDropdownValue['selectedDropdownValue'] === 4 ? '%y %b' : '%y W%V' }}
                                format={{ input: '%Y-%m-%d' }}
                                tooltip={{ format: selectedDropdownValue['selectedDropdownValue'] === 0 ? { title: '%d %B', value: 'd' } : selectedDropdownValue['selectedDropdownValue'] === 4 ? { title: '%B %Y', value: 'd' } : { title: 'W%V (%b %d ~ +6d)', value: 'd' } }}
                                legend={{ isHidden: true }}
                                interpolation={{ name: 'curve-monotone-x' }}
                            />}
                        </div>
                    </div>
                </div>
                <div className={cx(styles.panel, styles.rightPanel, themeEdsConfig)}>
                    <div className="panel-header">
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">Peak Hours (Kiro CLI · {durationLabel})</span></Tooltip>
                    </div>
                    <div className="panel-body">
                        {<BarChart
                            id="kiroPeakHoursBar"
                            data={kiroPeakHours?.[selectedRadio] || { common: [...Array(24)].map((_, i) => String(i).padStart(2, '0')), series: [{ name: 'Count', values: Array(24).fill(0) }] }}
                            vertical
                            height={260}
                            colorScale={donutColor}
                            y={{ unit: 'Count', min: 0, max: Math.max(1, ...(kiroPeakHours?.[selectedRadio]?.series?.[0]?.values || [0])) }}
                            margin={{ left: 35 }}
                            legend={{ isHidden: true }}
                        />}
                    </div>
                </div>
            </div>

            {/* ─── Row 3: Donut (left) + Bar Chart (right) with Question/Visitor/Session toggle ─── */}
            <div className={styles.bottomRow}>
                <div className={cx(styles.panel, styles.donutPanel, themeEdsConfig)}>
                    <div className="panel-header" style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }}>
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`Usage Pie (${durationLabel})`}</span></Tooltip>
                        <div className="panel-actions" style={{ marginLeft: 0, gap: 2 }}>
                            {['question', 'visitor', 'session'].map(m => (
                                <span key={m} onClick={() => setAgentMetric(m)} style={{ cursor: 'pointer', padding: '2px 5px', borderRadius: 10, fontSize: 11, opacity: 0.7, fontWeight: agentMetric === m ? 600 : 400, background: agentMetric === m ? 'transparent' : 'transparent', border: agentMetric === m ? '1px solid rgba(69,113,209,0.3)' : '1px solid transparent', color: agentMetric === m ? '#e6a817' : theme.pageHeaderTitleColor, userSelect: 'none', transition: 'all 0.2s' }}>
                                    {m.charAt(0).toUpperCase() + m.slice(1) + 's'}
                                </span>
                            ))}
                        </div>
                    </div>
                    <div className="panel-body">
                        {agentMetric === 'visitor' ? (
                            <Donut
                                key="visitor"
                                id="kiroAgentVisitorDonut"
                                data={{ series: (mergedSessionForAgent?.common || []).map((name, i) => ({ name, values: [(mergedSessionForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
                                showValue
                                unit="V"
                                legend={{ isHidden: true }}
                                colorScale={donutColor}
                            />
                        ) : agentMetric === 'session' ? (
                            <Donut
                                key="session"
                                id="kiroAgentSessionDonut"
                                data={{ series: (mergedSessionChatOnlyForAgent?.common || []).map((name, i) => ({ name, values: [(mergedSessionChatOnlyForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
                                showValue
                                unit="S"
                                legend={{ isHidden: true }}
                                colorScale={donutColor}
                            />
                        ) : (
                            <Donut
                                key="question"
                                id="kiroAgentQuestionDonut"
                                data={{ series: (mergedQuestionForAgent?.common || []).map((name, i) => ({ name, values: [(mergedQuestionForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
                                showValue
                                unit="Q"
                                legend={{ isHidden: true }}
                                colorScale={donutColor}
                            />
                        )}
                    </div>
                </div>
                <div className={cx(styles.panel, styles.rightPanel, themeEdsConfig)}>
                    <div className="panel-header">
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`${agentMetric === 'visitor' ? 'Visitor' : agentMetric === 'session' ? 'Session' : 'Question'} Breakdown (${durationLabel})`}</span></Tooltip>
                    </div>
                    <div className="panel-body">
                        {agentMetric === 'visitor' ? (
                            hasData(mergedSessionForAgent) && <BarChart
                                id="kiroAgentVisitorBar"
                                data={mergedSessionForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (mergedSessionForAgent?.common?.length || 1) * 36)}
                                colorScale={donutColor}
                                x={{ unit: 'Count' }}
                                margin={{ left: 10 }}
                            />
                        ) : agentMetric === 'session' ? (
                            hasData(mergedSessionChatOnlyForAgent) && <BarChart
                                id="kiroAgentSessionBar"
                                data={mergedSessionChatOnlyForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (mergedSessionChatOnlyForAgent?.common?.length || 1) * 36)}
                                colorScale={donutColor}
                                x={{ unit: 'Count' }}
                                margin={{ left: 10 }}
                            />
                        ) : (
                            hasData(mergedQuestionForAgent) && <BarChart
                                id="kiroAgentQuestionBar"
                                data={mergedQuestionForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (mergedQuestionForAgent?.common?.length || 1) * 36)}
                                colorScale={donutColor}
                                x={{ unit: 'Count' }}
                                margin={{ left: 10 }}
                            />
                        )}
                    </div>
                </div>
            </div>

            {/* ─── Row 4: Agent Question Trend (full width) ─── */}
            <div className={cx(styles.panel, styles.trendPanel, themeEdsConfig)}>
                <div className="panel-header">
                    <Tooltip title={[0, 5].includes(selectedDropdownValue['selectedDropdownValue']) ? `Last ${durationDays} days from today` : selectedDropdownValue['selectedDropdownValue'] === 4 ? 'Up to last completed month' : 'Up to last completed week (Mon ~ +6 days)'} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{t("genAi.agentQuestionTrend") + ` (Kiro CLI · ${durationLabel})`}</span></Tooltip>
                </div>
                <div className="panel-body">
                    {hasData(mergedKiroAgentTrend) && <LineChart
                        id="kiroAgentQuestionTrendLine"
                        data={mergedKiroAgentTrend}
                        height={200}
                        colorScale={donutColor}
                        y={{ unit: 'Count' }}
                        margin={{ left: 35 }}
                        x={{
                            isTime: true,
                            tickFormat: selectedDropdownValue['selectedDropdownValue'] === 0 ? '%b %d' : selectedDropdownValue['selectedDropdownValue'] === 4 ? '%y %b' : '%y W%V'
                        }}
                        tooltip={{
                            format: selectedDropdownValue['selectedDropdownValue'] === 0 ? { title: '%d %B', value: 'd' } : selectedDropdownValue['selectedDropdownValue'] === 4 ? { title: '%B %Y', value: 'd' } : { title: 'W%V (%b %d ~ +6d)', value: 'd' }
                        }}
                        legend={{ isTruncated: false }}
                        interpolation={{ name: 'curve-monotone-x', showMarkers: true }}
                    />}
                </div>
            </div>

            {/* ─── Section Title: Skill ─── */}
            </>)}
            <div className={styles.sectionTitle} onClick={() => setSkillCollapsed(!skillCollapsed)} style={{ cursor: 'pointer' }}>
                Skill Statistics <span style={{ fontSize: 10, opacity: 0.5, marginLeft: 4 }}>{skillCollapsed ? '▶' : '▼'}</span>
            </div>
            {!skillCollapsed && (<>

            {/* ─── Skill: Cards + User Rank + Invocation Rank ─── */}
            <div className={styles.topRow} style={{ gridTemplateColumns: '220px 1fr 200px 200px', gridTemplateRows: '260px' }}>
                <div className={styles.cardRow} style={{ gridTemplateColumns: '1fr 1fr', gridTemplateRows: '1fr 1fr', gap: 10 }}>
                    {[
                        { label: 'Users', value: skillUserCount, accent: CARD_ACCENTS[0] },
                        { label: 'Skills', value: skillCount, accent: CARD_ACCENTS[1] },
                        { label: 'Sessions', value: skillSessionCount, accent: CARD_ACCENTS[2] },
                        { label: 'Invocations', value: skillInvocationCount, accent: CARD_ACCENTS[3] },
                    ].map((card, i) => (
                        <div key={i} className={styles.statCard} style={{ '--card-accent': card.accent }}>
                            <div className="stat-label">{card.label}</div>
                            <div className="stat-value">{card.value}</div>
                            <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                        </div>
                    ))}
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, padding: '12px 14px', position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title="Last 7 days from today" placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">Skill Invocations (7 Days)</span></Tooltip>
                    </div>
                    <div className="panel-body" ref={skillTableRef} style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }} onScroll={(e) => handleRankScroll(e, setSkillTableAtTop, setSkillTableAtBottom)}>
                        <table className={styles.dataTable}>
                            <thead>
                                <tr>{COLS.map(c => <th key={c.key}>{c.key === 'agent' ? 'Skill' : c.title}</th>)}</tr>
                            </thead>
                            <tbody>
                                {(skillInvocationWeek || []).map((row, i) => (
                                    <tr key={i}>
                                        {COLS.map(c => <td key={c.key}>{row[c.key]}</td>)}
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                    {skillTableScrollable && !skillTableAtTop && <span className={cx(styles.scrollHint, styles.scrollHintUp)} onClick={() => scrollRank(skillTableNodeRef, -1)}>↑</span>}
                    {skillTableScrollable && !skillTableAtBottom && <span className={cx(styles.scrollHint, styles.scrollHintDown)} onClick={() => scrollRank(skillTableNodeRef, 1)}>↓</span>}
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ padding: '12px 14px', overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`User Rank (${durationLabel})`}</span></Tooltip>
                    </div>
                    <div className="panel-body" style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }}>
                        {(skillUserRank?.common || []).map((name, i) => {
                            const val = skillUserRank?.series?.[0]?.values?.[i] || 0;
                            const max = Math.max(...(skillUserRank?.series?.[0]?.values || [1]));
                            const total = (skillUserRank?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const pct = total > 0 ? ((val / total) * 100).toFixed(1) : '0.0';
                            return (
                                <div key={i} className={styles.rankItem}>
                                    <div style={{ fontSize: 12, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', color: '#b0a060', marginBottom: 3 }}>{name}</div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                                        <div style={{ width: 110, height: 6, borderRadius: 3, background: 'rgba(69,113,209,0.12)', overflow: 'hidden' }}>
                                            <div style={{ width: `${(val / max) * 100}%`, height: '100%', borderRadius: 3, background: BAR_COLORS[i % BAR_COLORS.length] }} />
                                        </div>
                                        <span style={{ fontWeight: 600, fontSize: 11, opacity: 0.5 }}>{val}<span style={{ color: '#ce93d8' }}>({pct}%)</span></span>
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ padding: '12px 14px', overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{`Invoke Rank (${durationLabel})`}</span></Tooltip>
                    </div>
                    <div className="panel-body" style={{ overflowY: 'auto', flex: 1, scrollbarWidth: 'none' }}>
                        {(skillInvocationRank?.common || []).map((name, i) => {
                            const val = skillInvocationRank?.series?.[0]?.values?.[i] || 0;
                            const max = Math.max(...(skillInvocationRank?.series?.[0]?.values || [1]));
                            const total = (skillInvocationRank?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const pct = total > 0 ? ((val / total) * 100).toFixed(1) : '0.0';
                            return (
                                <div key={i} className={styles.rankItem}>
                                    <div style={{ fontSize: 12, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', color: '#b0a060', marginBottom: 3 }}>{name}</div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                                        <div style={{ width: 110, height: 6, borderRadius: 3, background: 'rgba(69,113,209,0.12)', overflow: 'hidden' }}>
                                            <div style={{ width: `${(val / max) * 100}%`, height: '100%', borderRadius: 3, background: BAR_COLORS[i % BAR_COLORS.length] }} />
                                        </div>
                                        <span style={{ fontWeight: 600, fontSize: 11, opacity: 0.5 }}>{val}<span style={{ color: '#ce93d8' }}>({pct}%)</span></span>
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                </div>
            </div>
            </>)}
        </div>
    );
}

export default KiroStats;
