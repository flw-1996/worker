import { useCommonStore } from "#/useCommonStore";
import { clearInfo } from "@/stores/user";
import { useDispatch } from "react-redux";
import { useAliveController } from "react-activation";
import { useNavigate } from "react-router-dom";
import SysLanguage from "./SysLanguage";
import SysTheme from "./SysTheme";
import { theme, Divider, Switch } from "antd";
import { useStyles } from "@/layouts/components/style.jsx";
const { useToken } = theme;
import { useState } from "react";

export const INSPIRATION_KEY = 'solugen_inspiration_enabled';
export const getInspirationEnabled = () => localStorage.getItem(INSPIRATION_KEY) !== 'false';

function SysInspiration() {
  const [enabled, setEnabled] = useState(getInspirationEnabled);
  const handleChange = (val) => {
    setEnabled(val);
    localStorage.setItem(INSPIRATION_KEY, val);
  };
  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: '8px' }}>
      <div style={{ fontSize: '14px', fontWeight: 400 }}>Inspiration</div>
      <Switch size="small" checked={enabled} onChange={handleChange} />
    </div>
  );
}

const PANEL_NAV_ITEMS = [
  { key: "stats", index: 4, icon: "icon icon-graph-plot", title: "Statistics", allowedGroups: ["Solu-Group0", "Solu-Group101"] },
  { key: "account", index: 5, icon: "icon icon-change-user", title: "Account", allowedGroups: ["Solu-Group101"] },
];

function SysPanel(props) {
  const { onClose, onNavChange, group } = props;
  const navigate = useNavigate();
  const { clear } = useAliveController();
  const { eid, username } = useCommonStore();
  const dispatch = useDispatch();
  const [isHovered, setIsHovered] = useState(false);

  const token_theme = useToken();
  const { styles, cx } = useStyles(token_theme);
  const { token } = token_theme;
  const avatarGradient = token.primaryGradient;
  const avatarText = username ? username.trim().split(/\s+/).slice(0, 2).map(w => w[0]).join('').toUpperCase() : '';

  function signOut() {
    dispatch(clearInfo());
    clear();
    navigate("/login");
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', padding: '16px', width: '280px' }}>
      <div className={styles.userInfo}>
        <div className="user-avatar" style={{ background: avatarGradient, backgroundSize: '200% auto' }}>{avatarText}</div>
        <div className="user-name">{username}({eid})</div>
      </div>

      <Divider style={{ margin: '4px 0' }} />

      <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
        <SysLanguage />
        <SysTheme />
        <SysInspiration />
      </div>

      <Divider style={{ margin: '4px 0' }} />

      {onNavChange && PANEL_NAV_ITEMS.filter(item => item.allowedGroups?.includes(group)).length > 0 && (
        <>
          <div>
            <div style={{ fontSize: '14px', fontWeight: 400, marginBottom: '4px' }}>Shortcuts</div>
            <div style={{ display: 'flex', justifyContent: 'flex-start', gap: '4px' }}>
            {PANEL_NAV_ITEMS.filter(item => item.allowedGroups?.includes(group)).map(item => (
              <div
                key={item.key}
                title={item.title}
                onClick={() => { onNavChange(item.index); onClose?.(); }}
                style={{ width: '28px', height: '28px', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center', cursor: 'pointer', transition: 'all 0.2s' }}
                onMouseEnter={e => { e.currentTarget.style.background = avatarGradient; e.currentTarget.style.backgroundSize = '200% auto'; e.currentTarget.style.color = 'white'; }}
                onMouseLeave={e => { e.currentTarget.style.background = 'transparent'; e.currentTarget.style.color = ''; }}
              >
                <i className={item.icon} style={{ fontSize: '18px' }} />
              </div>
            ))}
            </div>
          </div>
          <Divider style={{ margin: '4px 0' }} />
        </>
      )}

      <div
        className={styles.logoutBtn}
        onClick={signOut}
        onMouseEnter={() => setIsHovered(true)}
        onMouseLeave={() => setIsHovered(false)}
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          gap: '6px',
          cursor: 'pointer',
          width: '100%',
          boxSizing: 'border-box',
          animationDuration: isHovered ? '1s' : '10s'
        }}
      >
        <i className="icon icon-log-out" />
        Log out
      </div>
    </div>
  );
}

export default SysPanel;
