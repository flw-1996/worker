import { useState } from "react";
import { theme, Divider, Empty, Tag, Modal } from "antd";
import { useStyles } from "@/layouts/components/style.jsx";
import MarkdownIt from "markdown-it";

const md = new MarkdownIt();
const { useToken } = theme;

const TYPE_COLOR = { info: "blue", warning: "orange", error: "red" };

function SysNotification({ notifications = [] }) {
  const [selected, setSelected] = useState(null);
  const token_theme = useToken();
  const { styles } = useStyles(token_theme);
  const { token } = token_theme;

  return (
    <div className={styles.sysPanelContainer}>
      <div>
        <div className={styles.userInfo}>
          <div className="user-avatar" style={{ background: token.primaryGradient, backgroundSize: '200% auto' }}>
            <i className="icon icon-notification"></i>
          </div>
          <div className="user-name">Notifications</div>
        </div>

        <Divider style={{ margin: '4px 0' }} />

        {notifications.length === 0 ? (
          <Empty description="No notifications" style={{ padding: '16px 0' }} imageStyle={{ height: 40 }} />
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', maxHeight: 360, overflowY: 'auto' }}>
            {notifications.map(n => (
              <div
                key={n.id}
                onClick={() => setSelected(n)}
                style={{
                  padding: '10px 12px',
                  borderRadius: 6,
                  background: token.colorFillSecondary,
                  borderLeft: `3px solid ${TYPE_COLOR[n.type] === 'blue' ? token.colorPrimary : TYPE_COLOR[n.type] === 'orange' ? '#fa8c16' : '#ff4d4f'}`,
                  cursor: 'pointer'
                }}
              >
                <div style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
                  <Tag color={TYPE_COLOR[n.type] || 'blue'} style={{ margin: 0, fontSize: 11, width: 'fit-content' }}>{n.type?.toUpperCase()}</Tag>
                  <span style={{ fontWeight: 600, fontSize: 13, color: token.colorText }}>{n.title}</span>
                </div>
                <div style={{ fontSize: 11, color: token.colorTextSecondary, marginTop: 4, opacity: 0.7 }}>
                  {n.create_time ? new Date(n.create_time).toLocaleString() : ''}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <Modal
        open={!!selected}
        onCancel={() => setSelected(null)}
        footer={null}
        width={800}
        title={
          selected && (
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <Tag color={TYPE_COLOR[selected.type] || 'blue'} style={{ margin: 0 }}>{selected.type?.toUpperCase()}</Tag>
              {selected.title}
            </div>
          )
        }
      >
        {selected && (
          <>
            <div style={{ fontSize: 13, lineHeight: 1.7, wordBreak: 'break-word' }} dangerouslySetInnerHTML={{ __html: md.render(selected.content || '') }} />
            <div style={{ fontSize: 11, color: token.colorTextSecondary, marginTop: 12, opacity: 0.7 }}>
              {selected.create_time ? new Date(selected.create_time).toLocaleString() : ''}
            </div>
          </>
        )}
      </Modal>
    </div>
  );
}

export default SysNotification;
