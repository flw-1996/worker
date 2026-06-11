import { useState, useEffect, useRef } from "react";
import { useTranslation } from "react-i18next";
import { Card, Button, Input } from "antd";
import { SwapOutlined, ExperimentOutlined, ArrowLeftOutlined, CloseOutlined, BugOutlined, SearchOutlined } from "@ant-design/icons";
import { useStyles } from "./style";
import ArfcnTool from "./ArfcnTool";
import PimCombinationTool from "./PimCombinationTool";
import ArfcnSlotTool from "./ArfcnSlotTool";
import PimInterferenceTool from "./PimInterferenceTool";

const TOOLS = [
  {
    key: "nr_arfcn",
    icon: <SwapOutlined style={{ fontSize: 18, color: "#667eea" }} />,
    title: "ARFCN / EARFCN Converter",
    desc: "Convert between ARFCN/EARFCN and frequency (MHz) for NR FR1 and LTE bands. Based on 3GPP TS 38.104 / TS 36.101.",
    label: "NR & LTE",
  },
  {
    key: "arfcn_slot",
    icon: <ExperimentOutlined style={{ fontSize: 18, color: "#23969a" }} />,
    title: "ARFCN Slots Calculator",
    desc: "Calculate valid ARFCN/EARFCN slots for a given NR or LTE band and bandwidth. Supports multi-cell placement with adjacent/non-adjacent options.",
    label: "NR & LTE",
  },
  {
    key: "pim_combination",
    icon: <ExperimentOutlined style={{ fontSize: 18, color: "#f59e0b" }} />,
    title: "PIM Free Finder",
    desc: "Find a PIM-free ARFCN assignment for multi-band cells. Specify band, RAT and bandwidth per cell.",
    label: "PIM AC",
  },
  {
    key: "pim_interference",
    icon: <BugOutlined style={{ fontSize: 18, color: "#e65d6a" }} />,
    title: "PIM Interference Finder",
    desc: "Find a cell frequency combination that intentionally produces 3rd order, 5th order, or both 3rd & 5th order PIM interference. Useful for PIM testing and validation scenarios.",
    label: "PIM AC",
  },
];

const TOOL_MAX_WIDTH = {
  nr_arfcn: 860,
  arfcn_slot: 1100,
  pim_combination: 1100,
  pim_interference: 1100,
};

const TOOL_COMPONENTS = {
  nr_arfcn: <ArfcnTool inline />,
  arfcn_slot: <ArfcnSlotTool inline />,
  pim_combination: <PimCombinationTool inline />,
  pim_interference: <PimInterferenceTool inline />,
};

function Tools({ visible: pageVisible }) {
  const { t } = useTranslation();
  const { styles } = useStyles();
  const [tabs, setTabs] = useState(() => {
    try { return JSON.parse(sessionStorage.getItem("tools_tabs") || "[]"); } catch { return []; }
  });
  const [activeKey, setActiveKey_] = useState(() => sessionStorage.getItem("tools_activeKey") || null);

  const setActiveKey = (key) => {
    setActiveKey_(key);
    if (key) sessionStorage.setItem("tools_activeKey", key);
    else sessionStorage.removeItem("tools_activeKey");
  };

  const [toolVisible, setToolVisible] = useState(!!activeKey);
  const pendingToolAnim = useRef(false);

  const [pageAnim, setPageAnim] = useState(false);
  const pendingPageAnim = useRef(false);

  useEffect(() => {
    if (pageVisible) {
      setPageAnim(false);
      pendingPageAnim.current = true;
      requestAnimationFrame(() => requestAnimationFrame(() => { pendingPageAnim.current = false; setPageAnim(true); }));
    } else {
      setPageAnim(false);
    }
  }, [pageVisible]);

  useEffect(() => {
    if (pendingToolAnim.current && activeKey) {
      pendingToolAnim.current = false;
      requestAnimationFrame(() => requestAnimationFrame(() => setToolVisible(true)));
    }
  }, [activeKey]);

  const handleCardClick = (tool) => {
    setTabs(prev => {
      const next = prev.find(t => t.key === tool.key) ? prev : [...prev, tool];
      sessionStorage.setItem("tools_tabs", JSON.stringify(next));
      return next;
    });
    setToolVisible(false);
    pendingToolAnim.current = true;
    setActiveKey(tool.key);
  };

  const handleClose = (targetKey) => {
    setTabs(prev => {
      const remaining = prev.filter(t => t.key !== targetKey);
      sessionStorage.setItem("tools_tabs", JSON.stringify(remaining));
      if (activeKey === targetKey) {
        if (remaining.length > 0) {
          setActiveKey(remaining[remaining.length - 1].key);
        } else {
          setToolVisible(false);
          setActiveKey(null);
        }
      }
      return remaining;
    });
  };

  const [searchText, setSearchText] = useState('');
  const filteredTools = TOOLS.filter(tool => {
    if (!searchText) return true;
    const q = searchText.toLowerCase();
    return tool.title.toLowerCase().includes(q) || tool.desc.toLowerCase().includes(q) || tool.label.toLowerCase().includes(q);
  });

  return (
    <div style={{
      width: "100%", height: "100%",
      opacity: pageAnim ? 1 : 0,
      transform: pageAnim ? 'translateY(0)' : 'translateY(24px)',
      transition: pageAnim ? 'opacity 0.5s ease-out, transform 0.5s ease-out' : 'none',
    }}>
      {/* card 列表页 */}
      <div style={{ display: activeKey ? "none" : "block" }} className={styles.toolContainer}>
        <div className="tool-header">
          {t("genAi.tools")}
          <div className={styles.headerActions}>
            <Input
              prefix={<SearchOutlined style={{ color: '#888' }} />}
              placeholder={t("genAi.searchTools")}
              allowClear
              value={searchText}
              onChange={e => setSearchText(e.target.value)}
              style={{ width: 200, height: 36 }}
            />
          </div>
        </div>
        <div className="tool-flex">
          {filteredTools.map((tool) => (
            <Card
              key={tool.key}
              hoverable
              onClick={() => handleCardClick(tool)}
              style={{ cursor: "pointer" }}
            >
              <div className="card-type-label">{tool.label}</div>
              <div style={{ marginBottom: 12 }}>{tool.icon}</div>
              <div style={{ fontWeight: 600, fontSize: 15, marginBottom: 8 }}>{tool.title}</div>
              <div style={{ fontSize: 13, opacity: 0.65, lineHeight: 1.5 }}>{tool.desc}</div>
            </Card>
          ))}
        </div>
      </div>

      {/* tab 工具页，始终渲染保留状态 */}
      <div style={{
        display: "flex",
        flexDirection: "column", width: "100%",
        opacity: toolVisible ? 1 : 0,
        transform: toolVisible ? 'translateY(0)' : 'translateY(18px)',
        transition: 'opacity 0.4s ease, transform 0.4s ease',
        pointerEvents: toolVisible ? 'auto' : 'none',
        ...(!activeKey && !toolVisible ? { position: 'absolute', visibility: 'hidden' } : {}),
      }}>
        <div className={styles.tabBar}>
          <Button size="small" type="text" icon={<ArrowLeftOutlined />} onClick={() => { setToolVisible(false); setTimeout(() => setActiveKey(null), 200); }}
            style={{ margin: "4px 6px", color: "#888", flexShrink: 0 }} />
          {tabs.map(tool => (
            <div key={tool.key}
              className={`${styles.tabItem} ${activeKey === tool.key ? "active" : ""}`}
              onClick={() => setActiveKey(tool.key)}
            >
              {tool.title}
              <CloseOutlined
                style={{ fontSize: 10, marginLeft: 2 }}
                onClick={e => { e.stopPropagation(); handleClose(tool.key); }}
              />
            </div>
          ))}
        </div>
        {TOOLS.map(tool => (
          <div key={tool.key} style={{
            display: tabs.find(t => t.key === tool.key) && activeKey === tool.key ? "block" : "none",
            maxWidth: TOOL_MAX_WIDTH[tool.key],
            maxHeight: "75vh",
            overflow: "auto",
            margin: "16px auto 0",
            scrollbarWidth: "none",
            width: "100%",
          }}>
            {TOOL_COMPONENTS[tool.key]}
          </div>
        ))}
      </div>
    </div>
  );
}

export default Tools;
