import { LineChart, BarChart, StackedAreaChart, Donut } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { ColorScale } from '@eds/vanilla';
import { useState, useMemo, useRef, useCallback } from "react";
import { Tooltip } from "antd";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { useStyles } from "./VistorStyle.jsx";
import { normalizeAgentName } from "./agentMerge.js";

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

function mergeTrends(a, b) {
    if (!a?.series?.length) return b;
    if (!b?.series?.length) return a;
    return {
        common: a.common,
        series: a.series.map((s, i) => ({
            ...s,
            values: s.values.map((v, j) => v + (b.series[i]?.values[j] || 0))
        }))
    };
}

function mergeAgentQuestions(a, b, seriesName = 'Question') {
    if (!a?.common?.length && !b?.common?.length) return a;
    const map = {};
    (a?.common || []).forEach((name, i) => { map[name] = (map[name] || 0) + (a.series?.[0]?.values?.[i] || 0); });
    (b?.common || []).forEach((name, i) => { map[name] = (map[name] || 0) + (b.series?.[0]?.values?.[i] || 0); });
    const merged = {};
    Object.entries(map).forEach(([name, val]) => {
        const k = normalizeAgentName(name);
        merged[k] = (merged[k] || 0) + val;
    });
    const sorted = Object.entries(merged).sort((a, b) => b[1] - a[1]);
    return { common: sorted.map(([k]) => k), series: [{ name: seriesName, values: sorted.map(([, v]) => v) }] };
}

function mergeWeekTables(a, b) {
    const keys = ['today', 'yesterday', 'twoDaysAgo', 'threeDaysAgo', 'fourDaysAgo', 'fiveDaysAgo', 'sixDaysAgo', 'week'];
    const map = {};
    [...(a || []), ...(b || [])].forEach(row => {
        const name = normalizeAgentName(row.agent);
        if (map[name]) { keys.forEach(k => { map[name][k] = (map[name][k] || 0) + (row[k] || 0); }); }
        else { map[name] = { ...row, agent: name }; }
    });
    return Object.values(map).sort((a, b) => (b.today || 0) - (a.today || 0) || (b.yesterday || 0) - (a.yesterday || 0) || (b.twoDaysAgo || 0) - (a.twoDaysAgo || 0) || (b.threeDaysAgo || 0) - (a.threeDaysAgo || 0) || (b.fourDaysAgo || 0) - (a.fourDaysAgo || 0) || (b.fiveDaysAgo || 0) - (a.fiveDaysAgo || 0) || (b.sixDaysAgo || 0) - (a.sixDaysAgo || 0) || a.agent.localeCompare(b.agent));
}

function mergeAgentTrends(a, b) {
    if (!a?.series?.length && !b?.series?.length) return a || b;
    const allSeries = [...(a?.series || []), ...(b?.series || [])];
    const map = {};
    allSeries.forEach(s => {
        const name = normalizeAgentName(s.name);
        if (map[name]) { map[name] = map[name].map((v, i) => v + (s.values[i] || 0)); }
        else { map[name] = [...(s.values || [])]; }
    });
    return { common: a?.common || b?.common, series: Object.entries(map).map(([name, values]) => ({ name, group: 'a', values })) };
}

function CombinedStats({
    selectedDropdownValue,
    activeTab,
    visitCount,
    webUserCount,
    questionCount,
    sessionCount,
    sessionQuestionCount,
    questionForAgent,
    userForAgent,
    sessionForAgent,
    sessionCountTrend,
    questionCountTrend,
    visitCountTrend,
    webUserCountTrend,
    agentQuestionWeek,
    agentSessionWeek,
    agentUserWeek,
    agentQuestionTrend,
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
    kiroAgentUserWeek,
    kiroAgentQuestionTrend,
    peakHours,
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
    const [weekMetric, setWeekMetric] = useState('question');

    const combinedQuestionForAgent = useMemo(() => mergeAgentQuestions(questionForAgent, kiroQuestionForAgent, 'Question'), [questionForAgent, kiroQuestionForAgent]);
    const combinedUserForAgent = useMemo(() => mergeAgentQuestions(userForAgent, kiroUserForAgent, 'User'), [userForAgent, kiroUserForAgent]);
    const combinedSessionForAgent = useMemo(() => mergeAgentQuestions(sessionForAgent, kiroSessionForAgent, 'Visitor'), [sessionForAgent, kiroSessionForAgent]);
    const combinedSessionChatOnlyForAgent = useMemo(() => mergeAgentQuestions(sessionForAgent, kiroSessionChatOnlyForAgent, 'Session'), [sessionForAgent, kiroSessionChatOnlyForAgent]);
    const totalAgents = combinedQuestionForAgent?.common?.length || 0;

    const totalVisitor = useMemo(() => {
        const kiroTotal = mergeAgentQuestions(kiroSessionForAgent, null)?.series?.[0]?.values?.reduce((a, b) => a + b, 0) || 0;
        return (visitCount || 0) + kiroTotal;
    }, [visitCount, kiroSessionForAgent]);
    const totalQuestion = (questionCount || 0) + (kiroQuestionCount || 0);
    const totalSession = (sessionCount || 0) + (kiroSessionQuestionCount || 0);

    const combinedVisitorTrend = useMemo(() => mergeTrends(visitCountTrend, kiroVisitorCountTrend), [visitCountTrend, kiroVisitorCountTrend]);
    const combinedPeakHours = useMemo(() => {
        if (!peakHours && !kiroPeakHours) return null;
        const common = [...Array(24)].map((_, i) => String(i).padStart(2, '0'));
        const metrics = ['question', 'session', 'visitor', 'user'];
        const result = {};
        metrics.forEach(m => {
            const web = peakHours?.[m]?.series?.[0]?.values || Array(24).fill(0);
            const kiro = kiroPeakHours?.[m]?.series?.[0]?.values || Array(24).fill(0);
            result[m] = { common, series: [{ name: peakHours?.[m]?.series?.[0]?.name || m, values: web.map((v, i) => v + (kiro[i] || 0)) }] };
        });
        return result;
    }, [peakHours, kiroPeakHours]);
    const combinedUserTrend = useMemo(() => mergeTrends(webUserCountTrend, kiroUserCountTrend), [webUserCountTrend, kiroUserCountTrend]);
    const questionCountTrendTotal = useMemo(() => {
        if (!questionCountTrend?.series?.length) return questionCountTrend;
        const values = questionCountTrend.series[0].values.map((v, i) =>
            v + (questionCountTrend.series[1]?.values[i] || 0)
        );
        return { series: [{ name: "Question", group: "a", values }], common: questionCountTrend.common || [] };
    }, [questionCountTrend]);
    const combinedSessionTrend = useMemo(() => mergeTrends(sessionCountTrend, kiroSessionCountTrend), [sessionCountTrend, kiroSessionCountTrend]);
    const combinedQuestionTrend = useMemo(() => mergeTrends(questionCountTrendTotal, kiroQuestionCountTrend), [questionCountTrendTotal, kiroQuestionCountTrend]);

    const combinedWeek = useMemo(() => mergeWeekTables(agentQuestionWeek, kiroAgentQuestionWeek), [agentQuestionWeek, kiroAgentQuestionWeek]);
    const combinedSessionWeek = useMemo(() => mergeWeekTables(agentSessionWeek, kiroAgentSessionWeek), [agentSessionWeek, kiroAgentSessionWeek]);
    const combinedUserWeek = useMemo(() => mergeWeekTables(agentUserWeek, kiroAgentUserWeek), [agentUserWeek, kiroAgentUserWeek]);
    const combinedAgentTrend = useMemo(() => mergeAgentTrends(agentQuestionTrend, kiroAgentQuestionTrend), [agentQuestionTrend, kiroAgentQuestionTrend]);

    const [agentMetric, setAgentMetric] = useState('question');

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
    }, [combinedUserForAgent]);
    const questionRankRef = useCallback((node) => {
        questionRankNodeRef.current = node;
        if (node) setQuestionRankScrollable(node.scrollHeight > node.clientHeight);
    }, [combinedQuestionForAgent]);

    const [weekTableAtTop, setWeekTableAtTop] = useState(true);
    const [weekTableAtBottom, setWeekTableAtBottom] = useState(false);
    const [weekTableScrollable, setWeekTableScrollable] = useState(false);
    const weekTableNodeRef = useRef(null);
    const weekTableRef = useCallback((node) => {
        weekTableNodeRef.current = node;
        if (node) setWeekTableScrollable(node.scrollHeight > node.clientHeight);
    }, [combinedWeek, combinedSessionWeek, combinedUserWeek, weekMetric]);

    const totalUsers = (webUserCount || 0) + (kiroUserCount || 0);

    const cards = [
        { label: 'Users', value: totalUsers, tooltip: 'Unique users across Web Portal and Kiro CLI' },
        { label: 'Visits', value: totalVisitor, tooltip: 'Total login visits on Web Portal + agent session visits on Kiro CLI' },
        { label: 'Sessions', value: totalSession, tooltip: 'Web Portal chat sessions + Kiro CLI sessions with chat history' },
        { label: 'Questions', value: totalQuestion, tooltip: 'Total questions asked on Web Portal and Kiro CLI' },
    ];

    const [scrollVisible, setScrollVisible] = useState(false);

    return (
        <div
            className={cx(styles.dashboard, styles.fadeIn, scrollVisible && 'scrollVisible')}
            onMouseMove={(e) => setScrollVisible(e.currentTarget.getBoundingClientRect().right - e.clientX <= 50)}
            onMouseLeave={() => setScrollVisible(false)}
        >
            <div className={styles.sectionTitle}>Agent Statistics</div>
            {/* ─── Top: Stat Cards (left) + Visitor Trend (right) ─── */}
            <div className={styles.topRow} style={{ gridTemplateColumns: '200px 1fr 200px 200px', gridTemplateRows: '320px' }}>
                <div className={styles.cardRow} style={{ gridTemplateColumns: '1fr', gridTemplateRows: 'repeat(3, 1fr)' }}>
                    <Tooltip title="Number of AI agents available on both Web Portal and Kiro CLI" placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={1}>
                        <div className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[0], padding: '12px 16px 14px', display: 'flex', flexDirection: 'row', alignItems: 'flex-start', justifyContent: 'space-between', gap: 12, overflow: 'hidden' }}>
                            <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                                <div className="stat-label">Agents</div>
                                <div className="stat-value">{totalAgents}</div>
                            </div>
                            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 4, flex: 1, overflow: 'hidden' }}>
                                {(combinedQuestionForAgent?.common || []).slice(0, 5).map((name, i) => (
                                    <span key={i} style={{ fontSize: 9, padding: '2px 6px', borderRadius: 3, background: 'transparent', border: '1px dashed rgba(204,204,204,0.7)', color: '#999', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', textAlign: 'center', ...(i === 0 ? { gridColumn: '1 / -1', justifySelf: 'end' } : {}) }}>{name}</span>
                                ))}
                                {(combinedQuestionForAgent?.common || []).length > 5 && <span style={{ fontSize: 9, opacity: 0.5, gridColumn: '1 / -1', justifySelf: 'end' }}>+{(combinedQuestionForAgent?.common || []).length - 5}</span>}
                            </div>
                            <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                        </div>
                    </Tooltip>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                        {cards.slice(0, 2).map((card, i) => (
                            <Tooltip key={i} title={card.tooltip} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={1}>
                                <div className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[i + 1] }}>
                                    <div className="stat-label">{card.label}</div>
                                    <div className="stat-value">{card.value}</div>
                                    <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                                </div>
                            </Tooltip>
                        ))}
                    </div>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                        {cards.slice(2, 4).map((card, i) => (
                            <Tooltip key={i} title={card.tooltip} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={1}>
                                <div className={styles.statCard} style={{ '--card-accent': CARD_ACCENTS[i + 3] }}>
                                    <div className="stat-label">{card.label}</div>
                                    <div className="stat-value">{card.value}</div>
                                    <span style={{ position: 'absolute', bottom: 4, left: 8, fontSize: 9, opacity: 0.6, fontStyle: 'italic', color: theme.pageHeaderTitleColor }}>{durationLabel}</span>
                                </div>
                            </Tooltip>
                        ))}
                    </div>
                </div>
                <div className={cx(styles.panel, styles.visitorTrendPanel, themeEdsConfig)} style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', minHeight: 0, padding: '12px 14px', position: 'relative' }}>
                    <div className="panel-header" style={{ marginBottom: 8 }}>
                        <Tooltip title="Last 7 days from today" placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">Agent 7 Days (Combined)</span></Tooltip>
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
                                {(weekMetric === 'session' ? (combinedSessionWeek || []) : weekMetric === 'user' ? (combinedUserWeek || []) : (combinedWeek || [])).map((row, i) => (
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
                        {(combinedUserForAgent?.common || []).map((name, i) => {
                            const val = combinedUserForAgent?.series?.[0]?.values?.[i] || 0;
                            const total = (combinedUserForAgent?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const max = Math.max(...(combinedUserForAgent?.series?.[0]?.values || [1]));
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
                        {(combinedQuestionForAgent?.common || []).map((name, i) => {
                            const val = combinedQuestionForAgent?.series?.[0]?.values?.[i] || 0;
                            const total = (combinedQuestionForAgent?.series?.[0]?.values || []).reduce((a, b) => a + b, 0);
                            const max = Math.max(...(combinedQuestionForAgent?.series?.[0]?.values || [1]));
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
                        <Tooltip title={[0, 5].includes(selectedDropdownValue['selectedDropdownValue']) ? `Last ${durationDays} days from today` : selectedDropdownValue['selectedDropdownValue'] === 4 ? 'Up to last completed month' : 'Up to last completed week (Mon ~ +6 days)'} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{t('genAi.visitTrend') + ` (Combined · ${durationLabel})`}</span></Tooltip>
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
                            {hasData(combinedSessionTrend) && <StackedAreaChart
                                id="combinedSessionLine"
                                data={combinedSessionTrend}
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
                            {hasData(combinedQuestionTrend) && <StackedAreaChart
                                id="combinedQuestionLine"
                                data={combinedQuestionTrend}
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
                            {hasData(combinedVisitorTrend) && <StackedAreaChart
                                id="combinedVisitorAreaLine"
                                data={combinedVisitorTrend}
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
                            {hasData(combinedUserTrend) && <StackedAreaChart
                                id="combinedUserLine"
                                data={combinedUserTrend}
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
                        <Tooltip title={`Last ${durationDays} days from today`} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">Peak Hours (Combined · {durationLabel})</span></Tooltip>
                    </div>
                    <div className="panel-body">
                        {<BarChart
                            id="combinedPeakHoursBar"
                            data={combinedPeakHours?.[selectedRadio] || { common: [...Array(24)].map((_, i) => String(i).padStart(2, '0')), series: [{ name: 'Count', values: Array(24).fill(0) }] }}
                            vertical
                            height={260}
                            colorScale={donutColor}
                            y={{ unit: 'Count', min: 0, max: Math.max(1, ...(combinedPeakHours?.[selectedRadio]?.series?.[0]?.values || [0])) }}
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
                                id="combinedAgentVisitorDonut"
                                data={{ series: (combinedSessionForAgent?.common || []).map((name, i) => ({ name, values: [(combinedSessionForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
                                showValue
                                unit="V"
                                legend={{ isHidden: true }}
                                colorScale={donutColor}
                            />
                        ) : agentMetric === 'session' ? (
                            <Donut
                                key="session"
                                id="combinedAgentSessionDonut"
                                data={{ series: (combinedSessionChatOnlyForAgent?.common || []).map((name, i) => ({ name, values: [(combinedSessionChatOnlyForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
                                showValue
                                unit="S"
                                legend={{ isHidden: true }}
                                colorScale={donutColor}
                            />
                        ) : (
                            <Donut
                                key="question"
                                id="combinedAgentQuestionDonut"
                                data={{ series: (combinedQuestionForAgent?.common || []).map((name, i) => ({ name, values: [(combinedQuestionForAgent?.series?.[0]?.values?.[i]) ?? 0] })) }}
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
                            hasData(combinedSessionForAgent) && <BarChart
                                id="combinedAgentVisitorBar"
                                data={combinedSessionForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (combinedSessionForAgent?.common?.length || 1) * 36)}
                                colorScale={donutColor}
                                x={{ unit: 'Count' }}
                                margin={{ left: 10 }}
                            />
                        ) : agentMetric === 'session' ? (
                            hasData(combinedSessionChatOnlyForAgent) && <BarChart
                                id="combinedAgentSessionBar"
                                data={combinedSessionChatOnlyForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (combinedSessionChatOnlyForAgent?.common?.length || 1) * 36)}
                                colorScale={donutColor}
                                x={{ unit: 'Count' }}
                                margin={{ left: 10 }}
                            />
                        ) : (
                            hasData(combinedQuestionForAgent) && <BarChart
                                id="combinedAgentQuestionBar"
                                data={combinedQuestionForAgent}
                                horizontal
                                legend={{ isHidden: true }}
                                height={Math.max(260, (combinedQuestionForAgent?.common?.length || 1) * 36)}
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
                    <Tooltip title={[0, 5].includes(selectedDropdownValue['selectedDropdownValue']) ? `Last ${durationDays} days from today` : selectedDropdownValue['selectedDropdownValue'] === 4 ? 'Up to last completed month' : 'Up to last completed week (Mon ~ +6 days)'} placement="top" color="rgba(51, 51, 51, 0.7)" overlayInnerStyle={{ color: '#f0f4c3' }} mouseEnterDelay={0.5}><span className="panel-title">{t("genAi.agentQuestionTrend") + ` (All Agents · ${durationLabel})`}</span></Tooltip>
                </div>
                <div className="panel-body">
                    {hasData(combinedAgentTrend) && <LineChart
                        id="combinedAgentQuestionTrendLine"
                        data={combinedAgentTrend}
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
        </div>
    );
}

export default CombinedStats;
