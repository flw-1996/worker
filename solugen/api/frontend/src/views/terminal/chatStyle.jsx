import { createStyles } from "antd-style";

export const MOSHELL_COLORS = {
  danger:   '#d7191c',  // confb+/-, gs+/-, unset
  read:     '#00b300',  // bl, deb
  create:   '#f17c28',  // crn, cr
  query:    '#0077b6',  // set, get, pr, st, lt, acc, mo, cv, al, mMimo
  variable: '#039eb6',  // $var
  func:     '#b83682',  // func, endfunc
  control:  '#d45f00',  // if, for, fi, done
  comment:  '#6c757d',  // # comments
};

export const useChatStyles = createStyles(({ token, css }) => ({
  chatPanel: css`
    display: flex;
    flex-direction: column;
    flex-shrink: 0;
    overflow: hidden;
    transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.35s ease;
    &.chat-open {
      width: 650px;
      opacity: 1;
      pointer-events: all;
    }
    &.chat-closed {
      width: 0;
      opacity: 0;
      pointer-events: none;
    }
  `,

  chatBody: css`
    flex: 1;
    display: flex;
    flex-direction: column;
    background: ${token.xtermAiChatBgColor};
    border: 1px solid ${token.colorBorder};
    border-radius: 0;
    padding: 0;
    min-width: 0;
    min-height: 0;
    position: relative;
    overflow: hidden;
    margin: 0;
    box-shadow: none;
  `,

  agentBarCorner: css`
    position: absolute;
    top: 0;
    right: 0;
    z-index: 10;
    padding: 3px 6px;
    transition: opacity 0.2s;
    &.agent-bar-corner-hidden { opacity: 0; pointer-events: none; }
    .ant-select-selector { background: transparent !important; }
  `,

  agentBarTrigger: css`
    position: absolute;
    top: 0;
    right: 0;
    width: 20px;
    height: 20px;
    z-index: 10;
    cursor: default;
  `,

  chatMessages: css`
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 5px 5px 0;
    margin-bottom: 8px;
    min-height: 0;
    scrollbar-width: thin;
    scrollbar-color: #555 transparent;
    &::-webkit-scrollbar { width: 4px; }
    &::-webkit-scrollbar-thumb { background: #555; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,

  chatMsgUser: css`
    align-self: flex-end;
    background: ${token.chatMsgUserBg};
    border-left: 3px solid ${token.colorBorderSecondary};
    color: ${token.chatMsgUserColor};
    padding: 6px 10px;
    border-radius: 10px 10px 2px 10px;
    font-size: 12px;
    max-width: 90%;
    word-break: break-word;
    white-space: pre-wrap;
  `,

  chatMsgAi: css`
    align-self: flex-start;
    width: 100%;
    background: ${token.colorBgContainer};
    color: ${token.colorText};
    padding: 6px 10px;
    border-radius: 10px 10px 10px 2px;
    font-size: 12px;
    max-width: 90%;
    word-break: break-word;
    p { margin: 0 0 4px; white-space: pre-wrap; }

    h1, h2, h3, h4, h5, h6 {
      font-family: ${token.fontFamily};
      color: ${token.colorText};
      margin: 6px 0 2px;
      font-weight: 600;
    }
    h1 { font-size: 17px; color: #79c0ff; }
    h2 { font-size: 16px; color: #39c5cf; }
    h3 { font-size: 15px; font-weight: 550; color: #e3b341; }
    h4 { font-size: 14px; font-weight: 550; color: #ffb86c; }
    h5 { font-size: 13px; font-weight: 500; color: #d2a8ff; }
    h6 { font-size: 12px; font-weight: 500; color: #8b949e; }

    ul, ol { padding-left: 18px; margin: 2px 0; }
    li { margin: 1px 0; }

    .wf-banner {
      display: block;
      margin: 8px 0 4px;
      padding: 5px 12px;
      border-radius: 4px;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.03em;
    }
    .wf-analysis  { background: #2a1e0a; border-left: 4px solid #f0883e; color: #ffb86c; }
    .wf-check     { background: #1a2a1a; border-left: 4px solid #3fb950; color: #7de07d; }
    .wf-configure { background: #2a2a1a; border-left: 4px solid #e3b341; color: #e8cc80; }
    .wf-verify    { background: #1a2a2a; border-left: 4px solid #39c5cf; color: #70d8e0; }
    .wf-fix       { background: #3a1a1a; border-left: 4px solid #f85149; color: #f0a0a0; }
    .wf-input     { background: #2a1a3a; border-left: 4px solid #b083f0; color: #d0b0f8; }
    .wf-autorun   { background: #0d1f2d; border-left: 4px solid #58a6ff; color: #79c0ff; animation: wf-pulse 1s ease-in-out infinite; }
    @keyframes wf-pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.6; }
    }

    table {
      border-collapse: collapse;
      width: auto;
      margin: 6px 0;
      font-size: 11px;
      color: ${token.tableTextColor};
    }
    table th, table td {
      border: 1px solid ${token.tableBorderColor};
      padding: 4px 8px;
      text-align: left;
    }
    table thead th {
      background: ${token.tableHeaderBg};
      color: ${token.tableHeaderColor};
      font-family: ${token.tableHeaderFontFamily};
      font-weight: 700;
      font-size: 11.5px;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }
    table tbody tr:nth-child(odd) td { background: ${token.tableRowOddBg}; }
    table tbody tr:nth-child(even) td { background: ${token.tableRowEvenBg}; }

    details.xterm-template-block {
      border-color: #5a4a00;
      opacity: 0.75;
      summary { list-style: none; cursor: pointer; }
      summary::-webkit-details-marker { display: none; }
      &[open] summary { border-bottom: 1px solid #5a4a00; }
      pre { display: none; }
      &[open] pre { display: block; }
      .xterm-code-actions { display: none; }
      &[open] .xterm-code-actions { display: flex; }
    }
    .xterm-template-header {
      background: #2a2000 !important;
      border-bottom-color: #5a4a00 !important;
    }
    .xterm-template-header .xterm-code-lang {
      color: #a08030 !important;
      font-style: italic;
    }
    .xterm-code-block {
      margin: 6px 0;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid ${token.colorBorder};
      font-size: 11px;
    }
    .xterm-code-block[data-step="CHECK"] { border-color: ${token.colorInfoBorder}; }
    .xterm-code-block[data-step="CONFIGURE"] { border-color: ${token.colorWarningBorder}; }
    .xterm-code-block[data-step="VERIFY"] { border-color: ${token.colorSuccessBorder}; }
    .xterm-code-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: ${token.colorFillQuaternary};
      padding: 3px 10px;
      border-bottom: 1px solid ${token.colorBorder};
    }
    .xterm-code-block[data-step="CHECK"] .xterm-code-header { background: ${token.colorInfoBg}; border-bottom-color: ${token.colorInfoBorder}; }
    .xterm-code-block[data-step="CONFIGURE"] .xterm-code-header { background: ${token.colorWarningBg}; border-bottom-color: ${token.colorWarningBorder}; }
    .xterm-code-block[data-step="VERIFY"] .xterm-code-header { background: ${token.colorSuccessBg}; border-bottom-color: ${token.colorSuccessBorder}; }
    .xterm-code-lang {
      color: ${token.colorTextSecondary};
      font-size: 11px;
      font-family: monospace;
    }
    .xterm-code-actions {
      display: flex;
      gap: 6px;
      align-items: center;
    }
    .xterm-code-run {
      background: none;
      border: 1px solid #238636;
      color: #3fb950;
      font-size: 10px;
      padding: 1px 8px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #238636; color: #fff; }
    }
    .xterm-code-edit {
      background: none;
      border: 1px solid #e26ce4;
      color: #e26ce4;
      font-size: 10px;
      padding: 1px 6px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #e26ce4; color: #fff; }
    }
    .xterm-code-copy {
      background: none;
      border: 1px solid #a089fa;
      color: #a089fa;
      font-size: 10px;
      padding: 1px 6px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #a089fa; color: #fff; }
    }
    .xterm-code-textarea {
      display: block;
      width: 100%;
      margin: 0;
      padding: 8px 10px;
      background: ${token.colorBgElevated};
      color: ${token.colorText};
      font-family: 'Menlo', 'Monaco', 'Courier New', monospace;
      font-size: 11px;
      line-height: 1.5;
      border: none;
      outline: none;
      resize: vertical;
      min-height: 60px;
      box-sizing: border-box;
      white-space: pre;
      overflow: auto;
    }
    pre {
      margin: 0;
      padding: 8px 10px;
      background: ${token.colorBgElevated};
      overflow-x: auto;
      white-space: pre;
    }
    code {
      font-family: 'Menlo', 'Monaco', 'Courier New', monospace;
      font-size: 11px;
      color: ${token.colorText};
      white-space: pre;
    }
  `,

  chatInput: css`
    flex-shrink: 0;
    padding: 0 5px 5px;
    position: relative;
    &:hover .agent-bar-hidden {
      opacity: 1 !important;
      max-height: 40px !important;
      margin-bottom: 4px !important;
      pointer-events: all !important;
    }
  `,

  agentBar: css`
    display: flex;
    justify-content: center;
    margin-bottom: 4px;
    transition: opacity 0.2s, max-height 0.2s;
    &.agent-bar-hidden {
      opacity: 0;
      max-height: 0;
      overflow: hidden;
      margin-bottom: 0;
      pointer-events: none;
    }
    .ant-select-selector { background: transparent !important; }
  `,

  agentSelector: css`
    display: flex;
    justify-content: flex-end;
    margin-bottom: 4px;
  `,

  agentSelectorFloat: css`
    position: absolute;
    bottom: 100%;
    right: 0;
    margin-bottom: 2px;
    z-index: 20;
    padding: 8px;
    opacity: 0;
    transition: opacity 0.2s;
    &:hover { opacity: 1; }
  `,

  chatHeader: css`
    flex-shrink: 0;
    display: flex;
    align-items: center;
    padding: 4px 8px;
    background: ${token.colorBgContainer};
    gap: 8px;
    z-index: 5;
    .ant-select-selector { background: transparent !important; border-color: transparent !important; }
  `,

  cliTermContainer: css`
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    overflow: hidden;
    background: #0d1117;
    z-index: 1;
  `,

  inputWrapper: css`
    position: relative;
  `,

  inputTextarea: css`
    border-radius: 6px;
    resize: none;
    padding-right: 36px;
  `,

  sendBtnWrapper: css`
    position: absolute;
    right: 6px;
    bottom: 6px;
  `,

  sendBtn: css`
    padding: 0 4px;
  `,

  chatThinking: css`
    align-self: flex-start;
    display: flex;
    align-items: center;
    gap: 6px;
    background: ${token.colorBgContainer};
    border: 1px solid ${token.colorBorder};
    border-radius: 10px 10px 10px 2px;
    padding: 8px 12px;
    font-size: 12px;
    color: ${token.colorTextSecondary};

    .dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: ${token.colorPrimary};
      animation: blink 1.2s infinite ease-in-out;
    }
    .dot:nth-child(2) { animation-delay: 0.2s; }
    .dot:nth-child(3) { animation-delay: 0.4s; }

    @keyframes blink {
      0%, 80%, 100% { opacity: 0.2; transform: scale(0.8); }
      40% { opacity: 1; transform: scale(1.2); }
    }
  `,

  chatResizeHandle: css`
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 6px;
    cursor: ew-resize;
    z-index: 10;
    &:hover { background: ${token.colorPrimary}55; }
    &:active { background: ${token.colorPrimary}99; }
  `,
}));
