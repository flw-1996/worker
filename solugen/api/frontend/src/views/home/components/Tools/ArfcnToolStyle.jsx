import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => ({
  chartSvg: css`
    display: block;
    margin-top: 8px;
  `,
  legend: css`
    display: flex;
    gap: 12px;
    margin-top: -8px;
    justify-content: center;
  `,
  legendItem: css`
    font-size: 11px;
    color: #888;
    display: flex;
    align-items: center;
    gap: 4px;
  `,
  legendDot: css`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
  `,
  irRow: css`
    display: flex;
    justify-content: space-between;
    padding: 2px 0;
  `,
  irLabel: css`
    font-size: 11px;
  `,
  irValue: css`
    font-size: 11px;
  `,
  bandSelectRow: css`
    margin-bottom: 16px;
    display: flex;
    gap: 8px;
  `,
  bandSelectFlex: css`
    flex: 1;
  `,
  rasterFlex: css`
    flex: 0 0 120px;
  `,
  fieldLabel: css`
    font-size: 12px;
  `,
  fieldSelect: css`
    width: 100%;
    margin-top: 4px;
  `,
  panelRow: css`
    display: flex;
    gap: 20px;
    align-items: flex-start;
  `,
  bandInfoCol: css`
    flex: 0 0 200px;
    min-width: 0;
  `,
  bandInfoBox: css`
    background: rgba(102, 126, 234, 0.07);
    border-radius: 8px;
    padding: 10px 12px;
  `,
  bandTagRow: css`
    display: flex;
    gap: 4px;
    margin-bottom: 6px;
    flex-wrap: wrap;
  `,
  bandTag: css`
    font-size: 11px;
  `,
  bwText: css`
    margin-top: 6px;
    font-size: 10px;
    color: #888;
  `,
  scsText: css`
    font-size: 10px;
    color: #888;
    margin-top: 2px;
  `,
  inputCol: css`
    flex: 1;
    min-width: 0;
  `,
  convertRow: css`
    display: flex;
    gap: 16px;
  `,
  convertItem: css`
    flex: 1;
  `,
  compactInput: css`
    width: 100%;
    margin-top: 4px;
  `,
  resultBox: css`
    background: rgba(102, 126, 234, 0.08);
    border-radius: 8px;
    padding: 10px 12px;
  `,
  resultWarning: css`
    margin-top: 6px;
    color: #ff4d4f;
    font-size: 11px;
  `,
  resultNote: css`
    margin-top: 4px;
    color: #06b6d4;
    font-size: 11px;
  `,
  resultFootnote: css`
    margin-top: 4px;
    font-size: 10px;
    color: #aaa;
  `,
  chartWrapper: css`
    margin-top: 16px;
  `,
}));
