import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => ({
  strip: css`
    width: 100%;
    margin-top: 8px;
    display: flex;
    justify-content: center;
    animation: fadeInUp 0.4s ease;

    @keyframes fadeInUp {
      from { opacity: 0; transform: translateY(6px); }
      to   { opacity: 1; transform: translateY(0); }
    }
  `,
  track: css`
    display: inline-flex;
    gap: 10px;
    opacity: 1;
    transition: opacity 0.3s ease;
  `,
  trackFading: css`
    opacity: 0;
  `,
  card: css`
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
    padding: 6px 10px;
    border-radius: 8px;
    border: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    cursor: pointer;
    transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;

    &:hover {
      border-color: #667eea;
      box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
      transform: translateY(-1px);
    }
  `,
  cardTitle: css`
    font-size: 12px;
    font-weight: 600;
    color: ${token.toolCardTitleColor};
    white-space: nowrap;
  `,
  cardDesc: css`
    font-size: 11px;
    color: ${token.colorTextTertiary};
    white-space: nowrap;
  `,
}));
