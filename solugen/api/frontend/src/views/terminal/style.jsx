import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => ({
  tabBar: css`
    display: flex;
    align-items: center;
    background: ${token.terminalTabBarBg};
    border-bottom: 1px solid ${token.colorBorder};
    flex-shrink: 0;
    overflow-x: auto;
    width: 100%;
  `,

  tabItem: css`
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 6px 12px;
    cursor: pointer;
    flex-shrink: 0;
    font-size: 13px;
    border-bottom: 2px solid transparent;
    color: ${token.terminalTabTextColor} !important;
    &.active {
      border-bottom: 2px solid rgb(157, 96, 249);
      color: rgb(157, 96, 249);
    }
  `,

  terminalPanes: css`
    flex: 1;
    overflow: hidden;
    display: flex;
  `,

  terminalPane: css`
    display: flex;
    flex-direction: row;
    flex: 1;
    min-width: 0;
    overflow: hidden;
  `,

  terminalPaneMain: css`
    flex: 1;
    min-width: 0;
    min-height: 0;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  `,

  terminalCanvas: css`
    flex: 1;
    overflow: hidden;
    background: #0d1117;
    width: 100%;
    min-width: 0;
  `,

  tabActions: css`
    display: flex;
    align-items: center;
    gap: 1px;
    margin: 0 2px;
    flex-shrink: 0;
  `,

  btnAsk: css`
    color: #fff !important;
    font-weight: 400;
    padding: 0 4px !important;
    border-radius: 4px !important;
    background: linear-gradient(90deg, #0077db, #8653F3) !important;
    font-size: 11px !important;
    height: 22px !important;
    line-height: 22px !important;
    gap: 2px;
    transition: transform 0.15s;
    display: inline-flex !important;
    align-items: center !important;
    &:hover { transform: scale(1.08); }
  `,

  btnAutoRun: css`
    padding: 0 4px !important;
    font-size: 12px !important;
    font-weight: 400;
    height: 22px !important;
  `,

  btnAutoRunOn: css`
    color: #fff !important;
    font-weight: 400;
    border-radius: 4px !important;
    background: linear-gradient(90deg, #0077db, #8653F3) !important;
    font-size: 11px !important;
    line-height: 22px !important;
    transition: transform 0.15s;
    display: inline-flex !important;
    align-items: center !important;
    span { color: #fff !important; -webkit-text-fill-color: #fff !important; }
    &:hover { transform: scale(1.08); }
  `,

  btnAutoRunOff: css`
    color: #b45309 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #92400e !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,

  btnMode: css`
    padding: 0 4px !important;
    font-size: 12px !important;
    font-weight: 400;
    height: 22px !important;
    gap: 2px;
    color: #db2777 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #be185d !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,

  btnFullscreen: css`
    padding: 0 2px !important;
    color: #db2777 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #be185d !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
}));
