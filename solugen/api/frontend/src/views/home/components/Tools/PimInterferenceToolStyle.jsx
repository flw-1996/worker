import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => ({
  // FrequencySpectrumChart — reuse same layout as PimCombinationTool
  chartWrapper: css`
    margin-top: 16px;
    margin-bottom: 8px;
    position: relative;
  `,
  chartSvg: css`
    display: block;
    outline: none;
    border: none;
  `,
  legendItem: css`
    font-size: 11px;
    color: ${token.colorTextSecondary};
    display: flex;
    align-items: center;
    gap: 4px;
  `,
  legendDot: css`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
    opacity: 0.7;
  `,
  tooltipBox: css`
    background: ${token.colorBgElevated};
    border: 1px solid ${token.colorBorder};
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    line-height: 1.6;
  `,
  tooltipTitle: css`
    font-weight: 700;
    margin-bottom: 2px;
  `,
  tooltipText: css`
    color: ${token.colorTextSecondary};
  `,
  tooltipLabel: css`
    font-weight: 700;
  `,

  // Layout
  contentWrapper: css`
    padding: 8px 24px 16px;
  `,
  topRow: css`
    margin-bottom: 12px;
    display: flex;
    gap: 24px;
    align-items: center;
    flex-wrap: nowrap;
  `,
  sectionLabel: css`
    font-size: 12px;
  `,
  attemptsInput: css`
    margin-top: 4px;
  `,
  cellsSection: css`
    margin-bottom: 8px;
  `,
  cellsInner: css`
    margin-top: 8px;
  `,
  addCellBtn: css`
    margin-top: 4px;
  `,
  runRow: css`
    margin-top: 16px;
    display: flex;
    justify-content: flex-end;
  `,
  spinWrapper: css`
    text-align: center;
    margin-top: 24px;
  `,
  resultWrapper: css`
    margin-top: 8px;
  `,
  resultBlock: css`
    margin-bottom: 16px;
  `,
  resultHeader: css`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    flex-wrap: wrap;
  `,
  attemptsText: css`
    font-size: 12px;
  `,
  noResultText: css`
    padding: 12px 0;
    color: #999;
    font-size: 12px;
  `,
  noResultLink: css`
    font-size: 12px;
  `,
  resultTable: css`
    margin-top: 8px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,
  victimTable: css`
    margin-top: 12px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,
  sectionTitle: css`
    font-size: 12px;
    font-weight: 600;
    color: ${token.colorTextSecondary};
    margin: 12px 0 4px;
  `,

  pimModeGroup: css`
    display: inline-flex;
    gap: 6px;
    position: relative;
  `,
  pimModeIndicator: css`
    position: absolute;
    border-radius: 4px;
    background: #976CF420;
    border: 1px dashed #976CF4;
    transition: left 0.25s cubic-bezier(0.4, 0, 0.2, 1), width 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    pointer-events: none;
    box-sizing: border-box;
  `,
  pimModeBtn: css`
    font-size: 13px;
    padding: 2px 8px;
    border-radius: 4px;
    border: 1px dashed ${token.colorBorder};
    background: transparent;
    color: ${token.colorTextSecondary};
    cursor: pointer;
    position: relative;
    transition: color 0.2s, border-color 0.2s, transform 0.15s;
    &:hover {
      border-color: #976CF480;
      color: #976CF4;
    }
    &:active {
      transform: scale(0.95);
    }
  `,
  cellRow: css`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    .ant-select .ant-select-selector {
      cursor: pointer !important;
    }
    .ant-select .ant-select-selector input {
      cursor: pointer !important;
    }
    .ant-select .ant-select-arrow {
      cursor: pointer !important;
    }
  `,
  cellLabel: css`
    font-size: 12px;
    min-width: 48px;
  `,
}));
