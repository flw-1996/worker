import { useState } from "react";
import { Button, Form, Input, InputNumber, Modal, Select, Row, Col } from "antd";
import {
  PlusOutlined, LockOutlined, UserOutlined, GlobalOutlined,
  DeleteOutlined, LinkOutlined, EditOutlined,
  ArrowLeftOutlined, TagOutlined, NumberOutlined, ApiOutlined, SearchOutlined,
} from "@ant-design/icons";
import { useConnectionListStyles } from "./connectionListStyle.jsx";
import { useTranslation } from "react-i18next";

const STORAGE_KEY = "ssh_connections";
export function loadConnections() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"); } catch { return []; }
}
export function saveConnections(list) { localStorage.setItem(STORAGE_KEY, JSON.stringify(list)); }

export default function ConnectionList({ connections, setConnections, sessions, onConnect, onBackToTerminals }) {
  const { styles } = useConnectionListStyles();
  const { t } = useTranslation();
  const tc = (key, opts) => t(`genAi.xtermConn.${key}`, opts);
  const [addModalOpen, setAddModalOpen] = useState(false);
  const [editingConn, setEditingConn] = useState(null);
  const [authType, setAuthType] = useState("password");
  const [searchText, setSearchText] = useState('');
  const [form] = Form.useForm();

  const handleAdd = async () => {
    try { await form.validateFields(); } catch { return; }
    const values = form.getFieldsValue();
    if (editingConn) {
      const updated = connections.map((c) => {
        if (c.id !== editingConn.id) return c;
        const newConn = { ...c, ...values, authType };
        if (authType === "password") delete newConn.private_key; else delete newConn.password;
        if (values.protocol !== 'telnet') { delete newConn.telnet_username; delete newConn.telnet_password; }
        return newConn;
      });
      setConnections(updated);
      saveConnections(updated);
    } else {
      const newConn = { ...values, id: Date.now(), authType };
      if (authType === "password") delete newConn.private_key; else delete newConn.password;
      if (values.protocol !== 'telnet') { delete newConn.telnet_username; delete newConn.telnet_password; }
      const updated = [...connections, newConn];
      setConnections(updated);
      saveConnections(updated);
    }
    form.resetFields();
    setAddModalOpen(false);
    setEditingConn(null);
  };

  const handleOpenEdit = (conn) => {
    setEditingConn(conn);
    setAuthType(conn.authType || "password");
    form.setFieldsValue({ label: conn.label, protocol: conn.protocol || "ssh", port: conn.port, host: conn.host, username: conn.username, password: conn.password, private_key: conn.private_key, post_commands: conn.post_commands || '', telnet_username: conn.telnet_username || '', telnet_password: conn.telnet_password || '' });
    setAddModalOpen(true);
  };

  const handleDelete = (id) => {
    const updated = connections.filter((c) => c.id !== id);
    setConnections(updated);
    saveConnections(updated);
  };

  return (
    <div className={styles.container}>
      <div className="page-header">
        <span>{tc('title')}</span>
        {sessions.length > 0 && (
          <Button icon={<ArrowLeftOutlined />} onClick={onBackToTerminals} className={styles.backBtn} size="small" type="text">
            {tc('backToTerminals')} ({sessions.length})
          </Button>
        )}
        <div className={styles.headerActions}>
          <Button type="primary" icon={<PlusOutlined />} onClick={() => setAddModalOpen(true)}>
            {tc('addConnection')}
          </Button>
          <Input
            prefix={<SearchOutlined style={{ color: '#888' }} />}
            placeholder={tc('searchConnections')}
            allowClear
            size="middle"
            value={searchText}
            onChange={e => setSearchText(e.target.value)}
            style={{ width: 200, height: 36 }}
          />
        </div>
      </div>

      <div className={styles.connCardGrid}>
        {connections.filter(c => {
          if (!searchText) return true;
          const q = searchText.toLowerCase();
          return (c.label || '').toLowerCase().includes(q) || (c.host || '').toLowerCase().includes(q) || (c.username || '').toLowerCase().includes(q);
        }).map((conn) => (
          <div key={conn.id} className={styles.connCard}>
            <div className="conn-top-bar" />
            <div className="conn-body">
              <div className="conn-title">{conn.label || `${conn.username ? conn.username + "@" : ""}${conn.host}`}</div>
              {conn.label && <div className="conn-host">{`${conn.username ? conn.username + "@" : ""}${conn.host}`}</div>}
              <div className="conn-meta">{`${(conn.protocol || "ssh").toUpperCase()} · Port: ${conn.port || (conn.protocol === "telnet" ? 23 : 22)} · Auth: ${conn.authType || "password"}`}</div>
            </div>
            <div className="conn-actions">
              <div className="conn-action-btn" onClick={() => onConnect(conn)}><LinkOutlined /></div>
              <div className="conn-action-btn" onClick={() => handleOpenEdit(conn)}><EditOutlined /></div>
              <div className="conn-action-btn danger" onClick={() => Modal.confirm({ title: tc('deleteConnection'), content: tc('deleteConfirm', { name: conn.label || conn.host }), okType: 'danger', onOk: () => handleDelete(conn.id) })}><DeleteOutlined /></div>
            </div>
          </div>
        ))}
        {connections.length === 0 && (
          <div className={styles.emptyTip}>{tc('noConnections')}</div>
        )}
      </div>

      <Modal
        title={editingConn ? tc('editConnection') : tc('addConnection')}
        open={addModalOpen}
        onOk={handleAdd}
        onCancel={() => { setAddModalOpen(false); setEditingConn(null); form.resetFields(); }}
        okText={tc('save')}
        wrapClassName={styles.modalFormWrap}
        width={520}
      >
        <Form form={form} layout="vertical" initialValues={{ port: 22, protocol: "ssh" }}>
          <Row gutter={16}>
            <Col span={12}>
              <Form.Item name="label" label={tc('nameOptional')}>
                <Input prefix={<TagOutlined />} placeholder="My Server" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="protocol" label={tc('protocol')}>
                <Select
                  suffixIcon={<ApiOutlined />}
                  style={{ height: 32 }}
                  onChange={(v) => {
                    setAuthType("password");
                    form.setFieldValue("port", v === "telnet" ? 23 : 22);
                  }}
                  options={[
                    { value: "ssh", label: "SSH" },
                    { value: "telnet", label: "Telnet" },
                  ]}
                />
              </Form.Item>
            </Col>
          </Row>
          <Row gutter={16}>
            <Col span={16}>
              <Form.Item name="host" label={tc('host')} rules={[{ required: true }]}>
                <Input prefix={<GlobalOutlined />} placeholder="192.168.1.1" />
              </Form.Item>
            </Col>
            <Col span={8}>
              <Form.Item name="port" label={tc('port')}>
                <InputNumber prefix={<NumberOutlined />} min={1} max={65535} style={{ width: "100%", height: 32 }} />
              </Form.Item>
            </Col>
          </Row>
          <Form.Item noStyle shouldUpdate={(prev, cur) => prev.protocol !== cur.protocol}>
            {({ getFieldValue }) => {
              const isTelnet = getFieldValue("protocol") === "telnet";
              return isTelnet ? (
                <Row gutter={16}>
                  <Col span={12}>
                    <Form.Item name="telnet_username" label={tc('usernameOptional')}>
                      <Input prefix={<UserOutlined />} placeholder="root" autoComplete="off" />
                    </Form.Item>
                  </Col>
                  <Col span={12}>
                    <Form.Item name="telnet_password" label={tc('passwordOptional')}>
                      <Input.Password prefix={<LockOutlined />} autoComplete="new-password" />
                    </Form.Item>
                  </Col>
                </Row>
              ) : (
                <>
                  <Form.Item label={tc('authType')}>
                    <Select value={authType} onChange={setAuthType} options={[{value:"password",label:"Password"},{value:"key",label:"Private Key"}]} />
                  </Form.Item>
                  <Row gutter={16}>
                    <Col span={12}>
                      <Form.Item name="username" label={tc('username')} rules={[{ required: true }]}>
                        <Input prefix={<UserOutlined />} placeholder="root" />
                      </Form.Item>
                    </Col>
                    <Col span={12}>
                      {authType === "password" ? (
                        <Form.Item name="password" label={tc('password')} rules={[{ required: true }]}>
                          <Input.Password prefix={<LockOutlined />} />
                        </Form.Item>
                      ) : (
                        <Form.Item name="private_key" label={tc('privateKey')} rules={[{ required: true }]}>
                          <Input.TextArea rows={3} placeholder="-----BEGIN RSA PRIVATE KEY-----" />
                        </Form.Item>
                      )}
                    </Col>
                  </Row>
                </>
              );
            }}
          </Form.Item>
          <Form.Item name="post_commands" label={tc('postCommands')}>
            <Input.TextArea rows={4} placeholder={"moshell 10.163.153.45\nlt all\nmuser\nmuser"} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
