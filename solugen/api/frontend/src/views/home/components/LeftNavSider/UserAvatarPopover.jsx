import { Popover } from "antd";
import { useMemo, useState } from "react";
import SysPanel from "@/layouts/components/SysPanel";

const UserAvatarPopover = ({ username, collapsed, onNavChange, group }) => {
  const [sysPanelOpen, setSysPanelOpen] = useState(false);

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

  return (
    <Popover
      content={<SysPanel onClose={() => setSysPanelOpen(false)} onNavChange={(idx) => { onNavChange?.(idx); setSysPanelOpen(false); }} group={group} />}
      trigger="click"
      open={sysPanelOpen}
      onOpenChange={setSysPanelOpen}
      placement="rightTop"
    >
      <a
        tabIndex={0}
        role="menuitem"
        style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', cursor: 'pointer' }}
      >
        <div style={{
          width: '24px',
          height: '24px',
          borderRadius: '50%',
          backgroundColor: avatarColor,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: '#fff',
          fontSize: '12px',
          fontWeight: 'bold',
          flexShrink: 0
        }}>{getInitials(username)}</div>
        {!collapsed && <span>{username}</span>}
      </a>
    </Popover>
  );
};

export default UserAvatarPopover;
