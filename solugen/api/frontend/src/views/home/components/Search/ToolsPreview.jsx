import { SwapOutlined, ExperimentOutlined, BugOutlined } from "@ant-design/icons";
import { useStyles } from "./ToolsPreviewStyle";

const TOOLS = [
  { key: "nr_arfcn", icon: <SwapOutlined style={{ fontSize: 14, color: "#667eea" }} />, title: "ARFCN / EARFCN Converter" },
  { key: "arfcn_slot", icon: <ExperimentOutlined style={{ fontSize: 14, color: "#23969a" }} />, title: "ARFCN Slots Calculator" },
  { key: "pim_combination", icon: <ExperimentOutlined style={{ fontSize: 14, color: "#f59e0b" }} />, title: "PIM Free Finder" },
  { key: "pim_interference", icon: <BugOutlined style={{ fontSize: 14, color: "#e65d6a" }} />, title: "PIM Interference Finder" },
];

export default function ToolsPreview({ onNavigate }) {
  const { styles, cx } = useStyles();

  return (
    <div className={cx(styles.strip)}>
      <div className={cx(styles.track)}>
        {TOOLS.map((tool) => (
          <div key={tool.key} className={cx(styles.card)} onClick={() => onNavigate?.()}>
            {tool.icon}
            <div className={cx(styles.cardTitle)}>{tool.title}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
