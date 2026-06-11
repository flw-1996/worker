import { useState, useEffect } from "react";
import { Modal, Input, Button, Space, Typography, Select, message, Tag, Spin, Tabs } from "antd";
import { SwapOutlined } from "@ant-design/icons";
import { request } from "@/servers/request";
import { useStyles } from "./ArfcnToolStyle";

const { Text } = Typography;

const MULTI_SCS_BANDS = new Set(["n41", "n48", "n77", "n78", "n79", "n90", "n104"]);

function FreqRangeChart({ bandInfo, markerFreq, markerUlFreq, duplexMode }) {
  const { styles } = useStyles();
  if (!bandInfo) return null;
  const dl = bandInfo.dl_freq_range;
  const ul = bandInfo.ul_freq_range;
  const rows = [];
  if (dl?.[0] != null) rows.push({ label: "DL", lo: dl[0], hi: dl[1], color: "#976cf4" });
  if (ul?.[0] != null) rows.push({ label: "UL", lo: ul[0], hi: ul[1], color: "#d82177" });
  if (!rows.length) return null;

  const W = 500, PAD = 36;
  const rowH = 14, rowGap = 20;
  const totalH = rows.length * (rowH + rowGap) + 4;
  const allVals = rows.flatMap(r => [r.lo, r.hi]);
  if (markerFreq != null) allVals.push(markerFreq);
  if (markerUlFreq != null && duplexMode !== "TDD") allVals.push(markerUlFreq);
  const gMin = Math.min(...allVals), gMax = Math.max(...allVals);
  const span = gMax - gMin || 1;
  const toX = v => PAD + ((v - gMin) / span) * (W - PAD * 2);

  return (
    <svg width="100%" viewBox={`0 0 ${W} ${totalH}`} preserveAspectRatio="none" className={styles.chartSvg}>
      {rows.map((row, i) => {
        const x1 = toX(row.lo), x2 = toX(row.hi);
        const y = 12 + i * (rowH + rowGap);
        const marker = (duplexMode === "TDD" || row.label === "DL") ? markerFreq : markerUlFreq;
        const mx = marker != null ? toX(marker) : null;
        const inRange = marker != null && marker >= row.lo && marker <= row.hi;
        return (
          <g key={row.label}>
            <rect x={PAD} y={y} width={W - PAD * 2} height={rowH} rx={3} fill="rgba(128,128,128,0.1)" />
            <rect x={x1} y={y} width={Math.max(x2 - x1, 2)} height={rowH} rx={3} fill={row.color} />
            <text x={x1 - 4} y={y + rowH / 2 + 4} style={{ fontSize: 8 }} fill="#a5a889" textAnchor="end">{row.lo}</text>
            <text x={x2 + 4} y={y + rowH / 2 + 4} style={{ fontSize: 8 }} fill="#a5a889" textAnchor="start">{row.hi}</text>
            {mx != null && (
              <>
                <line x1={mx} y1={y - 2} x2={mx} y2={y + rowH + 2}
                  stroke={inRange ? "#23969A" : "#e65d6a"} strokeWidth={1}
                  strokeDasharray={inRange ? "0" : "3,2"} />
                <text x={mx} y={y - 4} style={{ fontSize: 8 }} fill={inRange ? "#23969A" : "#e65d6a"} textAnchor="middle">
                  {marker}
                </text>
              </>
            )}
          </g>
        );
      })}
    </svg>
  );
}

const IR = ({ label, value }) => {
  const { styles } = useStyles();
  return (
    <div className={styles.irRow}>
      <Text type="secondary" className={styles.irLabel}>{label}</Text>
      <Text className={styles.irValue}>{value ?? "—"}</Text>
    </div>
  );
};

function NrPanel({ bands }) {
  const { styles } = useStyles();
  const [selectedBand, setSelectedBand] = useState(null);
  const [bandInfo, setBandInfo] = useState(null);
  const [bandLoading, setBandLoading] = useState(false);
  const [selectedScs, setSelectedScs] = useState(null);
  const [arfcn, setArfcn] = useState("");
  const [freq, setFreq] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleBandChange = async (band) => {
    setSelectedBand(band); setBandInfo(null); setBandLoading(true); setResult(null);
    const isMultiScs = MULTI_SCS_BANDS.has(band);
    if (!isMultiScs) {
      setSelectedScs(15);
    } else {
      setSelectedScs(null);
    }
    try {
      const res = await request.get(`/solu/tools/nr/band/${band}`);
      setBandInfo(res?.data);
      if (isMultiScs && res?.data?.supported_bw) {
        const defaultScs = Number(Object.keys(res.data.supported_bw).find(s => res.data.supported_bw[s].length > 0));
        if (defaultScs) setSelectedScs(defaultScs);
      }
    } finally { setBandLoading(false); }
  };

  const convert = async (payload) => {
    setLoading(true);
    try {
      const res = await request.post("/solu/tools/nr/arfcn/convert", { ...payload, band: selectedBand, scs_khz: selectedScs });
      console.log('NR Convert Response:', res);
      if (res?.success === false) message.error(res.message);
      else setResult(res?.data);
    } catch { message.error("Request failed"); }
    finally { setLoading(false); }
  };

  const markerFreq = result ? (result.freq_mhz ?? result.freq_actual_mhz ?? null) : null;
  const arfcnPlaceholder = bandInfo?.dl_arfcn_range?.[0] != null
    ? `e.g. ${Math.round((bandInfo.dl_arfcn_range[0] + bandInfo.dl_arfcn_range[1]) / 2)}`
    : bandInfo?.ul_arfcn_range?.[0] != null
    ? `e.g. ${Math.round((bandInfo.ul_arfcn_range[0] + bandInfo.ul_arfcn_range[1]) / 2)}`
    : "e.g. 422000";
  const freqPlaceholder = bandInfo?.dl_freq_range?.[0] != null
    ? `e.g. ${((bandInfo.dl_freq_range[0] + bandInfo.dl_freq_range[1]) / 2).toFixed(1)}`
    : bandInfo?.ul_freq_range?.[0] != null
    ? `e.g. ${((bandInfo.ul_freq_range[0] + bandInfo.ul_freq_range[1]) / 2).toFixed(1)}`
    : "e.g. 2110.0";

  return (
    <>
      <div className={styles.bandSelectRow}>
        <div className={styles.bandSelectFlex}>
          <Text type="secondary" className={styles.fieldLabel}>Select Band <span style={{ color: "#ff4d4f" }}>*</span></Text>
          <Select showSearch placeholder="e.g. n3, n41, n78"
            className={styles.fieldSelect} options={bands} value={selectedBand}
            onChange={handleBandChange} listHeight={400}
            filterOption={(input, opt) => opt.value.includes(input.toLowerCase())} />
        </div>
        {selectedBand && MULTI_SCS_BANDS.has(selectedBand) && (
          <div className={styles.rasterFlex}>
            <Text type="secondary" className={styles.fieldLabel}>ΔF Raster</Text>
            <Select allowClear placeholder="kHz"
              className={styles.fieldSelect} value={selectedScs}
              onChange={v => { setSelectedScs(v); setResult(null); }}
              onClear={() => setSelectedScs(null)}
              options={bandInfo?.delta_f_raster_by_scs
                ? Object.entries(bandInfo.delta_f_raster_by_scs)
                    .sort(([a], [b]) => Number(a) - Number(b))
                    .map(([scs, raster]) => ({ label: `${raster} kHz`, value: Number(scs) }))
                : []} />
          </div>
        )}
      </div>

      <div className={styles.panelRow}>
        {(bandLoading || bandInfo) && (
          <div className={styles.bandInfoCol}>
            {bandLoading && <Spin size="small" />}
            {bandInfo && (
              <div className={styles.bandInfoBox}>
                <div className={styles.bandTagRow}>
                  <Tag color="blue" className={styles.bandTag}>{bandInfo.duplex_mode}</Tag>
                  <Tag color="purple" className={styles.bandTag}>{bandInfo.band}</Tag>
                </div>
                {bandInfo.dl_freq_range?.[0] != null && <IR label={bandInfo.duplex_mode === "TDD" ? "Freq" : "DL Freq"} value={`${bandInfo.dl_freq_range[0]}–${bandInfo.dl_freq_range[1]} MHz`} />}
                {bandInfo.duplex_mode !== "TDD" && bandInfo.ul_freq_range?.[0] != null && <IR label="UL Freq" value={`${bandInfo.ul_freq_range[0]}–${bandInfo.ul_freq_range[1]} MHz`} />}
                {bandInfo.dl_arfcn_range?.[0] != null && <IR label={bandInfo.duplex_mode === "TDD" ? "ARFCN" : "DL ARFCN"} value={`${bandInfo.dl_arfcn_range[0]}–${bandInfo.dl_arfcn_range[1]}`} />}
                {bandInfo.duplex_mode !== "TDD" && bandInfo.ul_arfcn_range?.[0] != null && <IR label="UL ARFCN" value={`${bandInfo.ul_arfcn_range[0]}–${bandInfo.ul_arfcn_range[1]}`} />}
                <IR label="Step" value={selectedScs && bandInfo.nref_step_by_scs?.[selectedScs] != null ? bandInfo.nref_step_by_scs[selectedScs] : bandInfo.nref_step} />
                <IR label="F Raster" value={selectedScs && bandInfo.delta_f_raster_by_scs?.[selectedScs] != null ? `${bandInfo.delta_f_raster_by_scs[selectedScs]} kHz` : bandInfo.delta_f_raster != null ? `${bandInfo.delta_f_raster} kHz` : "—"} />
                {bandInfo.duplex_spacing_mhz != null && bandInfo.duplex_spacing_mhz !== 0 && <IR label="Duplex Spacing" value={`${bandInfo.duplex_spacing_mhz} MHz`} />}
                {bandInfo.supported_bw && (
                  <div style={{ marginTop: 6 }}>
                    {Object.entries(bandInfo.supported_bw).map(([scs, bws]) =>
                      bws.length > 0 && (
                        <div key={scs} className={styles.scsText}>
                          SCS {scs}kHz: {bws.join(", ")} MHz
                        </div>
                      )
                    )}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        <div className={styles.inputCol}>
          <Space direction="vertical" style={{ width: "100%" }} size={12}>
            <div className={styles.convertRow}>
              <div className={styles.convertItem}>
                <Text type="secondary" className={styles.fieldLabel}>ARFCN → Frequency (MHz)</Text>
                <Space.Compact className={styles.compactInput}>
                  <Input placeholder={arfcnPlaceholder} value={arfcn}
                    onChange={e => { setArfcn(e.target.value); setResult(null); }}
                    onPressEnter={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseInt(arfcn || arfcnPlaceholder.replace("e.g. ", "")); if (!isNaN(v)) convert({ arfcn: v }); }} />
                  <Button type="primary" icon={<SwapOutlined />} loading={loading}
                    onClick={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseInt(arfcn || arfcnPlaceholder.replace("e.g. ", "")); if (isNaN(v)) return message.warning("Invalid ARFCN"); convert({ arfcn: v }); }}>
                    Convert
                  </Button>
                </Space.Compact>
              </div>
              <div className={styles.convertItem}>
                <Text type="secondary" className={styles.fieldLabel}>Frequency (MHz) → ARFCN</Text>
                <Space.Compact className={styles.compactInput}>
                  <Input placeholder={freqPlaceholder} value={freq}
                    onChange={e => { setFreq(e.target.value); setResult(null); }}
                    onPressEnter={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseFloat(freq || freqPlaceholder.replace("e.g. ", "")); if (!isNaN(v)) convert({ freq_mhz: v }); }} />
                  <Button type="primary" icon={<SwapOutlined />} loading={loading}
                    onClick={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseFloat(freq || freqPlaceholder.replace("e.g. ", "")); if (isNaN(v)) return message.warning("Invalid frequency"); convert({ freq_mhz: v }); }}>
                    Convert
                  </Button>
                </Space.Compact>
              </div>
            </div>

            {result && (
              <div className={styles.resultBox}>
                {result.arfcn !== undefined && <IR label={result.duplex_mode === "TDD" ? "DL/UL ARFCN" : "DL ARFCN"} value={result.arfcn} />}
                {result.freq_mhz !== undefined && <IR label={result.duplex_mode === "TDD" ? "DL/UL Frequency" : "DL Frequency"} value={`${result.freq_mhz} MHz`} />}
                {result.freq_actual_mhz !== undefined && result.freq_actual_mhz !== result.freq_mhz && <IR label="Snapped to" value={`${result.freq_actual_mhz} MHz`} />}
                {result.ul_arfcn !== undefined && result.duplex_mode !== "TDD" && <IR label="UL ARFCN" value={result.ul_arfcn} />}
                {result.ul_freq_mhz !== undefined && result.duplex_mode !== "TDD" && <IR label="UL Frequency" value={`${result.ul_freq_mhz} MHz`} />}
                {result.warning && <div className={styles.resultWarning}>⚠️ {result.warning}</div>}
                {result.note && <div className={styles.resultNote}>ℹ️ {result.note}</div>}
              </div>
            )}
          </Space>
        </div>
      </div>

      {bandInfo && (
        <div className={styles.chartWrapper}>
          <FreqRangeChart bandInfo={bandInfo} markerFreq={markerFreq} markerUlFreq={result?.ul_freq_mhz ?? null} duplexMode={bandInfo?.duplex_mode} />
          <div className={styles.legend}>
            {bandInfo.dl_freq_range?.[0] != null && (
              <span className={styles.legendItem}>
                <span className={styles.legendDot} style={{ background: "#976cf4" }} />DL
              </span>
            )}
            {bandInfo.ul_freq_range?.[0] != null && (
              <span className={styles.legendItem}>
                <span className={styles.legendDot} style={{ background: "#d82177" }} />UL
              </span>
            )}
          </div>
        </div>
      )}
    </>
  );
}

function LtePanel({ bands }) {
  const { styles } = useStyles();
  const [selectedBand, setSelectedBand] = useState(null);
  const [bandInfo, setBandInfo] = useState(null);
  const [bandLoading, setBandLoading] = useState(false);
  const [earfcn, setEarfcn] = useState("");
  const [freq, setFreq] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleBandChange = async (band) => {
    setSelectedBand(band); setBandInfo(null); setBandLoading(true); setResult(null);
    try {
      const res = await request.get(`/solu/tools/lte/band/${band}`);
      setBandInfo(res?.data);
    } finally { setBandLoading(false); }
  };

  const convert = async (payload) => {
    setLoading(true);
    try {
      const res = await request.post("/solu/tools/lte/earfcn/convert", { ...payload, band: selectedBand });
      if (res?.success === false) message.error(res.message);
      else setResult(res?.data);
    } catch { message.error("Request failed"); }
    finally { setLoading(false); }
  };

  const markerFreq = result?.dl_freq_mhz ?? null;
  const earfcnPlaceholder = bandInfo?.dl_earfcn_range?.[0] != null
    ? `e.g. ${Math.round((bandInfo.dl_earfcn_range[0] + bandInfo.dl_earfcn_range[1]) / 2)}`
    : "e.g. 1575";
  const freqPlaceholder = bandInfo?.dl_freq_range?.[0] != null
    ? `e.g. ${((bandInfo.dl_freq_range[0] + bandInfo.dl_freq_range[1]) / 2).toFixed(1)}`
    : "e.g. 1842.5";

  return (
    <>
      <div className={styles.bandSelectRow}>
        <div className={styles.bandSelectFlex}>
          <Text type="secondary" className={styles.fieldLabel}>Select Band <span style={{ color: "#ff4d4f" }}>*</span></Text>
          <Select showSearch placeholder="e.g. B1, B3, B41"
            className={styles.fieldSelect} options={bands} value={selectedBand}
            onChange={handleBandChange} listHeight={400}
            filterOption={(input, opt) => opt.value.toLowerCase().includes(input.toLowerCase())} />
        </div>
      </div>

      <div className={styles.panelRow}>
        {(bandLoading || bandInfo) && (
          <div className={styles.bandInfoCol}>
            {bandLoading && <Spin size="small" />}
            {bandInfo && (
              <div className={styles.bandInfoBox}>
                <div className={styles.bandTagRow}>
                  <Tag color="blue" className={styles.bandTag}>{bandInfo.duplex_mode}</Tag>
                  <Tag color="green" className={styles.bandTag}>{bandInfo.band}</Tag>
                </div>
                {bandInfo.dl_freq_range?.[0] != null && <IR label={bandInfo.duplex_mode === "TDD" ? "Freq" : "DL Freq"} value={`${bandInfo.dl_freq_range[0]}–${bandInfo.dl_freq_range[1]} MHz`} />}
                {bandInfo.duplex_mode !== "TDD" && bandInfo.ul_freq_range?.[0] != null && <IR label="UL Freq" value={`${bandInfo.ul_freq_range[0]}–${bandInfo.ul_freq_range[1]} MHz`} />}
                {bandInfo.dl_earfcn_range?.[0] != null && <IR label={bandInfo.duplex_mode === "TDD" ? "EARFCN" : "DL EARFCN"} value={`${bandInfo.dl_earfcn_range[0]}–${bandInfo.dl_earfcn_range[1]}`} />}
                {bandInfo.duplex_mode !== "TDD" && bandInfo.ul_earfcn_range?.[0] != null && <IR label="UL EARFCN" value={`${bandInfo.ul_earfcn_range[0]}–${bandInfo.ul_earfcn_range[1]}`} />}
                {bandInfo.duplex_spacing_mhz != null && bandInfo.duplex_spacing_mhz !== 0 && <IR label="Duplex Spacing" value={`${bandInfo.duplex_spacing_mhz} MHz`} />}
                {bandInfo.supported_bw?.length > 0 && (
                  <div className={styles.bwText}>BW: {bandInfo.supported_bw.join(", ")} MHz</div>
                )}
              </div>
            )}
          </div>
        )}

        <div className={styles.inputCol}>
          <Space direction="vertical" style={{ width: "100%" }} size={12}>
            <div className={styles.convertRow}>
              <div className={styles.convertItem}>
                <Text type="secondary" className={styles.fieldLabel}>EARFCN → Frequency (MHz)</Text>
                <Space.Compact className={styles.compactInput}>
                  <Input placeholder={earfcnPlaceholder} value={earfcn}
                    onChange={e => { setEarfcn(e.target.value); setResult(null); }}
                    onPressEnter={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseInt(earfcn || earfcnPlaceholder.replace("e.g. ", "")); if (!isNaN(v)) convert({ earfcn: v }); }} />
                  <Button type="primary" icon={<SwapOutlined />} loading={loading}
                    onClick={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseInt(earfcn || earfcnPlaceholder.replace("e.g. ", "")); if (isNaN(v)) return message.warning("Invalid EARFCN"); convert({ earfcn: v }); }}>
                    Convert
                  </Button>
                </Space.Compact>
              </div>
              <div className={styles.convertItem}>
                <Text type="secondary" className={styles.fieldLabel}>Frequency (MHz) → EARFCN</Text>
                <Space.Compact className={styles.compactInput}>
                  <Input placeholder={freqPlaceholder} value={freq}
                    onChange={e => { setFreq(e.target.value); setResult(null); }}
                    onPressEnter={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseFloat(freq || freqPlaceholder.replace("e.g. ", "")); if (!isNaN(v)) convert({ freq_mhz: v }); }} />
                  <Button type="primary" icon={<SwapOutlined />} loading={loading}
                    onClick={() => { if (!selectedBand) return message.warning("Please select a band first"); const v = parseFloat(freq || freqPlaceholder.replace("e.g. ", "")); if (isNaN(v)) return message.warning("Invalid frequency"); convert({ freq_mhz: v }); }}>
                    Convert
                  </Button>
                </Space.Compact>
              </div>
            </div>

            {result && (
              <div className={styles.resultBox}>
                {result.band && <IR label="Band" value={result.band} />}
                {result.dl_earfcn !== undefined && <IR label="DL EARFCN" value={result.dl_earfcn} />}
                {result.dl_freq_mhz !== undefined && <IR label="DL Frequency" value={`${result.dl_freq_mhz} MHz`} />}
                {result.freq_actual_mhz !== undefined && <IR label="Snapped to" value={`${result.freq_actual_mhz} MHz`} />}
                {result.ul_earfcn !== undefined && <IR label="UL EARFCN" value={result.ul_earfcn} />}
                {result.ul_freq_mhz !== undefined && <IR label="UL Frequency" value={`${result.ul_freq_mhz} MHz`} />}
                {result.warning && <div className={styles.resultWarning}>⚠️ {result.warning}</div>}
                {result.note && <div className={styles.resultNote}>ℹ️ {result.note}</div>}
              </div>
            )}
          </Space>
        </div>
      </div>

      {bandInfo && (
        <div className={styles.chartWrapper}>
          <FreqRangeChart
            bandInfo={{ ...bandInfo, dl_freq_range: bandInfo.dl_freq_range_chart ?? bandInfo.dl_freq_range, ul_freq_range: bandInfo.ul_freq_range_chart ?? bandInfo.ul_freq_range }}
            markerFreq={markerFreq} markerUlFreq={result?.ul_freq_mhz ?? null} duplexMode={bandInfo?.duplex_mode} />
          <div className={styles.legend}>
            {bandInfo.dl_freq_range?.[0] != null && (
              <span className={styles.legendItem}>
                <span className={styles.legendDot} style={{ background: "#976cf4" }} />DL
              </span>
            )}
            {bandInfo.ul_freq_range?.[0] != null && (
              <span className={styles.legendItem}>
                <span className={styles.legendDot} style={{ background: "#d82177" }} />UL
              </span>
            )}
          </div>
        </div>
      )}
    </>
  );
}

export default function ArfcnTool({ open, onClose, inline }) {
  const [nrBands, setNrBands] = useState([]);
  const [lteBands, setLteBands] = useState([]);

  useEffect(() => {
    if (!inline && !open) return;
    request.get("/solu/tools/nr/bands").then(res => setNrBands((res?.data || []).map(b => ({ label: b, value: b }))));
    request.get("/solu/tools/lte/bands").then(res => setLteBands((res?.data || []).map(b => ({ label: b, value: b }))));
  }, [open, inline]);

  const content = (
    <Tabs defaultActiveKey="nr" items={[
      { key: "nr",  label: "NR (FR1)",  children: <NrPanel  bands={nrBands} /> },
      { key: "lte", label: "LTE",       children: <LtePanel bands={lteBands} /> },
    ]} />
  );

  if (inline) return content;
  return (
    <Modal title="ARFCN ↔ Frequency Converter" open={open} onCancel={onClose}
      footer={null} width={860} styles={{ body: { maxHeight: "75vh", overflowY: "auto", padding: "8px 24px 16px" } }}>
      {content}
    </Modal>
  );
}
