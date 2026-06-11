import { useState, useEffect, useRef } from "react";
import { Button, Select, Table, Tag, Typography, message, Spin, Tooltip, Switch, theme } from "antd";
import { PlusOutlined, DeleteOutlined, SearchOutlined } from "@ant-design/icons";
import { request } from "@/servers/request";
import { useStyles } from "./ArfcnSlotToolStyle";

const { Text } = Typography;
const COMMON_BANDS = [1, 3, 7, 25, 66];
const MULTI_SCS_BANDS = new Set([41, 48, 77, 78, 79, 90, 104]);
const DEFAULT_SCS = (bandNum) => MULTI_SCS_BANDS.has(bandNum) ? 30 : 15;
const CELL_COLORS = ["#976cf4", "#23969a", "#e65d6a", "#b98327", "#5b85d0", "#d82177"];

function FrequencySpectrumChart({ cells, bandFreq }) {
  const { token } = theme.useToken();
  const { styles } = useStyles();
  const [hoveredBand, setHoveredBand] = useState(null);
  const [tooltip, setTooltip] = useState(null);
  const containerRef = useRef(null);
  const hoverTimerRef = useRef(null);
  if (!cells?.length) return null;

  // Normalize band number for grouping: "n1" and "1" both → 1
  const normBandNum = band => {
    if (band == null) return null;
    const s = String(band).toLowerCase().replace(/^n/, "");
    return isNaN(s) ? band : Number(s);
  };

  const bandGroups = {};
  cells.forEach(cell => {
    const key = normBandNum(cell.band);
    if (!bandGroups[key]) bandGroups[key] = { bandNum: key, cells: [] };
    bandGroups[key].cells.push(cell);
  });

  const W = 700, PAD = 100, LABEL_H = 16, ROW_H = 14, ROW_GAP = 16, BAND_GAP = 14, BORDER_TOP = 8;
  const bandLayouts = [];
  let curY = 4;
  Object.values(bandGroups).forEach(group => {
    const hasDl = group.cells.some(c => c.dl_freq_low_mhz != null);
    const isTdd = group.cells.some(c => c.ul_freq_low_mhz != null && c.ul_freq_low_mhz === c.dl_freq_low_mhz);
    const hasUl = group.cells.some(c => c.ul_freq_low_mhz != null && c.ul_freq_low_mhz !== c.dl_freq_low_mhz);
    const rows = [];
    if (hasDl) rows.push("dl");
    if (hasUl) rows.push("ul");
    if (!rows.length) return;
    const groupH = LABEL_H + rows.length * ROW_H + (rows.length - 1) * ROW_GAP + 6;
    const bandLabel = `Band ${group.bandNum}`;
    bandLayouts.push({ bandKey: group.bandNum, bandLabel, cells: group.cells, rows, y: curY, groupH, isTdd });
    curY += groupH + BAND_GAP;
  });

  const allFreqs = [];
  cells.forEach(c => {
    if (c.dl_freq_low_mhz != null) { allFreqs.push(c.dl_freq_low_mhz, c.dl_freq_high_mhz); }
    if (c.ul_freq_low_mhz != null) { allFreqs.push(c.ul_freq_low_mhz, c.ul_freq_high_mhz); }
  });
  if (!allFreqs.length) return null;
  const gMin = Math.min(...allFreqs), gMax = Math.max(...allFreqs);
  const span = gMax - gMin || 1;
  const toX = v => PAD + ((v - gMin) / span) * (W - PAD * 2);

  // Per-group toX using band full range as axis, so band box fills the draw area
  const makeGroupToX = (bandKey, rat) => {
    const entry = bandFreq?.[rat]?.[bandKey];
    const freqs = [];
    if (entry?.dl) { freqs.push(entry.dl[0], entry.dl[1]); }
    if (entry?.ul) { freqs.push(entry.ul[0], entry.ul[1]); }
    if (!freqs.length) return null;
    const lo = Math.min(...freqs), hi = Math.max(...freqs);
    const s = hi - lo || 1;
    return v => PAD + ((v - lo) / s) * (W - PAD * 2);
  };

  const totalH = curY;

  return (
    <div ref={containerRef} className={styles.chartWrapper} style={{ position: "relative" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 2, flexWrap: "wrap" }}>
        <Tag style={{ marginBottom: 0, marginTop: 0, color: "#23969A", background: "#23969A20", borderColor: "#23969A60" }}>
          Frequency Spectrum Allocation
        </Tag>
        {cells.map((cell, idx) => (
          <span key={idx} className={styles.legendItem}>
            <span className={styles.legendDot} style={{ background: CELL_COLORS[idx % CELL_COLORS.length] }} />
            Cell {cell.cell_index}
          </span>
        ))}
      </div>
      <svg width="100%" viewBox={`0 0 ${W} ${totalH}`} preserveAspectRatio="xMidYMid meet"
        className={styles.chartSvg} onMouseLeave={() => setTooltip(null)}>
        {bandLayouts.map((group, gIdx) => {
          const { bandKey, bandLabel, cells: gCells, rows, y: gy, groupH, isTdd } = group;
          const isHovered = hoveredBand === bandKey;
          return (
            <g key={gIdx}>
              <rect x={0} y={gy + BORDER_TOP} width={W} height={groupH - BORDER_TOP} fill="transparent"
                onMouseEnter={() => { hoverTimerRef.current = setTimeout(() => setHoveredBand(bandKey), 5000); }}
                onMouseLeave={() => { clearTimeout(hoverTimerRef.current); setHoveredBand(null); }}
                style={{ cursor: "default" }} />
              {/* Border: left, bottom, right sides + top-left and top-right segments leaving gap for label */}
              <path d={`M ${4 + bandLabel.length * 5.5} ${gy + BORDER_TOP} H ${W} V ${gy + groupH} H 0 V ${gy + BORDER_TOP} H 4`}
                fill="none" stroke={token.colorBorder} strokeWidth={1} strokeDasharray="4,4"
                style={{ pointerEvents: "none" }} />
              <text x={4} y={gy + BORDER_TOP + 4}
                style={{ fontSize: 9, fontWeight: 700, fontStyle: "italic", fontFamily: "Forte Forward", pointerEvents: "none" }}
                fill={token.colorTextTertiary}>{bandLabel}</text>
              {rows.map((rowType, rIdx) => {
                const ry = gy + LABEL_H + rIdx * (ROW_H + ROW_GAP);
                const midY = ry + ROW_H / 2 + 3;
                const los = gCells.map(c => rowType === "dl" ? c.dl_freq_low_mhz : c.ul_freq_low_mhz).filter(v => v != null);
                const his = gCells.map(c => rowType === "dl" ? c.dl_freq_high_mhz : c.ul_freq_high_mhz).filter(v => v != null);
                const minLo = los.length ? Math.min(...los) : null;
                const maxHi = his.length ? Math.max(...his) : null;
                // Band full range from bandFreq
                const rat = gCells[0]?.rat || "nr";
                const bandFreqEntry = bandFreq?.[rat]?.[bandKey];
                const bandRange = bandFreqEntry?.[rowType];
                const bandLo = bandRange ? bandRange[0] : null;
                const bandHi = bandRange ? bandRange[1] : null;
                const gToX = makeGroupToX(bandKey, rat);
                const bandBx1 = gToX && bandLo != null ? Math.round(gToX(bandLo)) : null;
                const bandBx2 = gToX && bandHi != null ? Math.round(gToX(bandHi)) : null;
                const cellToX = gToX || toX;
                const bandWidthMhz = bandLo != null && bandHi != null ? (bandHi - bandLo).toFixed(1) : null;
                return (
                  <g key={rIdx} style={{ pointerEvents: "none" }}>
                    {bandBx1 != null && bandBx2 != null && (
                      <>
                        <rect x={bandBx1} y={ry} width={Math.max(bandBx2 - bandBx1, 2)} height={ROW_H}
                          fill="none" stroke="#878787" strokeWidth={0.5} rx={2} />
                        <text x={bandBx2 + 3} y={midY - ROW_H / 2 - 1}
                          style={{ fontSize: 7.5 }} fill={token.colorTextQuaternary} textAnchor="start">
                          {bandWidthMhz} MHz
                        </text>
                      </>
                    )}
                    {gCells.map((cell, cIdx) => {
                      const cellIdx = cells.findIndex(c => c.cell_index === cell.cell_index);
                      const color = CELL_COLORS[cellIdx % CELL_COLORS.length];
                      const lo = rowType === "dl" ? cell.dl_freq_low_mhz : cell.ul_freq_low_mhz;
                      const hi = rowType === "dl" ? cell.dl_freq_high_mhz : cell.ul_freq_high_mhz;
                      if (lo == null || hi == null) return null;
                      const x1 = Math.round(cellToX(lo)), x2 = Math.round(cellToX(hi));
                      return (
                        <rect key={cIdx} x={x1} y={ry} width={Math.max(x2 - x1, 2)} height={ROW_H}
                          fill={color} opacity={0.85} rx={2}
                          style={{ cursor: "pointer", pointerEvents: "all" }}
                          onMouseMove={e => {
                            const container = containerRef.current;
                            if (!container) return;
                            const rect = container.getBoundingClientRect();
                            setTooltip({ cell, rowType, isTdd, x: e.clientX - rect.left, y: e.clientY - rect.top, containerW: rect.width });
                          }}
                          onMouseLeave={() => setTooltip(null)} />
                      );
                    })}
                    {minLo != null && (
                      <text x={Math.round(cellToX(minLo)) - 3} y={midY}
                        style={{ fontSize: 8 }} fill={token.colorTextSecondary} textAnchor="end">
                        {minLo.toFixed(1)}
                      </text>
                    )}
                    {maxHi != null && (
                      <text x={Math.round(cellToX(maxHi)) + 3} y={midY}
                        style={{ fontSize: 8 }} fill={token.colorTextSecondary} textAnchor="start">
                        {maxHi.toFixed(1)}
                      </text>
                    )}
                  </g>
                );
              })}
              {rows.map((rowType, rIdx) => {
                const ry = gy + LABEL_H + rIdx * (ROW_H + ROW_GAP);
                return (
                  <text key={`lbl-${rIdx}`} x={12} y={ry + ROW_H / 2 + 4}
                    style={{ fontSize: 9, fontWeight: 700, pointerEvents: "none", opacity: isHovered ? 1 : 0, transition: "opacity 0.15s" }}>
                    {rowType === "dl" && isTdd
                      ? <><tspan fill="#23969a">DL</tspan><tspan fill="#888">/</tspan><tspan fill="#e75fa0">UL</tspan></>
                      : <tspan fill={rowType === "dl" ? "#23969a" : "#e75fa0"}>{rowType.toUpperCase()}</tspan>}
                  </text>
                );
              })}
            </g>
          );
        })}
      </svg>
      {tooltip && (() => {
        const { cell, rowType, isTdd, x, y, containerW } = tooltip;
        const isDlRow = rowType === "dl";
        const lo = isDlRow ? cell.dl_freq_low_mhz : cell.ul_freq_low_mhz;
        const hi = isDlRow ? cell.dl_freq_high_mhz : cell.ul_freq_high_mhz;
        const freq = isDlRow ? cell.dl_freq_mhz : cell.ul_freq_mhz;
        const arfcn = isDlRow ? (cell.dl_arfcn ?? cell.dl_earfcn) : (cell.ul_arfcn ?? cell.ul_earfcn);
        const rowLabel = isDlRow && isTdd ? "DL/UL" : rowType.toUpperCase();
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
            <div className={styles.tooltipTitle}>Cell {cell.cell_index} · <span style={{ color: cell.rat === "lte" ? "#52c41a" : "#5b85d0", fontWeight: 700 }}>{(cell.rat || "nr").toUpperCase()}</span> · {isDlRow && isTdd
              ? <><span style={{ color: "#23969a" }}>DL</span><span style={{ color: "#888" }}>/</span><span style={{ color: "#e75fa0" }}>UL</span></>
              : <span style={{ color: isDlRow ? "#23969a" : "#e75fa0" }}>{rowType.toUpperCase()}</span>}</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>Band:</span> {cell.band}</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>ARFCN:</span> {arfcn ?? "—"}</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>Freq:</span> {freq} MHz</div>
            <div className={styles.tooltipText}><span className={styles.tooltipLabel}>Range:</span> {lo?.toFixed(2)}–{hi?.toFixed(2)} MHz</div>
          </div>
        );
      })()}

    </div>
  );
}

function CellRow({ cell, idx, onChange, onRemove, loading, nrBandBw, lteBandBw, nrRaster, showAdjacent }) {
  const { styles } = useStyles();
  const rat = cell.rat || "nr";
  const scs = cell.scs ?? DEFAULT_SCS(cell.band);
  const allBands = rat === "lte" ? Object.keys(lteBandBw).map(Number) : Object.keys(nrBandBw).map(Number);
  const validCommon = COMMON_BANDS.filter(b => allBands.includes(b));
  const rest = allBands.filter(b => !validCommon.includes(b));
  const bandOptions = [
    { label: "Common", options: validCommon.map(b => ({ label: String(b), value: b })) },
    { label: "All", options: rest.map(b => ({ label: String(b), value: b })) },
  ];
  const bws = rat === "lte"
    ? (cell.band ? (lteBandBw[String(cell.band)] || []) : [])
    : (cell.band ? (nrBandBw[String(cell.band)]?.[scs] ?? []) : []);
  const bwList = Array.isArray(bws) ? bws : [];
  const rasterOptions = rat === "nr" && cell.band ? (nrRaster[cell.band] ?? nrRaster[String(cell.band)] ?? []) : [];
  const showRaster = rasterOptions.length > 1;
  const raster = cell.raster ?? (rasterOptions[0] ?? null);

  return (
    <div className={styles.cellRow}>
      <Text type="secondary" className={styles.cellLabel}>Cell {idx + 1}</Text>
      <Tooltip title="Radio Access Technology" mouseEnterDelay={3} mouseLeaveDelay={0}>
        <Select size="small" value={rat} style={{ width: 72 }}
          options={[{ label: "NR", value: "nr" }, { label: "LTE", value: "lte" }]}
          onChange={v => onChange({ ...cell, rat: v, band: null, bw: null, scs: null, raster: null })} />
      </Tooltip>
      <Tooltip title="Frequency Band" mouseEnterDelay={3} mouseLeaveDelay={0}>
        <Select size="small" showSearch placeholder="Band" value={cell.band ?? null}
          style={{ width: 90 }} options={bandOptions}
          onChange={v => onChange({ ...cell, band: v, bw: null, scs: null, raster: null })}
          filterOption={(input, opt) => String(opt.value).includes(input)} />
      </Tooltip>
      {rat === "nr" ? (
        <Tooltip title="Subcarrier Spacing" mouseEnterDelay={3} mouseLeaveDelay={0}>
          <Select size="small" value={scs} style={{ width: 110 }}
            options={[15, 30, 60].map(v => ({ label: `SCS ${v} kHz`, value: v }))}
            onChange={v => onChange({ ...cell, scs: v, bw: null })} />
        </Tooltip>
      ) : (
        <Tooltip title="Subcarrier Spacing (fixed for LTE)" mouseEnterDelay={3} mouseLeaveDelay={0}>
          <Select size="small" value={15} style={{ width: 110 }} disabled
            options={[{ label: "SCS 15 kHz", value: 15 }]} />
        </Tooltip>
      )}
      {showRaster ? (
        <Tooltip title="ΔFRaster: frequency raster step for ARFCN alignment" mouseEnterDelay={3} mouseLeaveDelay={0}>
          <Select size="small" value={raster} style={{ width: 110 }}
            options={rasterOptions.map(v => ({ label: `ΔF ${v} kHz`, value: v }))}
            onChange={v => onChange({ ...cell, raster: v })} />
        </Tooltip>
      ) : (
        <div style={{ width: 110 }} />
      )}
      <Tooltip title="Channel Bandwidth" mouseEnterDelay={3} mouseLeaveDelay={0}>
        <Select size="small" placeholder="BW (MHz)" value={cell.bw ?? null}
          style={{ width: 100 }} disabled={!cell.band}
          options={bwList.map(b => ({ label: `${b} MHz`, value: b }))}
          onChange={v => onChange({ ...cell, bw: v })} />
      </Tooltip>
      {showAdjacent ? (
        <Tooltip title="Place this cell adjacent to the previous cell in the same band" mouseEnterDelay={3} mouseLeaveDelay={0}>
          <div className={styles.adjacentCell}>
            <Text type="secondary" style={{ fontSize: 11 }}>Adj</Text>
            <Switch size="small" checked={!!cell.adjacent} onChange={v => onChange({ ...cell, adjacent: v })} />
          </div>
        </Tooltip>
      ) : (
        <div className={styles.adjacentCell} />
      )}
      <Tooltip title="Remove" mouseEnterDelay={3}>
        <Button size="small" type="text" danger icon={<DeleteOutlined />}
          onClick={onRemove} disabled={loading} />
      </Tooltip>
    </div>
  );
}

function ResultTable({ cells, bandFreq }) {
  const { styles } = useStyles();
  const getBandFreqRange = (r) => {
    const bandNum = Number(String(r.band).toLowerCase().replace(/^n/, ""));
    const freq = r.rat === "lte" ? bandFreq?.lte?.[bandNum] : bandFreq?.nr?.[bandNum];
    if (!freq) return "—";
    const dl = freq.dl ? `${freq.dl[0]}–${freq.dl[1]}` : null;
    const ul = freq.ul ? `${freq.ul[0]}–${freq.ul[1]}` : null;
    return [dl, ul].filter(Boolean).join(" / ");
  };
  const cols = [
    { title: "#", dataIndex: "cell_index", width: 50 },
    { title: "Band", dataIndex: "band", width: 80, render: (v, r) => {
      const label = r.rat === "lte" ? `B${String(v).replace(/^b/i, "")}` : String(v).toUpperCase();
      return <Tag color={r.rat === "lte" ? "green" : "blue"}>{r.rat?.toUpperCase() || "NR"} {label}</Tag>;
    }},
    { title: "Band Range (MHz)", width: 180, render: (_, r) => <span>{getBandFreqRange(r)}</span> },
    { title: "BW (MHz)", dataIndex: "bandwidth_mhz", width: 70, render: v => v != null ? v : "—" },
    { title: "DL ARFCN", width: 90, render: (_, r) => r.dl_freq_mhz != null ? (r.dl_arfcn ?? r.dl_earfcn ?? "—") : "—" },
    { title: "DL Freq (MHz)", dataIndex: "dl_freq_mhz", width: 100, render: v => v != null ? v : "—" },
    { title: "DL Range (MHz)", width: 170, render: (_, r) => r.dl_freq_low_mhz != null ? `${r.dl_freq_low_mhz} – ${r.dl_freq_high_mhz}` : "—" },
    { title: "UL ARFCN", width: 90, render: (_, r) => r.ul_freq_mhz != null ? (r.ul_arfcn ?? r.ul_earfcn ?? "—") : "—" },
    { title: "UL Freq (MHz)", dataIndex: "ul_freq_mhz", width: 100, render: v => v != null ? v : "—" },
    { title: "UL Range (MHz)", width: 170, render: (_, r) => r.ul_freq_low_mhz != null ? `${r.ul_freq_low_mhz} – ${r.ul_freq_high_mhz}` : "—" },
  ].filter(Boolean);

  return (
    <Table size="small" dataSource={(cells || []).map((c, i) => ({ ...c, key: i }))}
      columns={cols} pagination={false} scroll={{ x: true }}
      className={styles.resultTable} />
  );
}

function ArfcnContent({ nrBandBw, lteBandBw, nrRaster, bandFreq }) {
  const { styles } = useStyles();
  const [cells, setCells] = useState([{ rat: "nr", band: null, bw: null, adjacent: false }]);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const addCell = () => setCells(prev => [...prev, { rat: "nr", band: null, bw: null, adjacent: false }]);
  const removeCell = i => setCells(prev => prev.filter((_, idx) => idx !== i));
  const updateCell = (i, val) => setCells(prev => prev.map((c, idx) => idx === i ? val : c));

  // For each cell, showAdjacent = true if there's a previous cell with the same band (regardless of RAT)
  const bandKey = c => c.band;
  const showAdjacentFlags = cells.map((cell, i) => {
    if (!cell.band || i === 0) return false;
    return cells.slice(0, i).some(prev => prev.band && bandKey(prev) === bandKey(cell));
  });

  const run = async () => {
    const invalid = cells.find(c => !c.band || !c.bw);
    if (invalid) return message.warning("Please fill in band and bandwidth for all cells");
    setLoading(true); setResult(null); setError(null);
    try {
      const bandwidths = cells.map(c => c.bw);
      const bands = cells.map(c => c.rat === "lte" ? String(c.band) : `n${c.band}`);
      const scs_khz = cells.find(c => c.rat === "nr")?.scs ?? DEFAULT_SCS(cells.find(c => c.rat === "nr")?.band);
      const per_cell_raster = cells.map(c => c.rat === "nr" ? (c.raster ?? null) : null);
      const per_cell_scs = cells.map(c => c.rat === "nr" ? (c.scs ?? DEFAULT_SCS(c.band)) : null);
      const payload = {
        band: bands[0],
        bandwidths,
        bands,
        scs_khz,
        adjacent: false,
        adjacent_flags: cells.map((c, i) => showAdjacentFlags[i] ? !!c.adjacent : null),
        per_cell_raster,
        per_cell_scs,
      };
      const res = await request.post("/solu/tools/nr/arfcn", payload);
      const data = res?.data;
      if (!data) {
        const msg = res?.message || res?.response?.data?.message || (res instanceof Error ? res.message : null);
        setError(msg || "Request failed");
      } else if (data.error) {
        setError(data.error);
      } else {
        const results = (data.results || []).map((r, i) => ({
          ...r,
          band: r.band ?? bands[i],
          rat: cells[i]?.rat || "nr",
          bandwidth_mhz: r.bandwidth_mhz ?? bandwidths[i],
        }));
        setResult({ ...data, results });
      }
    } catch (e) {
      console.error("ArfcnSlotTool error:", e);
      setError(e?.response?.data?.message || e?.message || "Request failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={styles.contentWrapper}>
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
              nrRaster={nrRaster}
              bandFreq={bandFreq}
              showAdjacent={showAdjacentFlags[i]} />
          ))}
        </div>
        <Button size="small" icon={<PlusOutlined />} onClick={addCell}
          disabled={loading || cells.length >= 6} className={styles.addCellBtn}>
          Add Cell
        </Button>
      </div>

      <div className={styles.runRow}>
        <Button type="primary" icon={<SearchOutlined />} loading={loading} onClick={run}>
          Calculate ARFCN
        </Button>
      </div>

      {loading && <div className={styles.spinWrapper}><Spin /></div>}

      {error && <div style={{ color: "#e65d6a", fontSize: 13, marginTop: 12 }}>{error}</div>}

      {result && !error && (
        <div className={styles.resultWrapper}>
          <div className={styles.resultHeader}>
            <Tag color="success">ARFCN Calculated</Tag>
            <Text type="secondary" style={{ fontSize: 12 }}>{result.results?.length} cell(s)</Text>
          </div>
          <ResultTable cells={result.results} bandFreq={bandFreq} />
          <FrequencySpectrumChart cells={result.results} bandFreq={bandFreq} />
        </div>
      )}
    </div>
  );
}

export default function ArfcnSlotTool({ inline }) {
  const [nrBandBw, setNrBandBw] = useState({});
  const [lteBandBw, setLteBandBw] = useState({});
  const [nrRaster, setNrRaster] = useState({});
  const [bandFreq, setBandFreq] = useState({ nr: {}, lte: {} });

  useEffect(() => {
    request.get("/solu/tools/nr/band-bw").then(res => {
      const d = res?.data;
      if (d) {
        setNrBandBw(d.nr || {});
        setLteBandBw(d.lte || {});
        setNrRaster(d.nr_raster || {});
        setBandFreq({ nr: d.nr_freq || {}, lte: d.lte_freq || {} });
      }
    });
  }, []);

  return <ArfcnContent nrBandBw={nrBandBw} lteBandBw={lteBandBw} nrRaster={nrRaster} bandFreq={bandFreq} />;
}
