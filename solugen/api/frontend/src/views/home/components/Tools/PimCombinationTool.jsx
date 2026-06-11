import { useState, useEffect, useRef } from "react";
import { Modal, Button, Select, Table, Tag, Typography, message, Spin, Tooltip, InputNumber, theme } from "antd";
import { PlusOutlined, DeleteOutlined, ThunderboltOutlined } from "@ant-design/icons";
import { request } from "@/servers/request";
import { useStyles } from "./PimCombinationToolStyle";

const { Text } = Typography;

const COMMON_BANDS = [1, 3, 7, 25, 66];

// Frequency Spectrum Chart Component
function FrequencySpectrumChart({ cells }) {
  const { token } = theme.useToken();
  const { styles } = useStyles();
  const [hoveredBand, setHoveredBand] = useState(null);
  const [tooltip, setTooltip] = useState(null);
  const containerRef = useRef(null);
  const hoverTimerRef = useRef(null);
  if (!cells || cells.length === 0) return null;

  // Group cells by numeric band number (merge LTE and NR of same band)
  const bandGroups = {};
  cells.forEach(cell => {
    const bandNum = Number(String(cell.band).toLowerCase().replace(/^[nb]/, ""));
    if (!bandGroups[bandNum]) {
      bandGroups[bandNum] = { bandNum, cells: [], dl_min: Infinity, dl_max: -Infinity, ul_min: Infinity, ul_max: -Infinity };
    }
    const g = bandGroups[bandNum];
    g.cells.push(cell);
    if (cell.dl_freq_low_mhz != null) { g.dl_min = Math.min(g.dl_min, cell.dl_freq_low_mhz); g.dl_max = Math.max(g.dl_max, cell.dl_freq_high_mhz); }
    if (cell.ul_freq_low_mhz != null) { g.ul_min = Math.min(g.ul_min, cell.ul_freq_low_mhz); g.ul_max = Math.max(g.ul_max, cell.ul_freq_high_mhz); }
  });

  const W = 700, PAD = 100;
  const LABEL_H = 16;
  const ROW_H = 14;
  const ROW_GAP = 16;
  const BAND_GAP = 14;
  const BORDER_TOP = 8;

  const bandLayouts = [];
  let curY = 4;
  Object.values(bandGroups).forEach(group => {
    const rows = [];
    if (group.dl_min !== Infinity) rows.push({ type: "dl", cells: group.cells });
    const isTdd = group.ul_min !== Infinity && Math.abs(group.ul_min - group.dl_min) <= 1;
    if (group.ul_min !== Infinity && !isTdd) rows.push({ type: "ul", cells: group.cells });
    if (!rows.length) return;
    const groupH = LABEL_H + rows.length * ROW_H + (rows.length - 1) * ROW_GAP + 6;
    bandLayouts.push({ bandLabel: `Band ${group.bandNum}`, bandKey: group.bandNum, rows, y: curY, groupH, isTdd });
    curY += groupH + BAND_GAP;
  });

  const totalH = curY;

  const allFreqs = [];
  bandLayouts.forEach(({ rows }) => {
    rows.forEach(row => {
      row.cells.forEach(cell => {
        const lo = row.type === "dl" ? cell.dl_freq_low_mhz : cell.ul_freq_low_mhz;
        const hi = row.type === "dl" ? cell.dl_freq_high_mhz : cell.ul_freq_high_mhz;
        if (lo != null) { allFreqs.push(lo); allFreqs.push(hi); }
      });
    });
  });
  if (!allFreqs.length) return null;
  const gMin = Math.min(...allFreqs), gMax = Math.max(...allFreqs);
  const span = gMax - gMin || 1;
  const toX = v => PAD + ((v - gMin) / span) * (W - PAD * 2);

  const cellColors = ["#976cf4", "#23969a", "#e65d6a", "#b98327", "#5b85d0", "#d82177"];

  return (
    <div ref={containerRef} className={styles.chartWrapper}>
      <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 2, flexWrap: "wrap" }}>
        <Tag style={{ marginBottom: 0, marginTop: 0, color: "#23969A", background: "#23969A20", borderColor: "#23969A60" }}>Frequency Spectrum Allocation</Tag>
        {cells.map((cell, idx) => (
          <span key={idx} className={styles.legendItem}>
            <span className={styles.legendDot} style={{ background: cellColors[idx % cellColors.length] }} />
            {cell.name}
          </span>
        ))}
      </div>
      <svg width="100%" viewBox={`0 0 ${W} ${totalH}`} preserveAspectRatio="xMidYMid meet"
        className={styles.chartSvg}
        onMouseLeave={() => setTooltip(null)}>
        {bandLayouts.map((group, gIdx) => {
          const { bandLabel, bandKey, rows, y: gy, groupH, isTdd } = group;
          const isHovered = hoveredBand === bandKey;
          return (
            <g key={gIdx}>
              {/* Invisible hover target covering entire band group */}
              <rect x={4} y={gy + BORDER_TOP} width={W - 8} height={groupH - BORDER_TOP} fill="transparent"
                onMouseEnter={() => { hoverTimerRef.current = setTimeout(() => setHoveredBand(bandKey), 5000); }}
                onMouseLeave={() => { clearTimeout(hoverTimerRef.current); setHoveredBand(null); }}
                style={{ cursor: "default" }} />
              {/* Border: three sides with top gap for label */}
              <path d={`M ${10 + bandLabel.length * 6 + 8} ${gy + BORDER_TOP} H ${W - 8} a4,4 0 0 1 4,4 V ${gy + groupH - 4} a4,4 0 0 1 -4,4 H 8 a4,4 0 0 1 -4,-4 V ${gy + BORDER_TOP + 4} a4,4 0 0 1 4,-4 H 10`}
                fill="none" stroke={token.colorBorder} strokeWidth={1} strokeDasharray="4,4"
                style={{ pointerEvents: "none" }} />
              {/* Band label */}
              <text x={14} y={gy + BORDER_TOP + 4}
                style={{ fontSize: 9, fontWeight: 700, fontStyle: "italic", fontFamily: "Forte Forward", pointerEvents: "none" }} fill={token.colorTextTertiary} textAnchor="start">
                {bandLabel}
              </text>
              {/* Cell bars + freq labels */}
              {rows.map((row, rIdx) => {
                const ry = gy + LABEL_H + rIdx * (ROW_H + ROW_GAP);
                const los = row.cells.map(c => row.type === "dl" ? c.dl_freq_low_mhz : c.ul_freq_low_mhz).filter(v => v != null);
                const his = row.cells.map(c => row.type === "dl" ? c.dl_freq_high_mhz : c.ul_freq_high_mhz).filter(v => v != null);
                const minLo = los.length ? Math.min(...los) : null;
                const maxHi = his.length ? Math.max(...his) : null;
                const midY = ry + ROW_H / 2 + 3;
                return (
                  <g key={rIdx} style={{ pointerEvents: "none" }}>
                    {row.cells.map((cell, cIdx) => {
                      const cellIdx = cells.findIndex(c => c.name === cell.name);
                      const color = cellColors[cellIdx % cellColors.length];
                      const lo = row.type === "dl" ? cell.dl_freq_low_mhz : cell.ul_freq_low_mhz;
                      const hi = row.type === "dl" ? cell.dl_freq_high_mhz : cell.ul_freq_high_mhz;
                      if (lo == null || hi == null) return null;
                      const x1 = Math.round(toX(lo)), x2 = Math.round(toX(hi));
                      return (
                        <rect key={cIdx} x={x1} y={ry} width={Math.max(x2 - x1, 2)} height={ROW_H}
                          fill={color} opacity={0.85} stroke="none" rx={2}
                          style={{ cursor: "pointer", pointerEvents: "all" }}
                          onMouseMove={e => {
                            const container = containerRef.current;
                            if (!container) return;
                            const rect = container.getBoundingClientRect();
                            setTooltip({ cell, rowType: row.type, isTdd, x: e.clientX - rect.left, y: e.clientY - rect.top, containerW: rect.width });
                          }}
                          onMouseLeave={() => setTooltip(null)}
                        />
                      );
                    })}
                    {minLo != null && (
                      <text x={Math.round(toX(minLo)) - 3} y={midY}
                        style={{ fontSize: 8 }} fill={token.colorTextSecondary} textAnchor="end">
                        {minLo.toFixed(1)}
                      </text>
                    )}
                    {maxHi != null && (
                      <text x={Math.round(toX(maxHi)) + 3} y={midY}
                        style={{ fontSize: 8 }} fill={token.colorTextSecondary} textAnchor="start">
                        {maxHi.toFixed(1)}
                      </text>
                    )}
                  </g>
                );
              })}
              {/* DL/UL labels rendered last (on top), only visible on hover */}
              {rows.map((row, rIdx) => {
                const ry = gy + LABEL_H + rIdx * (ROW_H + ROW_GAP);
                return (
                  <text key={`label-${rIdx}`}
                    x={12} y={ry + ROW_H / 2 + 4}
                    style={{ fontSize: 9, fontWeight: 700, pointerEvents: "none", opacity: isHovered ? 1 : 0, transition: "opacity 0.15s" }}
                    textAnchor="start">
                    {row.type === "dl" && isTdd
                      ? <><tspan fill="#23969a">DL</tspan><tspan fill="#888">/</tspan><tspan fill="#e75fa0">UL</tspan></>
                      : <tspan fill={row.type === "dl" ? "#23969a" : "#e75fa0"}>{row.type.toUpperCase()}</tspan>}
                  </text>
                );
              })}
            </g>
          );
        })}
        {/* Cell tooltip */}
      </svg>
      {tooltip && (() => {
        const { cell, rowType, isTdd, x, y, containerW } = tooltip;
        const isDlRow = rowType === "dl";
        const lo = isDlRow ? cell.dl_freq_low_mhz : cell.ul_freq_low_mhz;
        const hi = isDlRow ? cell.dl_freq_high_mhz : cell.ul_freq_high_mhz;
        const freq = isDlRow ? cell.dl_freq_mhz : cell.ul_freq_mhz;
        const arfcn = isDlRow ? (cell.dl_arfcn ?? cell.dl_earfcn) : (cell.ul_arfcn ?? cell.ul_earfcn);
        const TOOLTIP_W = 200;
        const flipX = containerW && x + 12 + TOOLTIP_W > containerW;
        return (
          <div className={styles.tooltipBox} style={{
            position: "absolute",
            left: flipX ? x - TOOLTIP_W - 8 : x + 12,
            top: y - 10,
            transform: "translateY(-100%)",
            pointerEvents: "none",
            zIndex: 100,
            width: TOOLTIP_W,
          }}>
            <div className={styles.tooltipTitle}>{cell.name} · <span style={{ color: cell.rat === "lte" ? "#52c41a" : "#5b85d0", fontWeight: 700 }}>{(cell.rat || "nr").toUpperCase()}</span> · {isDlRow && isTdd
              ? <><span style={{ color: "#23969a" }}>DL</span><span style={{ color: "#888" }}>/</span><span style={{ color: "#e75fa0" }}>UL</span></>
              : <span style={{ color: isDlRow ? "#23969a" : "#e75fa0" }}>{rowType.toUpperCase()}</span>}</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>BW:</span> {cell.bw_mhz} MHz</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>ARFCN:</span> {arfcn ?? "—"}</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>Freq:</span> {freq} MHz</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>Range:</span> {lo?.toFixed(2)}–{hi?.toFixed(2)} MHz</div>
          </div>
        );
      })()}

    </div>
  );
}

function CellRow({ cell, idx, onChange, onRemove, loading, nrBandBw, lteBandBw, nrRaster }) {
  const { styles } = useStyles();
  const rat = cell.rat || "nr";
  const scs = cell.scs ?? 15;
  const allBands = rat === "lte" ? Object.keys(lteBandBw).map(Number) : Object.keys(nrBandBw).map(Number);
  const validCommon = COMMON_BANDS.filter(b => allBands.includes(b));
  const rest = allBands.filter(b => !validCommon.includes(b));
  const bandOptions = [
    { label: "Common", options: validCommon.map(b => ({ label: String(b), value: b })) },
    { label: "All", options: rest.map(b => ({ label: String(b), value: b })) },
  ];
  const bws = rat === "lte"
    ? (cell.band ? (lteBandBw[cell.band] || []) : [])
    : (cell.band ? (nrBandBw[cell.band]?.[scs] || []) : []);
  const rasterOptions = rat === "nr" && cell.band ? (nrRaster[cell.band] ?? nrRaster[String(cell.band)] ?? []) : [];
  const showRaster = rasterOptions.length > 1;
  const raster = cell.raster ?? (rasterOptions[0] ?? null);

  return (
    <div className={styles.cellRow}>
      <Text type="secondary" className={styles.cellLabel}>Cell {idx + 1}</Text>
      <Tooltip title="Radio Access Technology" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
        <Select size="small" value={rat} style={{ width: 72, cursor: "pointer" }}
          options={[{ label: "NR", value: "nr" }, { label: "LTE", value: "lte" }]}
          onChange={v => onChange({ ...cell, rat: v, band: null, bw: null, scs: null, raster: null })} />
      </Tooltip>
      <Tooltip title="Frequency Band" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
        <Select size="small" showSearch placeholder="Band" value={cell.band ?? null}
          style={{ width: 90, cursor: "pointer" }}
          options={bandOptions}
          onChange={v => onChange({ ...cell, band: v, bw: null, raster: null })}
          filterOption={(input, opt) => String(opt.value).includes(input)} />
      </Tooltip>
      {rat === "nr" ? (
        <Tooltip title="Subcarrier Spacing" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
          <Select size="small" value={scs} style={{ width: 110, cursor: "pointer" }}
            options={[15, 30, 60].map(v => ({ label: `SCS ${v} kHz`, value: v }))}
            onChange={v => onChange({ ...cell, scs: v, bw: null })} />
        </Tooltip>
      ) : (
        <Tooltip title="Subcarrier Spacing (fixed for LTE)" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
          <Select size="small" value={15} style={{ width: 110, cursor: "pointer" }} disabled
            options={[{ label: "SCS 15 kHz", value: 15 }]} />
        </Tooltip>
      )}
      {showRaster ? (
        <Tooltip title="ΔFRaster: frequency raster step for ARFCN alignment" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
          <Select size="small" value={raster} style={{ width: 110, cursor: "pointer" }}
            options={rasterOptions.map(v => ({ label: `ΔF ${v} kHz`, value: v }))}
            onChange={v => onChange({ ...cell, raster: v })} />
        </Tooltip>
      ) : (
        <div style={{ width: 110 }} />
      )}
      <Tooltip title="Channel Bandwidth" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
        <Select size="small" placeholder="BW (MHz)" value={cell.bw ?? null}
          style={{ width: 100, cursor: "pointer" }}
          disabled={!cell.band}
          options={bws.map(b => ({ label: `${b} MHz`, value: b }))}
          onChange={v => onChange({ ...cell, bw: v })} />
      </Tooltip>
      <Tooltip title="Remove" mouseEnterDelay={3} mouseLeaveDelay={0} trigger={["hover"]}>
        <Button size="small" type="text" danger icon={<DeleteOutlined />} onClick={onRemove} disabled={loading} />
      </Tooltip>
    </div>
  );
}

function ResultTable({ cells, bandFreq }) {
  const { styles } = useStyles();
  const getBandFreqRange = (r) => {
    const bandNum = Number(String(r.band).toLowerCase().replace(/^[nb]/, ""));
    const freq = r.rat === "lte" ? bandFreq?.lte?.[bandNum] : bandFreq?.nr?.[bandNum];
    if (!freq) return null;
    const dl = freq.dl ? `${freq.dl[0]}–${freq.dl[1]}` : null;
    const ul = freq.ul ? `${freq.ul[0]}–${freq.ul[1]}` : null;
    return [dl, ul].filter(Boolean).join(" / ");
  };
  const cols = [
    { title: "Cell", dataIndex: "name", width: 60 },
    { title: "Band", dataIndex: "band", width: 70, render: (v, r) => <Tag color={r.rat === "lte" ? "green" : "blue"}>{r.rat?.toUpperCase()} {v}</Tag> },
    { title: "Band Range (MHz)", width: 180, render: (_, r) => { const range = getBandFreqRange(r); return range ?? "—"; } },
    { title: "BW (MHz)", dataIndex: "bw_mhz", width: 70, render: v => v },
    { title: "DL ARFCN", width: 90, render: (_, r) => r.dl_arfcn ?? r.dl_earfcn ?? "—" },
    { title: "DL Freq (MHz)", dataIndex: "dl_freq_mhz", width: 100, render: v => v },
    { title: "DL Range (MHz)", width: 160, render: (_, r) => `${r.dl_freq_low_mhz} – ${r.dl_freq_high_mhz}` },
    { title: "UL ARFCN", width: 90, render: (_, r) => r.ul_arfcn ?? r.ul_earfcn ?? "—" },
    { title: "UL Freq (MHz)", dataIndex: "ul_freq_mhz", width: 100, render: v => v != null ? v : "—" },
    { title: "UL Range (MHz)", width: 160, render: (_, r) => r.ul_freq_low_mhz != null ? `${r.ul_freq_low_mhz} – ${r.ul_freq_high_mhz}` : "—" },
  ];
  return (
    <Table size="small" dataSource={(cells || []).map((c, i) => ({ ...c, key: i }))}
      columns={cols} pagination={false} scroll={{ x: true }}
      className={styles.resultTable} />
  );
}

function PimContent({ cells, setCells, orders, setOrders, maxAttempts, setMaxAttempts, loading, result, run, nrBandBw, lteBandBw, nrRaster, bandFreq }) {
  const { styles } = useStyles();
  const addCell = () => setCells(prev => [...prev, { rat: "nr", band: null, bw: null }]);
  const removeCell = i => setCells(prev => prev.filter((_, idx) => idx !== i));
  const updateCell = (i, val) => setCells(prev => prev.map((c, idx) => idx === i ? val : c));

  return (
    <div className={styles.contentWrapper}>
      <div className={styles.topRow}>
        <div className={styles.ordersSection}>
          <Text type="secondary" className={styles.sectionLabel}>PIM Orders</Text>
          <Select mode="multiple" size="small" value={orders} className={styles.ordersSelect}
            options={[2,3,5,7].map(o => ({ label: `Order ${o}`, value: o, disabled: o === 2 || o === 7 || o === 3 || o === 5 }))}
            onChange={v => setOrders([3, 5, ...v.filter(o => o !== 2 && o !== 7 && o !== 3 && o !== 5)])}
            tagRender={({ label, value, onClose: onTagClose }) => (
              <Tag closable={value !== 3 && value !== 5} onClose={onTagClose} style={{ marginRight: 4 }}>{label}</Tag>
            )} />
        </div>
        <div>
          <Text type="secondary" className={styles.sectionLabel}>Max Attempts</Text>
          <div className={styles.attemptsInput}>
            <InputNumber size="small" className="pim-max-attempts" min={1000} max={50000}
              step={maxAttempts < 10000 ? 1000 : 10000}
              value={maxAttempts}
              onChange={v => setMaxAttempts(v || 1000)} style={{ width: 110 }} />
          </div>
        </div>
      </div>

      <div className={styles.cellsSection}>
        <Text type="secondary" className={styles.sectionLabel}>Cells</Text>
        <div className={styles.cellsInner}>
          {cells.map((cell, i) => (
            <CellRow key={i} cell={cell} idx={i}
              onChange={val => updateCell(i, val)}
              onRemove={() => removeCell(i)}
              loading={loading}
              nrBandBw={nrBandBw}
              lteBandBw={lteBandBw}
              nrRaster={nrRaster} />
          ))}
        </div>
        <Button size="small" icon={<PlusOutlined />} onClick={addCell} disabled={loading || cells.length >= 6} className={styles.addCellBtn}>Add Cell</Button>
      </div>

      <div className={styles.runRow}>
        <Button type="primary" icon={<ThunderboltOutlined />} loading={loading} onClick={run}>
          Find PIM-Free Combination
        </Button>
      </div>

      {loading && <div className={styles.spinWrapper}><Spin /></div>}

      {result && (() => {
        const primary = result.error ? null : result;
        const fallback = result.error ? result.fallback : null;
        return (
          <div className={styles.resultWrapper}>
            <div className={styles.resultBlock}>
              <div className={styles.resultHeader}>
                {primary
                  ? <><Tag color="success">PIM Free (no 3rd &amp; 5th order PIM interference)</Tag>
                      <Text type="secondary" className={styles.attemptsText}>Attempts: {primary.attempts?.toLocaleString()}</Text></>
                  : <Tag color="error">Not PIM-Free: 3rd &amp; 5th order PIM interference detected</Tag>
                }
              </div>
              {primary ? (
                <>
                  <ResultTable cells={primary.cells} bandFreq={bandFreq} />
                  <FrequencySpectrumChart cells={primary.cells} />
                </>
              ) : (
                <div className={styles.noResultText}>
                  No PIM-free combination found after {maxAttempts.toLocaleString()} attempts.
                  {" Try increasing "}
                  <Typography.Link onClick={() => { const el = document.querySelector(".pim-max-attempts"); el?.focus(); el?.select(); }} className={styles.noResultLink}>Max Attempts</Typography.Link>
                  {" and retry."}
                </div>
              )}
            </div>
            {result.error && (
              <div>
                <div className={styles.resultHeader}>
                  {fallback
                    ? <><Tag color="warning">PIM Free (no 3rd order PIM, but 5th order exists)</Tag>
                        <Text type="secondary" className={styles.attemptsText}>Attempts: {fallback.attempts?.toLocaleString()}</Text></>
                    : <Tag color="error">Not PIM-Free: 3rd order PIM interference detected</Tag>
                  }
                </div>
                {fallback ? (
                  <>
                    <ResultTable cells={fallback.cells} bandFreq={bandFreq} />
                    <FrequencySpectrumChart cells={fallback.cells} />
                  </>
                ) : (
                  <div className={styles.noResultText}>
                    No PIM-free combination found after {maxAttempts.toLocaleString()} attempts.
                    {" Try increasing "}
                    <Typography.Link onClick={() => { const el = document.querySelector(".pim-max-attempts"); el?.focus(); el?.select(); }} className={styles.noResultLink}>Max Attempts</Typography.Link>
                    {" and retry."}
                  </div>
                )}
              </div>
            )}
          </div>
        );
      })()}
    </div>
  );
}

export default function PimCombinationTool({ open, onClose, inline }) {
  const [cells, setCells] = useState([{ rat: "nr", band: null, bw: null }]);
  const [orders, setOrders] = useState([3, 5]);
  const [maxAttempts, setMaxAttempts] = useState(10000);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [nrBandBw, setNrBandBw] = useState({});
  const [lteBandBw, setLteBandBw] = useState({});
  const [nrRaster, setNrRaster] = useState({});
  const [bandFreq, setBandFreq] = useState({ nr: {}, lte: {} });

  useEffect(() => {
    request.get("/solu/tools/nr/band-bw").then(res => {
      if (res?.data) {
        setNrBandBw(res.data.nr || {});
        setLteBandBw(res.data.lte || {});
        setNrRaster(res.data.nr_raster || {});
        setBandFreq({ nr: res.data.nr_freq || {}, lte: res.data.lte_freq || {} });
      }
    });
  }, []);

  const run = async () => {
    const invalid = cells.find(c => !c.band || !c.bw);
    if (invalid) return message.warning("Please fill in band and bandwidth for all cells");
    setLoading(true); setResult(null);
    try {
      const payload = {
        cells: cells.map((c, i) => ({ name: `cell${i + 1}`, band: c.band, rat: c.rat || "nr", bw: c.bw, ...(c.scs ? { scs: c.scs } : {}), ...(c.raster ? { raster: c.raster } : {}) })),
        orders,
        max_attempts: maxAttempts,
      };
      const res = await request.post("/solu/tools/pim/cell-combination", payload);
      const data = res?.data;
      if (!data || data.error)
        setResult({ error: data?.error || "No PIM-free combination found", fallback: data?.fallback });
      else
        setResult(data);
    } catch (e) {
      setResult({ error: e?.message || "Request failed" });
    }
    finally { setLoading(false); }
  };

  const props = { cells, setCells, orders, setOrders, maxAttempts, setMaxAttempts, loading, result, run, nrBandBw, lteBandBw, nrRaster, bandFreq };

  if (inline) return <PimContent {...props} />;
  return (
    <Modal title="PIM Free Finder" open={open} onCancel={onClose}
      footer={null} width={1100}
      styles={{ body: { maxHeight: "80vh", overflowY: "auto", padding: "12px 24px 16px" } }}>
      <PimContent {...props} />
    </Modal>
  );
}
