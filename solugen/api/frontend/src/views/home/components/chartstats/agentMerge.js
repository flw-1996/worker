// agent名称合并映射
const AGENT_MERGE_MAP = {
    'mcg-agent': 'moshell-agent',
    'mkr-agent': 'moshell-agent',
    'moshell-coder': 'moshell-agent',
    'MCG': 'moshell-agent',
    'MKR': 'moshell-agent',
    'Moshell': 'moshell-agent',
    'Moshell Coder': 'moshell-agent',
    'MCG Agent': 'moshell-agent',
    'MKR Agent': 'moshell-agent',
    'Moshell Agent': 'moshell-agent',
    'mcg': 'moshell-agent',
    'mkr': 'moshell-agent',
    'moshell': 'moshell-agent',
    'trg agent': 'trg-agent',
    'trg-agent': 'trg-agent',
    'TRG Agent': 'trg-agent',
    'TRG': 'trg-agent',
    'trg': 'trg-agent',
    '3GPP Agent': '3gpp-agent',
    '3GPP': '3gpp-agent',
    '3gpp': '3gpp-agent',
};

export function normalizeAgentName(name) {
    return AGENT_MERGE_MAP[name] || name;
}

export function mergeAgentData(data) {
    if (!data?.common?.length) return data;
    const map = {};
    const common = data.common;
    const values = data.series?.[0]?.values || [];
    common.forEach((name, i) => {
        const k = normalizeAgentName(name);
        map[k] = (map[k] || 0) + (values[i] || 0);
    });
    const sorted = Object.entries(map).sort((a, b) => b[1] - a[1]);
    return {
        common: sorted.map(([k]) => k),
        series: [{ ...data.series[0], values: sorted.map(([, v]) => v) }]
    };
}

export function mergeWeekTable(weekData) {
    if (!weekData?.length) return weekData;
    const keys = ['today', 'yesterday', 'twoDaysAgo', 'threeDaysAgo', 'fourDaysAgo', 'fiveDaysAgo', 'sixDaysAgo', 'week'];
    const map = {};
    weekData.forEach(row => {
        const name = normalizeAgentName(row.agent);
        if (map[name]) {
            keys.forEach(k => { map[name][k] = (map[name][k] || 0) + (row[k] || 0); });
        } else {
            map[name] = { ...row, agent: name };
        }
    });
    return Object.values(map).sort((a, b) => (b.today || 0) - (a.today || 0) || (b.yesterday || 0) - (a.yesterday || 0) || (b.twoDaysAgo || 0) - (a.twoDaysAgo || 0) || (b.threeDaysAgo || 0) - (a.threeDaysAgo || 0) || (b.fourDaysAgo || 0) - (a.fourDaysAgo || 0) || (b.fiveDaysAgo || 0) - (a.fiveDaysAgo || 0) || (b.sixDaysAgo || 0) - (a.sixDaysAgo || 0) || a.agent.localeCompare(b.agent));
}

export function mergeAgentTrendSeries(trendData) {
    if (!trendData?.series?.length) return trendData;
    const map = {};
    trendData.series.forEach(s => {
        const name = normalizeAgentName(s.name);
        if (map[name]) {
            map[name] = map[name].map((v, i) => v + (s.values[i] || 0));
        } else {
            map[name] = [...(s.values || [])];
        }
    });
    return {
        common: trendData.common,
        series: Object.entries(map).map(([name, values]) => ({ name, group: "a", values }))
    };
}
