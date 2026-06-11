import { useState, useEffect } from "react";
import { Button, Table, Row, Cell, Dropdown, MenuItem, Pagination } from "@dsi/react-eds";
import { Modal, Form, Input, Select, Tag, theme } from "antd";
import MarkdownIt from "markdown-it";

const md = new MarkdownIt();
const { useToken } = theme;
const TYPE_COLOR = { info: 'blue', warning: 'orange', error: 'red' };
import { useTranslation } from "react-i18next";
import { useThemeContext } from "@/layouts/components/SysThemeContext";
import { useMemo } from "react";
import { useStyles } from "./AccountApprovalStyle.jsx";
import { getNotifications, getAllNotifications, createNotification, deleteNotification, removeNotification } from "@/servers/api";
import { notification } from "@/utils/func.js";

const { TextArea } = Input;

function AccountNotification() {
  const { t } = useTranslation();
  const { styles, cx } = useStyles();
  const { usedTheme } = useThemeContext();
  const themeEdsConfig = useMemo(() => (usedTheme[0] === 0 ? "light" : "dark"), [usedTheme]);

  const [tableData, setTableData] = useState([]);
  const [page, setPage] = useState(1);
  const [modalOpen, setModalOpen] = useState(false);
  const [previewRow, setPreviewRow] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const [form] = Form.useForm();
  const { token } = useToken();
  const rowsPerPage = 8;

  const columns = [
    { title: "ID", attribute: "id", width: "36px" },
    { title: "Title", attribute: "title", width: "160px" },

    { title: "Type", attribute: "type", width: "56px" },
    { title: "Status", attribute: "is_active", width: "64px" },
    { title: "Create Time", attribute: "create_time", width: "148px" },
    { title: "Expire Time", attribute: "expire_time", width: "148px" },
  ];

  const formatTime = (val) => val ? new Date(val).toLocaleString() : '—';
  const formatStatus = (val) => val === 1 ? 'Active' : 'Expired';

  const fetchData = async () => {
    const res = await getAllNotifications();
    if (res?.data) setTableData(res.data);
  };

  useEffect(() => { fetchData(); }, []);

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setSubmitting(true);
      const res = await createNotification(values);
      if (res?.code === 200) {
        notification.success("Success", "Notification created");
        form.resetFields();
        setModalOpen(false);
        fetchData();
      } else {
        notification.error("Error", "Create notification failed");
      }
    } catch (_) {
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async (id) => {
    const res = await deleteNotification(id);
    if (res?.code === 200) {
      notification.success("Success", "Notification deleted");
      fetchData();
    } else {
      notification.error("Error", "Delete notification failed");
    }
  };

  const handleRemove = async (id) => {
    const res = await removeNotification(id);
    if (res?.code === 200) {
      notification.success("Success", "Notification removed");
      fetchData();
    } else {
      notification.error("Error", "Remove notification failed");
    }
  };

  const pagedData = tableData.slice((page - 1) * rowsPerPage, page * rowsPerPage);

  return (
    <div className="row">
      <div className="row g-1">
        <div className="column sm-12">
          <div className={cx(styles.statisticContainerFeedbackList, themeEdsConfig)}>
            <div className="statistic-name">Notification Management</div>
            <div className="feedback-list">
              <div className="table-top">
                <div className="table-top-left">
                  <div className="table-info">
                    <span>{tableData.length} items</span>
                  </div>
                </div>
                <div className="table-top-right">
                  <div className="table-buttons">
                    <Button icon="plus" primary onClick={() => setModalOpen(true)}>
                      New Notification
                    </Button>
                  </div>
                </div>
              </div>

              <Table
                id="notification-table"
                className={styles.mdTable}
                columns={columns}
                multiSelect={false}
                rowActions
              >
                {pagedData.map((row, index) => (
                  <Row
                    key={row.id}
                    actions={[
                      <Dropdown key="actions" more>
                        <MenuItem key={0} value={0} onClick={() => setPreviewRow(row)}>Preview</MenuItem>
                        <MenuItem key={1} value={1} onClick={() => handleDelete(row.id)}>Expire</MenuItem>
                        <MenuItem key={2} value={2} onClick={() => handleRemove(row.id)}>Delete</MenuItem>
                      </Dropdown>,
                    ]}
                  >
                    {columns.map(({ attribute }, idx) => (
                      <Cell key={idx}>
                        {attribute === 'expire_time' || attribute === 'create_time'
                          ? formatTime(row[attribute])
                          : attribute === 'is_active'
                          ? formatStatus(row[attribute])
                          : attribute === 'content'
                          ? <span style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>{row[attribute]}</span>
                          : row[attribute]}
                      </Cell>
                    ))}
                  </Row>
                ))}
              </Table>

              <Pagination
                numPages={Math.ceil(tableData.length / rowsPerPage)}
                selectedPage={page}
                onPaginationChangePage={setPage}
              />
            </div>
          </div>
        </div>
      </div>

      <Modal
        title="New Notification"
        open={modalOpen}
        onOk={handleCreate}
        onCancel={() => { setModalOpen(false); form.resetFields(); }}
        confirmLoading={submitting}
        okText="Send"
        cancelText="Cancel"
        width={800}
      >
        <Form form={form} layout="vertical" style={{ marginTop: 16 }}>
          <Form.Item name="title" label="Title" rules={[{ required: true, message: "Please enter title" }]}>
            <Input placeholder="Notification title" />
          </Form.Item>
          <Form.Item name="content" label="Content">
            <TextArea rows={4} placeholder="Notification content (optional)" />
          </Form.Item>
          <Form.Item name="type" label="Type" initialValue="info">
            <Select>
              <Select.Option value="info">Info</Select.Option>
              <Select.Option value="warning">Warning</Select.Option>
              <Select.Option value="error">Error</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="expire_seconds" label="Auto Disable After">
            <Select placeholder="Never (always active)" allowClear>
              <Select.Option value={30}>30 Seconds</Select.Option>
              <Select.Option value={60}>1 Minute</Select.Option>
              <Select.Option value={300}>5 Minutes</Select.Option>
              <Select.Option value={1800}>30 Minutes</Select.Option>
              <Select.Option value={3600}>1 Hour</Select.Option>
              <Select.Option value={21600}>6 Hours</Select.Option>
              <Select.Option value={43200}>12 Hours</Select.Option>
              <Select.Option value={86400}>1 Day</Select.Option>
              <Select.Option value={259200}>3 Days</Select.Option>
              <Select.Option value={604800}>7 Days</Select.Option>
              <Select.Option value={2592000}>30 Days</Select.Option>
            </Select>
          </Form.Item>
        </Form>
      </Modal>
      <Modal
        open={!!previewRow}
        onCancel={() => setPreviewRow(null)}
        footer={null}
        width={800}
        title={
          previewRow && (
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <Tag color={TYPE_COLOR[previewRow.type] || 'blue'} style={{ margin: 0 }}>{previewRow.type?.toUpperCase()}</Tag>
              {previewRow.title}
            </div>
          )
        }
      >
        {previewRow && (
          <>
            <div style={{ fontSize: 13, lineHeight: 1.7, wordBreak: 'break-word' }} dangerouslySetInnerHTML={{ __html: md.render(previewRow.content || '') }} />
            <div style={{ fontSize: 11, color: token.colorTextSecondary, marginTop: 12, opacity: 0.7 }}>
              {previewRow.create_time ? new Date(previewRow.create_time).toLocaleString() : ''}
            </div>
          </>
        )}
      </Modal>
    </div>
  );
}

export default AccountNotification;
