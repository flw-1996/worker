import { useEffect, useRef, useCallback, memo, forwardRef, useImperativeHandle } from "react";
import { Terminal } from "@xterm/xterm";
import { FitAddon } from "@xterm/addon-fit";
import { SerializeAddon } from "@xterm/addon-serialize";
import "@xterm/xterm/css/xterm.css";

function _getWsUrl() {
  const eid = (JSON.parse(localStorage.getItem("userInfo") || "{}")).eid || "";
  const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
  return `${proto}//${window.location.host}/solu/terminal/ws?eid=${encodeURIComponent(eid)}`;
}

const KEYWORD_RULES = [
  { re: /\b(\d{1,3}\.){3}\d{1,3}\b/g, color: '\x1b[33m' },
  { re: /\b(error|fail|failed|fatal|refused|denied|timeout|unreachable)\b/gi, color: '\x1b[31m' },
  { re: /\b(locked|disabled|blocked|inactive|stopped|down|offline)\b/gi, color: '\x1b[31m' },
  { re: /\b(deactivated|out_of_service)\b/gi, color: '\x1b[91m' },
  { re: /\b(warn|warning|deprecated)\b/gi, color: '\x1b[33m' },
  { re: /\b(success|succeeded|ok|done|connected|complete|completed|enabled|active|online|up|unlocked|activated)\b/gi, color: '\x1b[32m' },
  { re: /\b(normal|in_service|not_barred)\b/gi, color: '\x1b[92m' },
  { re: /\b(info|notice|debug)\b/gi, color: '\x1b[36m' },
];
const RESET = '\x1b[0m';

function colorizeOutput(text) {
  return text.replace(/(\r?\n|[^\r\n]+)/g, (seg) => {
    if (seg === '\n' || seg === '\r\n') return seg;
    if (/\x1b\[/.test(seg)) return seg;
    return KEYWORD_RULES.reduce((t, { re, color }) => t.replace(re, (m) => `${color}${m}${RESET}`), seg);
  });
}

const safeSetItem = (key, value) => {
  if (!value || value.length > 500000) return;
  try { localStorage.setItem(key, value); } catch { /* quota exceeded */ }
};

// 模块级全局引用，供页面跳转前同步保存
export const _xtermGlobal = {
  sessions: [],
  serializeAddonMap: {},
};

export function saveXtermStateBeforeLeave() {
  if (_xtermGlobal.sessions.length > 0) {
    localStorage.setItem('xterm_restore_sessions', JSON.stringify(_xtermGlobal.sessions));
  }
  Object.entries(_xtermGlobal.serializeAddonMap).forEach(([connId, addon]) => {
    try { safeSetItem(`xterm_content_${connId}`, addon.serialize()); } catch { /* ignore */ }
  });
}

const TerminalPane = memo(forwardRef(function TerminalPane({ conn, visible, onStatusChange, styles, chatOpen, chatWidth, fontSize, scrollback }, ref) {
  const termRef = useRef(null);
  const wsRef = useRef(null);
  const fitAddonRef = useRef(null);
  const termObjRef = useRef(null);
  const dataDisposeRef = useRef(null);
  const serializeAddonRef = useRef(null);
  const logWriterRef = useRef(null);
  const suppressResizeRef = useRef(false);

  const fitColsOnly = useCallback(() => {
    const term = termObjRef.current;
    const el = termRef.current;
    if (!term || !el) return;
    const parent = el.parentElement;
    if (!parent || parent.clientWidth === 0 || parent.clientHeight === 0) return;
    const core = term._core;
    const cellW = core._renderService.dimensions.css.cell.width;
    const cellH = core._renderService.dimensions.css.cell.height;
    if (!cellW || !cellH) return;
    const cols = Math.max(2, Math.floor(parent.clientWidth / cellW));
    const rows = Math.max(1, Math.floor(parent.clientHeight / cellH));
    if (cols !== term.cols || rows !== term.rows) {
      term.resize(cols, rows);
      if (wsRef.current?.readyState === WebSocket.OPEN)
        wsRef.current.send(JSON.stringify({ type: 'resize', cols, rows }));
    }
  }, []);

  useEffect(() => {
    // Suppress ResizeObserver during chat panel animation, fit once after it ends
    suppressResizeRef.current = true;
    const t = setTimeout(() => {
      suppressResizeRef.current = false;
      fitColsOnly();
    }, 400);
    return () => clearTimeout(t);
  }, [chatOpen, chatWidth, fitColsOnly]);

  useEffect(() => {
    if (termObjRef.current && fitAddonRef.current) {
      termObjRef.current.options.fontSize = fontSize;
      setTimeout(() => fitColsOnly(), 50);
    }
  }, [fontSize, fitColsOnly]);

  useEffect(() => {
    if (termObjRef.current) termObjRef.current.options.scrollback = scrollback;
  }, [scrollback]);

  useEffect(() => {
    if (visible && fitAddonRef.current) setTimeout(() => { fitColsOnly(); termObjRef.current?.focus(); }, 150);
  }, [visible, fitColsOnly]);

  const connectWs = useCallback(() => {
    const term = termObjRef.current;
    const fitAddon = fitAddonRef.current;
    if (!term) return;

    if (wsRef.current) wsRef.current.close();
    if (dataDisposeRef.current) { dataDisposeRef.current.dispose(); dataDisposeRef.current = null; }

    const ws = new WebSocket(_getWsUrl());
    wsRef.current = ws;

    dataDisposeRef.current = term.onData((data) => {
      if (ws.readyState === WebSocket.OPEN) ws.send(data);
    });

    ws.onopen = () => {
      ws.send(JSON.stringify({
        protocol: conn.protocol || "ssh",
        host: conn.host, port: conn.port || 22,
        username: conn.protocol === 'telnet' ? (conn.telnet_username || '') : conn.username,
        password: conn.protocol === 'telnet' ? (conn.telnet_password || '') : (conn.password || ""),
        private_key: conn.private_key || "",
      }));
      fitAddon.fit();
      ws.send(JSON.stringify({ type: "resize", cols: term.cols, rows: term.rows }));
    };
    const postCmds = (conn.post_commands || '').split('\n').map(l => l.trim()).filter(Boolean);
    let postSent = false;
    const PROMPT_RE = /([\$#>%]\s*$|password[:\s]*$|username[:\s]*$|please enter[^:]*:[\s]*$|yes\/no|continue connecting)/i;
    const stripEsc = s => s.replace(/\x1b\[[?!]?[\d;]*[a-zA-Z]/g, '').replace(/\x1b\][^\x07]*\x07/g, '');
    const sendPostCmdsSequentially = (cmds, ws) => {
      if (!cmds.length) return;
      const [first, ...rest] = cmds;
      if (first.startsWith('expect:')) {
        const [patternPart, response] = first.slice(7).split('|');
        const pattern = patternPart.trim();
        const reply = (response || '').trim();
        let buf = '';
        const onMsg = (e) => {
          buf += stripEsc(e.data);
          if (buf.includes(pattern)) {
            ws.removeEventListener('message', onMsg);
            ws.send(reply + '\r');
            buf = '';
            sendPostCmdsSequentially(rest, ws);
          }
        };
        ws.addEventListener('message', onMsg);
      } else {
        ws.send(first + '\r');
        if (!rest.length) return;
        let buf = '';
        const onMsg = (e) => {
          buf += stripEsc(e.data);
          if (PROMPT_RE.test(buf.trimEnd())) {
            ws.removeEventListener('message', onMsg);
            buf = '';
            sendPostCmdsSequentially(rest, ws);
          }
        };
        ws.addEventListener('message', onMsg);
      }
    };
    ws.onmessage = (e) => {
      if (e.data.includes("[Disconnected]")) { onStatusChange(conn.sessionId, false); term.write(e.data); return; }
      term.write(colorizeOutput(e.data));
      if (logWriterRef.current) {
        const plain = e.data
          .replace(/\x1b\[[?!]?[\d;]*[a-zA-Z]/g, '')
          .replace(/\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)/g, '')
          .replace(/\x1b[()][AB012]/g, '')
          .replace(/\x1b[^\[\]()]/g, '')
          .replace(/[\x00-\x08\x0e-\x1f\x7f]/g, '')
          .replace(/\r\n/g, '\n').replace(/\r/g, '\n');
        logWriterRef.current.write(plain).catch(() => {});
      }
      if (e.data.includes("[Connected]")) {
        onStatusChange(conn.sessionId, true);
        if (!postSent && postCmds.length > 0) {
          postSent = true;
          setTimeout(() => sendPostCmdsSequentially(postCmds, ws), 800);
        }
      }
      if (serializeAddonRef.current) {
        const now = Date.now();
        if (!ws._lastSave || now - ws._lastSave > 5000) {
          ws._lastSave = now;
          try { safeSetItem(`xterm_content_${conn.sessionId}`, serializeAddonRef.current.serialize()); } catch { /* ignore */ }
        }
      }
    };
    ws.onclose = (ev) => {
      if (ev.code === 4403) {
        term.writeln("\r\n\x1b[31m⛔ Permission denied: your account does not have access to Xterm.\x1b[0m");
      }
      onStatusChange(conn.sessionId, false);
      try { safeSetItem(`xterm_content_${conn.sessionId}`, serializeAddonRef.current?.serialize()); } catch { /* ignore */ }
    };
    ws.onerror = () => term.writeln("\r\n\x1b[31m[WebSocket Error]\x1b[0m");
  }, [conn, onStatusChange]);

  useImperativeHandle(ref, () => ({
    suppressResize: (val) => { suppressResizeRef.current = val; },
    disconnect: () => { if (wsRef.current) wsRef.current.close(); },
    reconnect: () => { termObjRef.current?.writeln("\r\n\x1b[33m[Reconnecting...]\x1b[0m"); connectWs(); },
    clear: () => { termObjRef.current?.clear(); },
    startLog: async () => {
      if (logWriterRef.current) { try { await logWriterRef.current.close(); } catch {} logWriterRef.current = null; return false; }
      try {
        const label = (conn.label || conn.host).replace(/[^a-zA-Z0-9_.-]/g, '_');
        const now = new Date(); const pad = n => String(n).padStart(2,'0');
        const date = `${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())}_${pad(now.getHours())}-${pad(now.getMinutes())}-${pad(now.getSeconds())}`;
        const file = await window.showSaveFilePicker({
          suggestedName: `${label}_${date}.log`,
          types: [{ description: 'Log file', accept: { 'text/plain': ['.log', '.txt'] } }],
        });
        logWriterRef.current = await file.createWritable({ keepExistingData: true });
        const existing = await (await file.getFile()).size;
        await logWriterRef.current.seek(existing);
        return true;
      } catch { return false; }
    },
    isLogging: () => !!logWriterRef.current,
    sendText: (text) => {
      const ws = wsRef.current;
      if (ws?.readyState === WebSocket.OPEN) ws.send(text);
    },
    sendTextAndCapture: (text, onOutput, raw = false) => {
      const ws = wsRef.current;
      if (!ws || ws.readyState !== WebSocket.OPEN) return;
      let captured = '';
      const sentinel = `__DONE_${Date.now()}__`;
      const stripAnsi = (s) => s.replace(/\x1b\[[\d;]*[a-zA-Z]/g, '').replace(/\r/g, '');
      const sentinelLineRe = new RegExp(`^${sentinel}$`, 'm');
      const finish = () => {
        ws.removeEventListener('message', onMsg);
        const plain = stripAnsi(captured);
        const match = sentinelLineRe.exec(plain);
        onOutput(match ? plain.slice(0, match.index).trim() : plain.trim());
      };
      const onMsg = (e) => {
        captured += e.data;
        if (sentinelLineRe.test(stripAnsi(captured))) finish();
      };
      ws.addEventListener('message', onMsg);
      const lines = text.split('\n').map(l => l.trim()).filter(l => {
        if (!l) return false;
        if (raw) return true;
        return !l.startsWith('#') && !/[\u4e00-\u9fff]/.test(l);
      });
      lines.forEach(line => ws.send(line + '\r'));
      ws.send(`print ${sentinel}\r`);
    },
  }), [connectWs]);

  useEffect(() => {
    const term = new Terminal({
      cursorBlink: true,
      cursorStyle: "bar",
      fontSize,
      fontFamily: "Menlo, Monaco, 'Courier New', monospace",
      theme: { background: "#0d1117", scrollbarSliderBackground: "transparent", scrollbarSliderHoverBackground: "transparent", scrollbarSliderActiveBackground: "transparent" },
      scrollback,
      copyOnSelect: true,
      overviewRulerWidth: 0,
    });
    const fitAddon = new FitAddon();
    const serializeAddon = new SerializeAddon();
    term.loadAddon(fitAddon);
    term.loadAddon(serializeAddon);
    term.open(termRef.current);
    fitAddonRef.current = fitAddon;
    termObjRef.current = term;
    serializeAddonRef.current = serializeAddon;
    setTimeout(() => fitAddon.fit(), 50);

    term.onSelectionChange(() => {
      const sel = term.getSelection();
      if (sel) navigator.clipboard.writeText(sel).catch(() => {});
    });

    _xtermGlobal.serializeAddonMap[conn.sessionId] = serializeAddon;

    const savedContent = localStorage.getItem(`xterm_content_${conn.sessionId}`);
    if (savedContent) {
      term.write(savedContent);
      term.writeln('\r\n\x1b[33m[Session restored - reconnecting...]\x1b[0m');
    }

    connectWs();

    const canvas = termRef.current;
    const onContextMenu = (e) => {
      e.preventDefault();
      const sel = term.getSelection();
      if (sel) { term.paste(sel); return; }
      navigator.clipboard.readText().then(text => { if (text) term.paste(text); }).catch(() => {});
    };
    canvas.addEventListener('contextmenu', onContextMenu);
    const keepalive = setInterval(() => {
      if (wsRef.current?.readyState === WebSocket.OPEN)
        wsRef.current.send(JSON.stringify({ type: 'ping' }));
    }, 30000);
    const onResize = () => { if (!suppressResizeRef.current) fitColsOnly(); };
    window.addEventListener("resize", onResize);
    const ro = new ResizeObserver(() => { if (!suppressResizeRef.current) fitColsOnly(); });
    ro.observe(termRef.current);

    return () => {
      ro.disconnect();
      window.removeEventListener("resize", onResize);
      clearInterval(keepalive);
      canvas.removeEventListener('contextmenu', onContextMenu);
      if (dataDisposeRef.current) dataDisposeRef.current.dispose();
      wsRef.current?.close();
      term.dispose();
      delete _xtermGlobal.serializeAddonMap[conn.sessionId];
    };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return <div ref={termRef} className={styles.terminalCanvas} style={{ width: '100%' }} />;
}));

export default TerminalPane;
