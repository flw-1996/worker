import "@eds/vanilla/eds.min.css";
import "@dsi/react-eds/dist/styles.min.css";
import { useStyles } from "./style.jsx";
import { useCallback, useEffect, useState, useRef, useMemo } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import { useDispatch } from "react-redux";
import { useTranslation } from "react-i18next";
import { SystemBarComponent, Dropdown, MenuItem } from "@dsi/react-eds";
import { useToken as useSessionToken } from "#/useToken";
import { useCommonStore } from "#/useCommonStore";
import { clearInfo } from "@/stores/user";
import { THEME_KEY, LANGUAGE, TOKEN } from "@/utils/config";
import { setStorage, getStorage, removeStorage } from "@/utils/storage";
import SysPanel from "@/layouts/components/SysPanel";
import RightSysPanel from "@/layouts/components/RightSysPanel";
import SysNotification from "@/layouts/components/SysNotification";
import { Layout, theme } from "antd";
import { CSSTransition } from 'react-transition-group';
import LeftNavBar from "@/views/home/components/LeftNavSider"
import Search from "@/views/home/components/Search";
import ChatRecords from "@/views/home/components/ChatRecords";
import Agents from "@/views/home/components/Agents";
import Prompts from "@/views/home/components/Prompts";
import StaticCharts from "@/views/home/components/ChartStats";
import AccountMg from "@/views/home/components/Account";
import Tools from "@/views/home/components/Tools";
import TerminalPage from "@/views/terminal";
import HtmlStudioPage from "@/views/home/components/HtmlStudio";
import PlantUMLPage from "@/views/home/components/PlantUML";
import { lstAgents, lstAgentsDesign, lstPrompts } from "@/servers/api/bai";
import { getNotifications } from "@/servers/api";
import Cookies from "js-cookie";
import { useAliveController, AliveScope } from "react-activation"; // 导入必要的组件


const { Header, Sider, Content } = Layout;
const { useToken } = theme;

const PermissionDenied = () => (
  <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', flex: 1, flexDirection: 'column', gap: 16, paddingBottom: '20vh' }}>
    <span style={{ color: '#f85149', fontSize: 18, fontWeight: 500 }}>⛔ Permission Denied</span>
    <span style={{ color: '#8b949e', fontSize: 14 }}>Your account does not have access to this page. Please contact admin.</span>
  </div>
);

export default function SysLayout() {

  const token_theme = useToken();
  const { styles, cx } = useStyles(token_theme);
  const { t, i18n } = useTranslation();
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const [getSessionToken, removeSessionToken] = useSessionToken();
  const { pathname, search } = useLocation();
  const url = pathname + search;
  const token_session = getSessionToken(TOKEN);
  const themeCache = getStorage(THEME_KEY) || "light";
  const languageCache = getStorage(LANGUAGE) || "en-EN";
  const { username, theme: themeType, eid, group: userGroup } = useCommonStore();
  const [showSystemPanel, setShowSystemPanel] = useState(false);
  const { clear, drop, getCachingNodes } = useAliveController();

  const [activeNavIndex, setActiveNavIndex] = useState(0);
  const searchRef = useRef(null);
  const plantumlRef = useRef(null);
  const [agents, setAgents] = useState([]);
  const [prompts, setPrompts] = useState(null);
  const [changeTheme, setChangeTheme] = useState("light");
  const avatarColor = useMemo(() => {
    const colors = ['#d87df6', '#4ECDC4', '#4571d1', '#FFA07A', '#98D8C8', '#C7B3E5'];
    return colors[Math.floor(Math.random() * colors.length)];
  }, []);

  const getInitials = (name) => {
    if (!name) return '';
    const words = name.trim().split(/\s+/);
    if (words.length >= 2) {
      return (words[0][0] + words[words.length - 1][0]).toUpperCase();
    }
    return name.substring(0, 2).toUpperCase();
  };

  const handleNavChange = (index) => {
    setActiveNavIndex(index);
  };

  const handleJumpToChat = (page, params) => {
    setActiveNavIndex(0);
    if (page == "record") {
      setTimeout(() => {
        searchRef.current.handleJumpFromRecords(params);
      }, 10);
    } else if (page == "agent") {
      setTimeout(() => {
        searchRef.current.chooseAgent(params);
      }, 10);
    } else if (page == "prompt") {
      setTimeout(() => {
        searchRef.current.choosePrompt(params);
      }, 10);
    } else if (page == "navigator") {
      setTimeout(() => {
        searchRef.current.addConversation();
      }, 10);
    }
  };

  useEffect(() => {
    queryAgents();
    if (eid) {
      queryPrompts();
    }
  }, [eid]);

  const queryAgents = () => {
    if(userGroup==="Solu-Group1") {
      lstAgents().then((res) => {
      if (res.code === 200) {
        setAgents(res.data);
      }
    });
    } else {
      lstAgentsDesign().then((res) => {
      if (res.code === 200) {
        setAgents(res.data);
      }
    });
    }
  };

  const queryPrompts = () => {
    lstPrompts({ eid }).then((res) => {
      if (res.code === 200) {
        setPrompts(res.data);
      }
    });
  };

  const renderComponent = (index, component, key) => {
    return (
      <div
        style={{ display: activeNavIndex === index ? "contents" : "none" }}
        className={cx(styles.component, "componentId")}
      >
        {component}
      </div>
    );
  };

  const leaveOperation = useCallback(() => {
    dispatch(clearInfo());
    clear();
    navigate("/login");
  }, [dispatch, clear, navigate]);

  useEffect(() => {
    const isAuthenticated = Cookies.get(TOKEN);
    if (!isAuthenticated) {
      leaveOperation();
      return;
    }

    return () => {
      drop('search');
      drop('chatRecords');
      drop('agents');
      drop('staticCharts');
    };
  }, [leaveOperation, drop]);

  const [collapsed, setCollapsed] = useState(false);
  const [siderVisible, setSiderVisible] = useState(false);
  const siderRef = useRef(null);
  const panelRef = useRef(null);
  const [showRightPanel, setShowRightPanel] = useState(false);
  const rightPanelRef = useRef(null);
  const [showNotification, setShowNotification] = useState(false);
  const notificationRef = useRef(null);
  const [notifCount, setNotifCount] = useState(0);
  const [notifications, setNotifications] = useState([]);

  const fetchNotifCount = () => {
    getNotifications().then(res => {
      if (res?.data) {
        setNotifications(res.data);
        setNotifCount(res.data.length);
      }
    });
  };

  useEffect(() => { fetchNotifCount(); }, []);

  // Retrigger slide animation for PlantUML panel
  useEffect(() => {
    if (activeNavIndex === 10 && plantumlRef.current) {
      const el = plantumlRef.current;
      el.style.animation = 'none';
      void el.offsetHeight;
      el.style.animation = 'pageSlideOnly 0.35s ease';
    }
  }, [activeNavIndex]);

  return (
    <AliveScope>
      <div className={cx(styles.overallLayout, "overallLayoutId")}>

        <Layout style={{ boxSizing: "border-box" }} className={cx(styles.antLayout, "antLayoutId")}>
          <Layout>
            <Header className={cx(styles.header, "headerId")}>
              <div
                className={cx(styles.headerLeft, "headerLeftId")}
                onClick={() => navigate("/")}
              >
                <div>eSoluGen</div>
              </div>
              <div className={cx(styles.headerRight, "headerRightId")}>
                <div className={styles.headerRightContainer}>
                  <div
                    className={styles.headerIconBtn}
                    onClick={() => { window.open(window.location.origin + '/#/app/docs', '_blank'); }}
                    title="Docs"
                  >
                    <i className='icon icon-manual' style={{ fontSize: '17px' }} />
                  </div>
                  <div
                    className={styles.headerIconBtn}
                    onClick={(e) => { e.stopPropagation(); setShowNotification(!showNotification); }}
                  >
                    <i className='icon icon-notification' style={{ fontSize: '17px', transform: notifCount > 0 ? 'rotate(45deg)' : 'none', transition: 'transform 0.3s ease' }} />
                    {notifCount > 0 && <span className={styles.notifBadge} />}
                  </div>
                  <div
                    className={styles.headerIconBtn}
                    onClick={() => window.open(window.location.origin + '/#/app/home', '_blank')}
                    title="Ericsson"
                  >
                    <i className='icon icon-econ' style={{ fontSize: '17px', color: 'inherit' }} />
                  </div>
                  <div
                    className={styles.userAvatar}
                    style={{ backgroundColor: avatarColor }}
                    onClick={() => setShowRightPanel(!showRightPanel)}
                  >
                    {getInitials(username)}
                  </div>
                </div>
              </div>
            </Header>
          </Layout>
          <Layout className="layoutContentId">
            <Content className={cx(styles.content, "contentId")} style={{ position: 'relative' }}>
              {!siderVisible && (
                <div
                  style={{
                    position: 'absolute',
                    left: 0,
                    top: 0,
                    width: '6px',
                    height: '100%',
                    zIndex: 100,
                    cursor: 'pointer',
                    background: 'linear-gradient(to right, rgba(255,50,50,0.4), transparent)',
                    animation: 'siderPulse 2s ease-in-out infinite',
                  }}
                  onMouseEnter={() => { setSiderVisible(true); setCollapsed(false); }}
                >
                  <style>{`
                    @keyframes siderPulse {
                      0%, 100% { opacity: 0.3; }
                      50% { opacity: 1; }
                    }
                  `}</style>
                </div>
              )}
              <Sider
                ref={siderRef}
                collapsible
                collapsedWidth={(showSystemPanel == true && collapsed == true) ? 300 : (siderVisible ? 50 : 0)}
                width={(showSystemPanel == true && collapsed == false) ? 300 : (siderVisible ? 180 : 0)}
                collapsed={collapsed}
                onCollapse={value => {
                  if (showSystemPanel) {
                    setCollapsed(value);
                  } else {
                    setCollapsed(value);
                  }
                }}
                style={{ overflow: 'hidden' }}
                className={cx(styles.leftPanel, "leftPanelId")}
              >
                {(showSystemPanel == true) ? (
                  <CSSTransition
                    in={showSystemPanel}
                    timeout={1500}
                    classNames={styles.panelTransition}
                    unmountOnExit
                    nodeRef={panelRef}
                  >
                    <div
                      ref={panelRef}
                      className={cx(styles.settingPanel, "settingPanelId")}
                    >
                      <SysPanel
                        onClose={(value) => setShowSystemPanel(value)}
                        showPanel={showSystemPanel}
                      />
                    </div>
                  </CSSTransition>
                ) : (
                  <LeftNavBar
                    activeIndex={activeNavIndex}
                    onNavChange={handleNavChange}
                    onHandleJump={handleJumpToChat}
                    collapsed={collapsed}
                    onOpenSysPanel={setShowSystemPanel}
                    onToggleCollapse={() => setSiderVisible(false)}
                  />
                )}
              </Sider>
              <div className="rightContent">
                <div style={{ display: activeNavIndex === 0 ? 'contents' : 'none', paddingLeft: '4vw', flex: 1, minWidth: 0 }}>
                  <Search ref={searchRef} agents={agents} prompts={prompts} collapsed={collapsed} showSystemPanel={showSystemPanel} siderVisible={siderVisible} onNavigateToTools={() => setActiveNavIndex(8)} />
                </div>
                {activeNavIndex === 2 && <div style={{paddingLeft:'4vw',flex:1,minWidth:0}}><ChatRecords onHandleJump={handleJumpToChat} /></div>}
                {activeNavIndex === 3 && <div style={{paddingLeft:'4vw',flex:1,minWidth:0}}><Agents onHandleJump={handleJumpToChat} agents={agents} /></div>}
                {activeNavIndex === 6 && <div style={{paddingLeft:'4vw',flex:1,minWidth:0}}><Prompts prompts={prompts} onRefresh={queryPrompts} onHandleJump={handleJumpToChat} /></div>}
                {activeNavIndex === 4 && (["Solu-Group0","Solu-Group101"].includes(userGroup) ? <div style={{paddingLeft:'4vw',flex:1,minWidth:0}}><StaticCharts /></div> : <PermissionDenied />)}
                {activeNavIndex === 5 && (userGroup === "Solu-Group101" ? <div style={{paddingLeft:'4vw', flex:1, minWidth:0, overflowY:'auto', height:'100%'}}><AccountMg /></div> : <PermissionDenied />)}
                <div style={{ display: activeNavIndex === 8 ? 'flex' : 'none', flex:1, minWidth:0 }}><Tools visible={activeNavIndex === 8} /></div>
                <div style={{ display: activeNavIndex === 7 ? 'flex' : 'none', flex: 1, minWidth: 0, height: '100%', flexDirection: 'column' }}><TerminalPage visible={activeNavIndex === 7} /></div>
                <div style={{ display: activeNavIndex === 9 ? 'flex' : 'none', flex: 1, minWidth: 0, height: '100%', flexDirection: 'column', animation: activeNavIndex === 9 ? 'pageSlideIn 0.4s ease backwards' : 'none' }}><HtmlStudioPage visible={activeNavIndex === 9} /></div>
                <div ref={plantumlRef} style={{ display: activeNavIndex === 10 ? 'flex' : 'none', flex: 1, minWidth: 0, height: '100%', overflow: 'hidden' }}>
                  <PlantUMLPage visible={activeNavIndex === 10} />
                </div>
              </div>
            </Content>
          </Layout>
        </Layout>
        {showRightPanel && (
          <div
            style={{
              position: 'fixed',
              top: 0,
              left: 0,
              right: 0,
              bottom: 0,
              backgroundColor: 'rgba(0, 0, 0, 0.45)',
              zIndex: 999
            }}
            onClick={() => setShowRightPanel(false)}
          />
        )}
        <CSSTransition
          in={showRightPanel}
          timeout={300}
          classNames={styles.rightPanelTransition}
          unmountOnExit
          nodeRef={rightPanelRef}
        >
          <div
            ref={rightPanelRef}
            className={cx(styles.rightPanel, "rightPanelId")}
          >
            <RightSysPanel
              onClose={(value) => setShowRightPanel(value)}
              showPanel={showRightPanel}
            />
          </div>
        </CSSTransition>
        {showNotification && (
          <div
            style={{
              position: 'fixed',
              top: 0,
              left: 0,
              right: 0,
              bottom: 0,
              backgroundColor: 'rgba(0, 0, 0, 0.45)',
              zIndex: 999
            }}
            onClick={() => setShowNotification(false)}
          />
        )}
        <CSSTransition
          in={showNotification}
          timeout={300}
          classNames={styles.rightPanelTransition}
          unmountOnExit
          nodeRef={notificationRef}
        >
          <div
            ref={notificationRef}
            className={cx(styles.rightPanel, "notificationPanelId")}
          >
            <SysNotification notifications={notifications} />
          </div>
        </CSSTransition>
      </div>
    </AliveScope>
  );
}
