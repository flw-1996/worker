import { useEffect, useRef, useState, useCallback } from "react";
import { createGlobalStyle } from "antd-style";
import { Button, Dropdown, theme as antdTheme } from "antd";
import {
  PlusOutlined, ArrowLeftOutlined,
  DisconnectOutlined, ReloadOutlined, DeleteOutlined, CloseOutlined,
  SwapOutlined, FullscreenOutlined, FullscreenExitOutlined,
} from "@ant-design/icons";
import { useStyles } from "./style.jsx";
import { lstAgents, lstAgentsDesign } from "@/servers/api/bai";
import { getStorage } from "@/utils/storage";
import ChatPanel from "./chatIndex.jsx";
import TerminalPane, { _xtermGlobal, saveXtermStateBeforeLeave } from "./TerminalPane.jsx";
import ConnectionList, { loadConnections, saveConnections } from "./ConnectionList.jsx";

const GlobalXtermStyle = createGlobalStyle`
  .xterm .scrollbar.vertical { width: 4px !important; }
  .xterm .scrollbar.vertical .slider { width: 4px !important; background: #555 !important; border-radius: 2px; }
  .xterm-viewport::-webkit-scrollbar { width: 0 !important; }
  .xterm-viewport { scrollbar-width: none; }
`;

const SESSION_RESTORE_KEY = "xterm_restore_sessions";
const userInfoStr = getStorage("userInfo");
const userInfo = userInfoStr ? JSON.parse(userInfoStr) : {};

export { saveXtermStateBeforeLeave };

export default function TerminalPage({ visible: pageVisible }) {
  const [connections, setConnections] = useState(loadConnections);
  const [sessions, setSessions_] = useState([]);
  const [activeSessionId, setActiveSessionId] = useState(null);
  const paneRefs = useRef({});
  const [showList, setShowList] = useState(true);
  const restoredRef = useRef(false);
  const sessionsRef = useRef([]);

  const doRestore = useCallback(() => {
    const saved = localStorage.getItem(SESSION_RESTORE_KEY);
    if (!saved) return;
    try {
      const parsed = JSON.parse(saved);
      if (parsed.length > 0) {
        restoredRef.current = true;
        _xtermGlobal.sessions = parsed;
        sessionsRef.current = parsed;
        setSessions_([]);
        queueMicrotask(() => {
          setSessions_(parsed);
          setActiveSessionId(parsed[parsed.length - 1].sessionId);
          setShowList(false);
          triggerTerminalAnim();
        });
      }
    } catch { /* ignore */ }
  }, []);

  useEffect(() => {
    doRestore();
    const onRestore = () => { restoredRef.current = false; doRestore(); };
    window.addEventListener('xterm-restore', onRestore);
    return () => window.removeEventListener('xterm-restore', onRestore);
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const { styles } = useStyles();
  const { token } = antdTheme.useToken();
  const [agents, setAgents] = useState([]);
  const [chatOpenSessions, setChatOpenSessions] = useState(new Set());
  const [chatMode, setChatMode] = useState('web');
  const [autoRunAll, setAutoRunAll] = useState(false);
  const [chatWidth, setChatWidth] = useState(650);
  const handleWidthChange = useCallback((action, val) => {
    if (action === 'suppress') {
      paneRefs.current[activeSessionId]?.suppressResize(val);
    } else {
      setChatWidth(action);
    }
  }, [activeSessionId]);
  const [fontSize, setFontSize] = useState(13);
  const [scrollback, setScrollback] = useState(50000);
  const [loggingSessions, setLoggingSessions] = useState(new Set());
  const [fullscreen, setFullscreen] = useState(true);
  const [openDropdown, setOpenDropdown] = useState(null);

  const chatOpen = chatOpenSessions.has(activeSessionId);
  const toggleChat = () => {
    setChatOpenSessions((prev) => {
      const next = new Set(prev);
      next.has(activeSessionId) ? next.delete(activeSessionId) : next.add(activeSessionId);
      return next;
    });
  };

  const setSessions = useCallback((updater) => {
    setSessions_((prev) => {
      const next = typeof updater === 'function' ? updater(prev) : updater;
      sessionsRef.current = next;
      _xtermGlobal.sessions = next;
      if (next.length > 0) {
        localStorage.setItem(SESSION_RESTORE_KEY, JSON.stringify(next));
      } else {
        localStorage.removeItem(SESSION_RESTORE_KEY);
      }
      return next;
    });
  }, []);

  useEffect(() => {
    window.__saveXtermStateBeforeLeave = saveXtermStateBeforeLeave;
    return () => { window.__saveXtermStateBeforeLeave = null; };
  }, []);

  useEffect(() => {
    const fn = userInfo?.solu_group === "Solu-Group1" ? lstAgents : lstAgentsDesign;
    fn().then((res) => { if (res.code === 200) setAgents(res.data); });
  }, []);

  const pendingAnimRef = useRef(false);
  const [terminalVisible, setTerminalVisible] = useState(false);
  const [animTick, setAnimTick] = useState(0);

  useEffect(() => {
    if (pendingAnimRef.current && !showList && sessions.length > 0) {
      pendingAnimRef.current = false;
      requestAnimationFrame(() => requestAnimationFrame(() => setTerminalVisible(true)));
    }
  }, [showList, sessions.length, animTick]);

  useEffect(() => {
    if (pageVisible && !showList && sessions.length > 0) {
      triggerTerminalAnim();
    } else if (!pageVisible) {
      setTerminalVisible(false);
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [pageVisible]);

  const triggerTerminalAnim = () => {
    setTerminalVisible(false);
    pendingAnimRef.current = true;
    setAnimTick(t => t + 1);
  };

  const handleConnect = (conn) => {
    const sessionId = `${conn.id}_${Date.now()}`;
    setSessions((prev) => [...prev, { sessionId, conn: { ...conn, sessionId }, connected: false }]);
    setActiveSessionId(sessionId);
    setShowList(false);
    triggerTerminalAnim();
  };

  const handleCloseSession = (sessionId) => {
    localStorage.removeItem(`xterm_content_${sessionId}`);
    setSessions((prev) => {
      const remaining = prev.filter((s) => s.sessionId !== sessionId);
      if (activeSessionId === sessionId) {
        if (remaining.length > 0) setActiveSessionId(remaining[remaining.length - 1].sessionId);
        else { setActiveSessionId(null); setShowList(true); }
      }
      return remaining;
    });
  };

  const handleStatusChange = useCallback((sessionId, connected) => {
    setSessions((prev) => prev.map((s) => s.sessionId === sessionId ? { ...s, connected } : s));
  }, []);

  const handleSendToTerminal = useCallback((text, onOutput, raw = false) => {
    let toSend = text;
    const codeBlocks = [...text.matchAll(/```[\w]*\n?([\s\S]*?)```/g)].map(m => m[1].trim());
    if (codeBlocks.length > 0) {
      toSend = codeBlocks.join("\n");
    } else if (!raw) {
      toSend = text.replace(/[*`>~]/g, "").trim();
    }
    const activeRef = paneRefs.current[activeSessionId];
    if (!activeRef) return;
    if (onOutput) {
      activeRef.sendTextAndCapture(toSend, onOutput, raw);
    } else {
      toSend.split("\n").forEach(line => activeRef.sendText(line + "\r"));
    }
  }, [activeSessionId]);

  const [permissionAllowed, setPermissionAllowed] = useState(null);
  const permCheckedEidRef = useRef(null);

  useEffect(() => {
    if (pageVisible === false) return;
    // re-read from storage each time to avoid stale module-level userInfo
    let eid = userInfo.eid || "";
    if (!eid) {
      try { eid = JSON.parse(getStorage("userInfo") || "{}").eid || ""; } catch { /* ignore */ }
    }
    if (!eid) { return; } // don't check yet — wait until eid is available
    if (permCheckedEidRef.current === eid && permissionAllowed === true) return; // already granted

    let cancelled = false;
    const doCheck = (retries = 2) => {
      fetch(`/solu/terminal/check-permission?eid=${encodeURIComponent(eid)}`)
        .then(r => r.json())
        .then(d => {
          if (cancelled) return;
          permCheckedEidRef.current = eid;
          setPermissionAllowed(d.allowed);
        })
        .catch(() => {
          if (cancelled) return;
          if (retries > 0) setTimeout(() => doCheck(retries - 1), 1000);
          else setPermissionAllowed(false);
        });
    };
    doCheck();
    return () => { cancelled = true; };
  }, [pageVisible, permissionAllowed]);

  if (permissionAllowed === null) {
    return <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', color: '#8b949e', fontSize: 16 }}>Checking permission...</div>;
  }
  if (!permissionAllowed) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', flexDirection: 'column', gap: 16, paddingBottom: '20vh' }}>
        <span style={{ color: '#f85149', fontSize: 18, fontWeight: 500 }}>⛔ Permission Denied</span>
        <span style={{ color: '#8b949e', fontSize: 14 }}>Your account does not have access to Xterm. Please contact admin to request access.</span>
      </div>
    );
  }

  return (
    <div style={{ height: "100%", width: "100%", display: "flex", flexDirection: "column",
      ...(fullscreen && !showList ? { position: 'fixed', inset: 0, zIndex: 1000, background: '#0d1117' } : {}) }}>
      <GlobalXtermStyle />

      {/* 连接列表页 */}
      <div style={{ display: showList || sessions.length === 0 ? "block" : "none", height: "100%" }}>
        <ConnectionList
          connections={connections}
          setConnections={setConnections}
          sessions={sessions}
          onConnect={handleConnect}
          onBackToTerminals={() => { setShowList(false); triggerTerminalAnim(); }}
        />
      </div>

      {/* 终端视图 */}
      <div style={{
        display: "flex",
        flexDirection: "column", flex: 1, minHeight: 0, width: "100%",
        opacity: terminalVisible ? 1 : 0,
        transform: terminalVisible ? 'translateY(0)' : 'translateY(24px)',
        transition: terminalVisible ? 'opacity 0.5s ease-out, transform 0.5s ease-out' : 'none',
        pointerEvents: terminalVisible ? 'auto' : 'none',
        ...((showList || sessions.length === 0) && !terminalVisible ? { position: 'absolute', visibility: 'hidden' } : {}),
      }}>
        <div className={styles.tabBar}>
          <Button size="small" type="text" icon={<ArrowLeftOutlined />}
            style={{ margin: "4px 6px", color: "#888", flexShrink: 0 }}
            onClick={() => { setTerminalVisible(false); setShowList(true); }}
          />
          {sessions.map((s) => (
            <Dropdown
              key={s.sessionId}
              trigger={["contextMenu"]}
              open={openDropdown === s.sessionId}
              onOpenChange={(v) => setOpenDropdown(v ? s.sessionId : null)}
              popupRender={() => (
                <div style={{ background: token.colorBgElevated, border: `1px solid ${token.colorBorder}`, borderRadius: 6, minWidth: 160, padding: '4px 0' }}>
                  {[
                    { key: 'disconnect', icon: <DisconnectOutlined />, label: 'Disconnect' },
                    { key: 'reconnect',  icon: <ReloadOutlined />,     label: 'Reconnect'  },
                    { key: 'clear',      icon: <DeleteOutlined />,     label: 'Clear'      },
                  ].map(item => (
                    <div key={item.key} style={{ display: 'flex', alignItems: 'center', gap: 8, padding: '5px 12px', cursor: 'pointer', color: token.colorText, fontSize: 13 }}
                      onMouseEnter={e => e.currentTarget.style.background = token.colorFillSecondary}
                      onMouseLeave={e => e.currentTarget.style.background = 'transparent'}
                      onClick={() => {
                        setOpenDropdown(null);
                        if (item.key === 'disconnect') paneRefs.current[s.sessionId]?.disconnect();
                        else if (item.key === 'reconnect') { paneRefs.current[s.sessionId]?.reconnect(); setChatOpenSessions(prev => { const n = new Set(prev); n.delete(s.sessionId); return n; }); }
                        else if (item.key === 'clear') { paneRefs.current[s.sessionId]?.clear(); localStorage.removeItem(`xterm_content_${s.sessionId}`); }
                      }}>{item.icon} {item.label}</div>
                  ))}
                  <div style={{ borderTop: `1px solid ${token.colorBorder}`, margin: '4px 0' }} />
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6, padding: '5px 12px' }}>
                    <span style={{ color: token.colorTextSecondary, fontSize: 12, flex: 1 }}>Font Size</span>
                    <Button size="small" type="text" style={{ color: token.colorTextSecondary, padding: '0 4px' }} onClick={() => setFontSize(f => Math.max(8, f - 1))}>−</Button>
                    <span style={{ color: token.colorText, fontSize: 12, minWidth: 18, textAlign: 'center' }}>{fontSize}</span>
                    <Button size="small" type="text" style={{ color: token.colorTextSecondary, padding: '0 4px' }} onClick={() => setFontSize(f => Math.min(24, f + 1))}>+</Button>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6, padding: '5px 12px' }}>
                    <span style={{ color: token.colorTextSecondary, fontSize: 12, flex: 1 }}>Scrollback</span>
                    <Button size="small" type="text" style={{ color: token.colorTextSecondary, padding: '0 4px' }} onClick={() => setScrollback(v => Math.max(1000, v - 10000))}>−</Button>
                    <span style={{ color: token.colorText, fontSize: 12, minWidth: 40, textAlign: 'center' }}>{(scrollback/1000).toFixed(0)}k</span>
                    <Button size="small" type="text" style={{ color: token.colorTextSecondary, padding: '0 4px' }} onClick={() => setScrollback(v => Math.min(200000, v + 10000))}>+</Button>
                  </div>
                  <div style={{ borderTop: `1px solid ${token.colorBorder}`, margin: '4px 0' }} />
                  <div style={{ display: 'flex', alignItems: 'center', gap: 8, padding: '5px 12px', cursor: 'pointer', color: loggingSessions.has(s.sessionId) ? '#f85149' : '#3fb950', fontSize: 13 }}
                    onMouseEnter={e => e.currentTarget.style.background = token.colorFillSecondary}
                    onMouseLeave={e => e.currentTarget.style.background = 'transparent'}
                    onClick={async () => {
                      setOpenDropdown(null);
                      const ref = paneRefs.current[s.sessionId];
                      if (!ref) return;
                      const started = await ref.startLog();
                      setLoggingSessions(prev => { const n = new Set(prev); started ? n.add(s.sessionId) : n.delete(s.sessionId); return n; });
                    }}>
                    {loggingSessions.has(s.sessionId) ? <><span style={{color:'#f85149'}}>⏹</span> Stop Log</> : <><span style={{color:'#3fb950'}}>⏺</span> Log to File</>}
                  </div>
                  <div style={{ borderTop: `1px solid ${token.colorBorder}`, margin: '4px 0' }} />
                  <div style={{ display: 'flex', alignItems: 'center', gap: 8, padding: '5px 12px', cursor: 'pointer', color: '#f85149', fontSize: 13 }}
                    onMouseEnter={e => e.currentTarget.style.background = token.colorFillSecondary}
                    onMouseLeave={e => e.currentTarget.style.background = 'transparent'}
                    onClick={() => { setOpenDropdown(null); handleCloseSession(s.sessionId); }}>
                    <CloseOutlined /> Close
                  </div>
                </div>
              )}
            >
              <div
                className={`${styles.tabItem} ${activeSessionId === s.sessionId ? "active" : ""}`}
                onClick={() => setActiveSessionId(s.sessionId)}
              >
                <span style={{ color: s.connected ? "#3fb950" : "#f85149", fontSize: 10 }}>●</span>
                {s.conn.label || (s.conn.username ? `${s.conn.username}@` : "") + s.conn.host}
                <CloseOutlined
                  style={{ fontSize: 10, marginLeft: 6 }}
                  onClick={(e) => { e.stopPropagation(); handleCloseSession(s.sessionId); }}
                />
              </div>
            </Dropdown>
          ))}
          <Button size="small" type="text" icon={<PlusOutlined />}
            style={{ margin: "4px 6px", color: "#888", flexShrink: 0 }}
            onClick={() => setShowList(true)}
            title="Add new connection"
          />
          <div style={{ flex: 1 }} />
          <div className={styles.tabActions}>
            <Button
              size="small" type="text"
              icon={<i className="icon icon-ai-avatar" />}
              className={styles.btnAsk}
              title="AI Chat"
              onClick={toggleChat}
            >ASK</Button>
            <Button
              size="small" type="text"
              className={`${styles.btnAutoRun} ${autoRunAll ? styles.btnAutoRunOn : styles.btnAutoRunOff}`}
              title={autoRunAll ? 'Auto ON: all workflow steps run automatically (click to disable)' : 'Auto OFF: no steps run automatically (click to enable)'}
              onClick={() => setAutoRunAll(v => !v)}
            >⚡Auto</Button>
            <Button
              size="small" type="text"
              icon={<SwapOutlined />}
              className={styles.btnMode}
              title={chatMode === 'cli' ? 'Switch to Web mode' : 'Switch to CLI mode'}
              onClick={() => setChatMode(m => m === 'cli' ? 'web' : 'cli')}
            />
            <Button
              size="small" type="text"
              icon={fullscreen ? <FullscreenExitOutlined /> : <FullscreenOutlined />}
              className={styles.btnFullscreen}
              title={fullscreen ? 'Exit Fullscreen' : 'Fullscreen'}
              onClick={() => { setFullscreen(f => !f); setTimeout(() => window.dispatchEvent(new Event('resize')), 100); }}
            />
          </div>
        </div>

        <div className={styles.terminalPanes}>
          {sessions.map((s) => (
            <div
              key={s.sessionId}
              className={styles.terminalPane}
              style={{ display: activeSessionId === s.sessionId ? "flex" : "none" }}
            >
              <div className={styles.terminalPaneMain}>
                <TerminalPane
                  key={s.sessionId}
                  ref={(el) => { if (el) paneRefs.current[s.sessionId] = el; else delete paneRefs.current[s.sessionId]; }}
                  conn={s.conn}
                  visible={activeSessionId === s.sessionId}
                  onStatusChange={handleStatusChange}
                  styles={styles}
                  chatOpen={activeSessionId === s.sessionId && chatOpenSessions.has(s.sessionId)}
                  chatWidth={chatWidth}
                  fontSize={fontSize}
                  scrollback={scrollback}
                />
              </div>
              <ChatPanel agents={agents} onSendToTerminal={handleSendToTerminal} open={chatOpenSessions.has(s.sessionId)} onWidthChange={handleWidthChange} active={activeSessionId === s.sessionId} mode={chatMode} onModeChange={setChatMode} autoRunAll={autoRunAll} pageVisible={pageVisible} />
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
