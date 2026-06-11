import { useTranslation } from "react-i18next";
import { getStorage } from "@/utils/storage";
import { useCommonStore } from "#/useCommonStore";
import { Divider, theme, Tooltip } from "antd";
import { useState } from "react";
import { useStyles } from "@/views/home/components/LeftNavSider/style.jsx";
import UserAvatarPopover from "./UserAvatarPopover";

const MENU_CONFIGS = {
  newChat: {
    key: "newChat",
    index: 1,
    icon: "icon icon-ai-search",
    i18nKey: "genAi.newChat",
    hasText: true,
    isPermissionRequired: false,
    onClick: (handleJumpToChatClick) => handleJumpToChatClick(),
  },

  chatHistory: {
    key: "chatHistory",
    index: 2,
    icon: "icon icon-ai-chat-history",
    i18nKey: "genAi.record",
    hasText: false,
    isPermissionRequired: false,
  },

  collapse: {
    key: "collapse",
    icon: "icon icon-nav",
    hasText: false,
    isPermissionRequired: false,
  },

  others: [
    {
      key: "currentChat",
      index: 0,
      icon: "icon icon-ai-edit",
      i18nKey: "genAi.currentConversation",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "listAgent",
      index: 3,
      icon: "icon icon-ai-label",
      i18nKey: "genAi.agents",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "listPrompt",
      index: 6,
      icon: "icon icon-ai-search",
      i18nKey: "genAi.prompts",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "xterm",
      index: 7,
      icon: "icon icon-terminal",
      i18nKey: "genAi.xterm",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "htmlStudio",
      index: 9,
      icon: "icon icon-color-palette",
      i18nKey: "genAi.htmlStudio",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "tools",
      index: 8,
      icon: "icon icon-app-launcher",
      i18nKey: "genAi.tools",
      hasText: true,
      isPermissionRequired: false,
    },
    {
      key: "plantuml",
      index: 10,
      icon: "icon icon-ai-generate-diagram",
      i18nKey: "genAi.plantuml",
      hasText: true,
      isPermissionRequired: false,
    },
  ],
};

const checkMenuPermission = (menu, currentGroup, currentEid) => {
  if (!menu.isPermissionRequired) return true;
  
  if (menu.allowedEids) {
    return menu.allowedEids.includes(currentEid);
  }

  return menu.allowedGroups?.includes(currentGroup) || false;
};

const renderSingleMenuItem = ({
  menu,
  group,
  eid,
  activeIndex,
  handleNavClick,
  handleJumpToChatClick,
  collapsed,
  t,
  onToggleCollapse,
}) => {

  if (!checkMenuPermission(menu, group, eid)) return null;

  if (menu.key === "collapse") {
    return (
      <div key={menu.key} className={`menuItem ${menu.key}`} style={collapsed ? { justifyContent: 'center' } : undefined}>
        <a
          onClick={() => onToggleCollapse?.()}
          tabIndex={0}
          role="menuitem"
        >
          <span
            aria-hidden="true"
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '14px',
            }}
          >
            &#x276E;
          </span>
        </a>
      </div>
    );
  }

  const isActive = activeIndex === menu.index;
  const tooltipTitle = menu.i18nKey ? t(menu.i18nKey) : menu.key;
  const showTooltip = collapsed || !menu.hasText;
  const anchor = (
    <a
      className={isActive ? "active" : ""}
      onClick={() =>
        menu.onClick
          ? menu.onClick(handleJumpToChatClick)
          : handleNavClick(menu.index)
      }

      tabIndex={0}
      role="menuitem"
      aria-current={isActive ? "page" : undefined}
    >
      <i className={menu.icon} aria-hidden="true" />
      {!collapsed && menu.hasText && <span>{t(menu.i18nKey)}</span>}
    </a>
  );
  return (
    <div key={menu.key} className={`menuItem ${menu.key}`}>
      {showTooltip ? <Tooltip title={tooltipTitle} placement="right">{anchor}</Tooltip> : anchor}
    </div>
  );
};

const NavBar = ({ activeIndex, onNavChange, onHandleJump, collapsed, onOpenSysPanel, onToggleCollapse }) => {
  const { t } = useTranslation();
  const { useToken } = theme;
  const token_theme = useToken();
  const { styles, cx } = useStyles(token_theme);
  const [sysPanelOpen, setSysPanelOpen] = useState(false);

  const userInfoStr = getStorage("userInfo");
  const userInfo = userInfoStr ? JSON.parse(userInfoStr) : {};
  const group = userInfo?.solu_group;
  const eid = userInfo?.eid;
  const { username } = useCommonStore();

  const handleNavClick = (index) => {
    onNavChange(index);
  };

  const handleJumpToChatClick = () => {
    handleNavClick(0);
    onHandleJump("navigator", "new");
  };

  return (
    <div className={cx(styles.leftNavPanel)}>
      {renderSingleMenuItem({
        menu: MENU_CONFIGS.collapse,
        group,
        eid,
        activeIndex,
        handleNavClick,
        handleJumpToChatClick,
        collapsed,
        t,
        onToggleCollapse,
      })}
      {collapsed ? (
        <>
          {renderSingleMenuItem({
            menu: MENU_CONFIGS.newChat,
            group,
            eid,
            activeIndex,
            handleNavClick,
            handleJumpToChatClick,
            collapsed,
            t,
          })}
          {renderSingleMenuItem({
            menu: MENU_CONFIGS.chatHistory,
            group,
            eid,
            activeIndex,
            handleNavClick,
            handleJumpToChatClick,
            collapsed: true,
            t,
          })}
        </>
      ) : (
        <div style={{ display: 'flex', alignItems: 'center' }}>
          <div style={{ flex: 1, minWidth: 0, overflow: 'hidden', opacity: 0.9 }}>
            {renderSingleMenuItem({
              menu: MENU_CONFIGS.newChat,
              group,
              eid,
              activeIndex,
              handleNavClick,
              handleJumpToChatClick,
              collapsed,
              t,
            })}
          </div>
          <div style={{ width: '1px', height: '20px', background: token_theme.token.colorBorder, margin: '0 4px', flexShrink: 0 }} />
          <div style={{ opacity: 0.9, flexShrink: 0, width: '38px' }}>
            {renderSingleMenuItem({
              menu: MENU_CONFIGS.chatHistory,
              group,
              eid,
              activeIndex,
              handleNavClick,
              handleJumpToChatClick,
              collapsed: true,
              t,
            })}
          </div>
        </div>
      )}

      <Divider
        style={{ width: "100%", margin: "10px 0", fontSize: "inherit" }}
        size="medium"
      />

      {collapsed ? (
        MENU_CONFIGS.others.map((menu) =>
          renderSingleMenuItem({
            menu,
            group,
            eid,
            activeIndex,
            handleNavClick,
            handleJumpToChatClick,
            collapsed,
            t,
          })
        )
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '6px' }}>
          {MENU_CONFIGS.others.filter(menu => checkMenuPermission(menu, group, eid)).map((menu, idx) => {
            const isActive = activeIndex === menu.index;
            return (
              <div
                key={menu.key}
                onClick={() => menu.onClick ? menu.onClick(handleJumpToChatClick) : handleNavClick(menu.index)}
                style={{
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: 'center',
                  justifyContent: 'center',
                  gap: '5px',
                  padding: '12px 4px',
                  borderRadius: '10px',
                  cursor: 'pointer',
                  position: 'relative',
                  overflow: 'hidden',
                  background: isActive ? token_theme.token.primaryGradient : `${token_theme.token.colorFill}88`,
                  backgroundSize: isActive ? '200% auto' : undefined,
                  border: `1px solid ${isActive ? 'transparent' : token_theme.token.colorBorder}44`,
                  color: isActive ? 'white' : (token_theme.token.leftNavFontColor || token_theme.token.colorText),
                  transition: 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)',
                  animation: `fadeIn 0.3s ease ${idx * 0.05}s both`,
                }}
                onMouseEnter={e => {
                  if (!isActive) {
                    e.currentTarget.style.background = token_theme.token.primaryGradient;
                    e.currentTarget.style.backgroundSize = '200% auto';
                    e.currentTarget.style.color = 'white';
                    e.currentTarget.style.border = '1px solid transparent';
                    e.currentTarget.style.transform = 'translateY(-2px)';
                    e.currentTarget.style.boxShadow = '0 4px 12px rgba(0,0,0,0.15)';
                  }
                }}
                onMouseLeave={e => {
                  if (!isActive) {
                    e.currentTarget.style.background = `${token_theme.token.colorFill}88`;
                    e.currentTarget.style.backgroundSize = '';
                    e.currentTarget.style.color = token_theme.token.leftNavFontColor || token_theme.token.colorText;
                    e.currentTarget.style.border = `1px solid ${token_theme.token.colorBorder}44`;
                    e.currentTarget.style.transform = '';
                    e.currentTarget.style.boxShadow = '';
                  }
                }}
              >
                <i className={menu.icon} style={{ fontSize: '18px', transition: 'transform 0.2s' }} />
                <span style={{ fontSize: '11px', fontWeight: isActive ? 600 : 400, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', maxWidth: '100%', textAlign: 'center' }}>{t(menu.i18nKey)}</span>
              </div>
            );}
          )}
        </div>
      )}

      <div style={{ marginTop: 'auto', paddingBottom: '5px', display: 'flex', justifyContent: 'center' }}>
        <div className="menuItem" style={{ width: '100%' }}>
          <UserAvatarPopover username={username} collapsed={collapsed} onNavChange={onNavChange} group={group} eid={eid} />
        </div>
      </div>
    </div>
  );
};

export default NavBar;
