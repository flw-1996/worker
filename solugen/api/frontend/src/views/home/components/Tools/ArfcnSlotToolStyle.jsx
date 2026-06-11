import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => ({
  contentWrapper: css`
    padding: 8px 24px 16px;
  `,
  sectionLabel: css`
    font-size: 12px;
  `,
  cellsSection: css`
    margin-bottom: 8px;
  `,
  cellsInner: css`
    margin-top: 8px;
  `,
  cellRow: css`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    .ant-select:not(.ant-select-disabled) .ant-select-selector {
      cursor: pointer;
    }
    .ant-select:not(.ant-select-disabled) .ant-select-selector input {
      cursor: pointer;
    }
  `,
  cellLabel: css`
    font-size: 12px;
    min-width: 48px;
  `,
  addCellBtn: css`
    margin-top: 4px;
  `,
  runRow: css`
    margin-top: 16px;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 16px;
  `,
  adjacentCell: css`
    display: flex;
    align-items: center;
    gap: 4px;
    min-width: 52px;
  `,
  spinWrapper: css`
    text-align: center;
    margin-top: 24px;
  `,
  resultWrapper: css`
    margin-top: 16px;
  `,
  resultHeader: css`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
  `,
  resultTable: css`
    margin-top: 4px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,

  // FrequencySpectrumChart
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
  chartLegend: css`
    display: flex;
    gap: 16px;
    margin-top: 8px;
    justify-content: center;
    flex-wrap: wrap;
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
}));
