import { createStyles } from 'antd-style';

export default createStyles(({ token, css }) => ({
  page: css`
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: ${token.colorBgLayout};
    font-family: ${token.fontFamily};
  `,
  header: css`
    height: 48px;
    background: ${token.colorBgContainer};
    border-bottom: 1px solid ${token.colorBorder};
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 20px;
    flex-shrink: 0;
  `,
  headerLeft: css`
    display: flex;
    align-items: center;
    gap: 12px;
  `,
  headerTitle: css`
    font-size: 13px;
    font-weight: 600;
    color: ${token.colorText};
  `,
  headerBadge: css`
    font-size: 10px;
    padding: 1px 7px;
    border-radius: 10px;
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: #fff;
    font-weight: 500;
    letter-spacing: 0.3px;
  `,
  headerRight: css`
    display: flex;
    align-items: center;
    gap: 6px;
  `,
  iconBtn: css`
    height: 32px;
    padding: 0 10px;
    gap: 4px;
    border-radius: 10px;
    border: none;
    background: transparent;
    color: ${token.colorTextSecondary};
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s;
    font-size: 12px;
    &:hover {
      background: ${token.colorFillSecondary};
      color: ${token.colorText};
    }
  `,
  main: css`
    display: flex;
    flex: 1;
    overflow: hidden;
  `,
  chatPanel: css`
    width: 420px;
    min-width: 30%;
    max-width: 50%;
    display: flex;
    flex-direction: column;
    background: ${token.colorBgLayout};
    flex-shrink: 0;
  `,
  panelHeader: css`
    height: 36px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    font-size: 11px;
    font-weight: 500;
    color: ${token.colorTextDescription || token.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    flex-shrink: 0;
  `,
  panelHeaderLeft: css`
    display: flex;
    align-items: center;
    gap: 6px;
  `,
  liveDot: css`
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #52c41a;
    box-shadow: 0 0 6px rgba(82,196,26,0.6);
    animation: pulse 2s infinite;
    @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.4} }
  `,
  messages: css`
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    scrollbar-width: thin;
    scrollbar-color: ${token.colorBorder} transparent;
  `,
  msgRow: css`
    display: flex;
    gap: 8px;
    animation: fadeUp 0.25s ease;
    @keyframes fadeUp { from{opacity:0;transform:translateY(8px)} to{opacity:1;transform:translateY(0)} }
  `,
  msgRowUser: css`
    justify-content: flex-end;
    align-items: flex-end;
  `,
  msgRowAi: css`
    justify-content: flex-start;
    align-items: flex-start;
  `,
  avatar: css`
    width: 28px;
    height: 28px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    flex-shrink: 0;
    color: #fff;
  `,
  userAvatar: css`
    background: linear-gradient(135deg, #667eea, #764ba2);
  `,
  aiAvatar: css`
    background: linear-gradient(135deg, #23969a, #10b981);
  `,
  bubble: css`
    font-size: 13px;
    line-height: 1.6;
    word-break: break-word;
    max-width: 85%;
  `,
  userBubble: css`
    background: ${token.colorBgContainer};
    color: ${token.colorText};
    padding: 9px 14px;
    border-radius: 20px 20px 4px 20px;
    border: 1.5px solid ${token.colorBorder};
    white-space: pre-wrap;
  `,
  aiBubble: css`
    background: ${token.colorBgLayout};
    border: 1px solid ${token.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    color: ${token.colorText};
    p { margin: 0 0 8px; &:last-child { margin: 0; } }
    pre {
      background: ${token.colorFillQuaternary};
      border: 1px solid ${token.colorBorder};
      border-radius: 0 0 6px 6px;
      padding: 10px 12px;
      margin: 0;
      overflow-x: auto;
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      position: relative;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .code-block {
      margin: 8px 0;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid ${token.colorBorder};
    }
    .code-block pre { border: none; border-radius: 0; }
    .code-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 4px 12px;
      background: ${token.colorFill};
      font-size: 11px;
      font-weight: 600;
      color: ${token.colorTextSecondary};
      font-family: 'JetBrains Mono', monospace;
    }
    .copy-code-btn {
      padding: 4px;
      border-radius: 6px;
      border: none;
      background: transparent;
      color: ${token.colorTextSecondary};
      cursor: pointer;
      transition: all 0.2s;
      display: flex;
      align-items: center;
      justify-content: center;
      &:hover { color: ${token.colorPrimary}; }
      svg { pointer-events: none; }
    }
    code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      background: ${token.colorFillSecondary};
      padding: 1px 5px;
      border-radius: 3px;
    }
    pre code { background: none; padding: 0; }
    strong { font-weight: 600; }
  `,
  loadingBubble: css`
    background: ${token.colorBgLayout};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    display: flex;
    align-items: center;
    gap: 4px;
    span {
      width: 6px; height: 6px; border-radius: 50%;
      background: ${token.colorPrimary};
      animation: bounce 1.2s infinite;
      &:nth-child(2) { animation-delay: 0.2s; }
      &:nth-child(3) { animation-delay: 0.4s; }
    }
    @keyframes bounce { 0%,80%,100%{transform:scale(0.6);opacity:0.4} 40%{transform:scale(1);opacity:1} }
  `,
  inputArea: css`
    padding: 12px 16px;
    border-top: 1px solid ${token.colorBorder};
    flex-shrink: 0;
    background: ${token.colorBgContainer};
    display: flex;
    gap: 8px;
    align-items: flex-end;
  `,
  inputBox: css`
    flex: 1;
    textarea {
      box-sizing: border-box;
      min-height: 36px;
      max-height: 120px;
      padding: 7px 12px;
      border-radius: 10px;
      border: 1px solid ${token.colorBorder};
      background: ${token.colorBgLayout};
      color: ${token.colorText};
      font-family: ${token.fontFamily};
      font-size: 13px;
      resize: none;
      outline: none;
      line-height: 20px;
      transition: border-color 0.2s, box-shadow 0.2s;
      width: 100%;
      display: block;
      &:focus { border-color: #667eea; box-shadow: 0 0 0 2px rgba(102,126,234,0.15); }
      &::placeholder { color: ${token.colorTextDescription || token.colorTextSecondary}; }
    }
  `,
  fullEditor: css`
    flex: 1;
    width: 100%;
    padding: 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    line-height: 1.7;
    background: ${token.colorBgLayout};
    color: ${token.colorText};
    border: none;
    outline: none;
    resize: none;
    tab-size: 2;
    overflow-y: auto;
    scrollbar-width: thin;
    scrollbar-color: ${token.colorBorder} transparent;
    &::-webkit-scrollbar { width: 4px; }
    &::-webkit-scrollbar-thumb { background: ${token.colorBorder}; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,
  sendBtn: css`
    width: 44px;
    height: 36px;
    border-radius: 10px;
    border: none;
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: #fff;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s, box-shadow 0.2s;
    flex-shrink: 0;
    &:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(102,126,234,0.4); }
    &:disabled { opacity: 0.5; cursor: not-allowed; transform: none; box-shadow: none; }
  `,
  resizeHandle: css`
    width: 4px;
    flex-shrink: 0;
    cursor: col-resize;
    background: ${token.colorBorder};
    transition: background 0.2s;
    &:hover, &.active { background: ${token.colorPrimary}; }
  `,
  previewPanel: css`
    flex: 1;
    display: flex;
    flex-direction: column;
    background: ${token.colorBgLayout};
    overflow: hidden;
    min-width: 0;
  `,
  previewToolbar: css`
    height: 36px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    flex-shrink: 0;
    font-size: 11px;
    color: ${token.colorTextDescription || token.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
  `,
  toolbarLeft: css`
    display: flex;
    align-items: center;
    gap: 8px;
  `,
  toolbarRight: css`
    display: flex;
    align-items: center;
  `,
  toolbarBtnGroup: css`
    display: flex;
    align-items: center;
    background: rgba(255,255,255,0.04);
    border: 1px solid ${token.colorBorder};
    border-radius: 6px;
  `,
  smBtn: css`
    font-size: 12px;
    padding: 0 10px;
    height: 24px;
    border-radius: 0;
    border: none;
    box-shadow: -1px 0 0 ${token.colorBorder};
    background: transparent;
    cursor: pointer;
    transition: color 0.18s, background 0.18s, transform 0.15s;
    display: flex;
    align-items: center;
    gap: 4px;
    font-weight: 500;
    &:first-child { box-shadow: none; border-radius: 6px 0 0 6px; }
    &:last-child { border-radius: 0 6px 6px 0; }
    &:hover { color: #fff !important; transform: translateY(-1px); }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  renderBtn: css`color: #a78bfa; &:hover { background: #6d28d9; }`,
  copyBtn: css`color: #38bdf8; &:hover { background: #075985; }`,
  downloadBtn: css`color: #e879f9; &:hover { background: #86198f; }`,
  diagramView: css`
    flex: 1;
    display: flex;
    align-items: flex-start;
    justify-content: center;
    overflow: auto;
    padding: 20px;
    background: #ffffff;
    position: relative;
    img { border-radius: 6px; margin: auto; max-width: 100%; height: auto; }
    scrollbar-width: thin;
    scrollbar-color: ${token.colorBorder} transparent;
    &::-webkit-scrollbar { width: 4px; height: 4px; }
    &::-webkit-scrollbar-thumb { background: ${token.colorBorder}; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,
  emptyState: css`
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    color: ${token.colorTextDescription || token.colorTextSecondary};
    text-align: center;
    padding: 32px;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    p { opacity: 0.3; }
  `,
  emptyIcon: css`
    font-size: 48px;
    opacity: 0.2;
    background: linear-gradient(135deg, ${token.colorPrimary}, ${token.colorPrimaryBg || token.colorPrimary});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  `,
  codeTabBar: css`
    height: 32px;
    display: flex;
    align-items: center;
    border-top: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    flex-shrink: 0;
    padding: 0 12px;
    font-size: 11px;
    color: ${token.colorTextDescription || token.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
    gap: 6px;
  `,
  codeTabToggle: css`
    margin-left: auto;
    cursor: pointer;
    color: ${token.colorTextSecondary};
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 12px;
    border: none;
    background: transparent;
    display: flex;
    align-items: center;
    &:hover { color: ${token.colorText}; background: ${token.colorFillSecondary}; }
  `,
  codeContainer: css`
    overflow: hidden;
    transition: height 0.25s ease;
    border-top: 1px solid ${token.colorBorder};
    background: ${token.colorBgLayout};
    &.collapsed { height: 0 !important; border-top: none; }
  `,
  codeTextarea: css`
    width: 100%;
    height: 100%;
    padding: 12px 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    background: ${token.colorBgLayout};
    color: ${token.colorText};
    border: none;
    outline: none;
    resize: none;
    line-height: 1.7;
    tab-size: 2;
  `,
  statusBar: css`
    height: 24px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 10px;
    color: ${token.colorTextDescription || token.colorTextSecondary};
    border-top: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    flex-shrink: 0;
    letter-spacing: 0.3px;
  `,
  statusDot: css`
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: ${token.colorTextDescription || token.colorTextSecondary};
    &.ok { background: #52c41a; }
    &.err { background: #ff4d4f; }
  `,
  copyCodeBtn: css`
    position: absolute;
    top: 6px;
    right: 6px;
    font-size: 10px;
    padding: 2px 7px;
    border-radius: 4px;
    border: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    color: ${token.colorTextSecondary};
    cursor: pointer;
    opacity: 0;
    transition: opacity 0.15s;
  `,
  useCodeBtn: css`
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-top: 6px;
    font-size: 11px;
    padding: 4px 10px;
    border-radius: 6px;
    border: none;
    background: linear-gradient(135deg, ${token.colorPrimary}, ${token.colorPrimaryBg || token.colorPrimary});
    color: #fff;
    cursor: pointer;
    transition: all 0.2s;
    font-weight: 500;
    &:hover { transform: translateY(-1px); box-shadow: 0 3px 10px rgba(0,188,212,0.4); }
  `,
}));
