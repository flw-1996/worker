import { useCommonStore } from "#/useCommonStore";
import { clearInfo } from "@/stores/user";
import { useDispatch } from "react-redux";
import { useAliveController } from "react-activation";
import { useNavigate } from "react-router-dom";
import SysLanguage from "./SysLanguage";
import SysTheme from "./SysTheme";
import { theme, Divider } from "antd";
import { useStyles } from "@/layouts/components/style.jsx";
import { useState } from "react";

const { useToken } = theme;

function RightSysPanel(props) {
  const { onClose } = props;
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
    <div className={styles.sysPanelContainer}>
      <div>
        <div className={styles.userInfo}>
          <div className="user-avatar" style={{ background: avatarGradient, backgroundSize: '200% auto' }}>{avatarText}</div>
          <div className="user-name">{username}({eid})</div>
        </div>

        <Divider style={{ margin: '4px 0' }} />

        {/* <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
          <SysLanguage />
          <SysTheme />
        </div>

        <Divider style={{ margin: '4px 0' }} /> */}
      </div>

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

export default RightSysPanel;
