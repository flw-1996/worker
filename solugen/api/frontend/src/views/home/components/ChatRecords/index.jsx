import { useEffect, useState, useCallback } from "react";
import { Conversations } from "@ant-design/x";
import { searchSessionList, deleteSession } from "@/servers/api/bai";
import { Loading } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { DeleteOutlined, UndoOutlined } from "@ant-design/icons";
import { useStyles } from "./style.jsx";
import { useCommonStore } from "#/useCommonStore";
import { Form, Input, Checkbox, Button, Flex, theme, Divider, Select } from "antd"

const { useToken } = theme;

function ChatRecords({ onHandleJump }) {
  const { t } = useTranslation();
  const { eid } = useCommonStore();
  const { styles, cx } = useStyles();
  const { token } = useToken();
  
  const extractTitle = (title) => {
    if (!title) return '';
    const askRegex = /✨\s*Ask\s+(.+?)\s*·\s*([\d:]+)\n(.+)/s;
    const askMatch = title.match(askRegex);
    if (askMatch) {
      const question = askMatch[3].length > 50 ? askMatch[3].substring(0, 50) + '...' : askMatch[3];
      return `✨ ${askMatch[1]} · ${askMatch[2]} - ${question}`;
    }
    
    return title;
  };
  
  useEffect(() => {
    searchSessionListFn();
  }, [eid]);
  const [conversationsLoading, setConversationsLoading] = useState(false);
  const [dataLoaded, setDataLoaded] = useState(false);
  const [conversationTodayItems, setConversationTodayItems] = useState([]);
  const [conversationWeekItems, setConversationWeekItems] = useState([]);
  const [conversationWeekagoItems, setConversationWeekagoItems] = useState([]);
  const [batchMode, setBatchMode] = useState(false);
  const [selectedIds, setSelectedIds] = useState([]);

  const searchSessionListFn = useCallback(() => {
    setConversationsLoading(true);
    setDataLoaded(false);
    searchSessionList({ eid })
      .then((res) => {
        if (res.code === 200 && res.data) {
          setConversationTodayItems(res.data[0].data);
          setConversationWeekItems(res.data[1].data);
          setConversationWeekagoItems(res.data[2].data);
          setDataLoaded(true);
        }
      })
      .finally(() => {
        setConversationsLoading(false);
      });
  }, []);
  const handleBatchDelete = () => {
    if (selectedIds.length === 0) return;
    const validIds = selectedIds.filter(id => id !== undefined && id !== null);
    if (validIds.length === 0) return;
    setConversationsLoading(true);
    Promise.all(validIds.map(id => deleteSession({ sessionId: id })))
      .finally(() => {
        setConversationsLoading(false);
        setSelectedIds([]);
        setBatchMode(false);
        searchSessionListFn();
      });
  };

  const handleSelectAllToday = (checked) => {
    const todayIds = conversationTodayItems.map(item => item.id);
    if (checked) {
      setSelectedIds(prev => [...new Set([...prev, ...todayIds])]);
    } else {
      setSelectedIds(prev => prev.filter(id => !todayIds.includes(id)));
    }
  };

  const handleSelectAllWeek = (checked) => {
    const weekIds = conversationWeekItems.map(item => item.id);
    if (checked) {
      setSelectedIds(prev => [...new Set([...prev, ...weekIds])]);
    } else {
      setSelectedIds(prev => prev.filter(id => !weekIds.includes(id)));
    }
  };

  const handleSelectAllWeekago = (checked) => {
    const weekagoIds = conversationWeekagoItems.map(item => item.id);
    if (checked) {
      setSelectedIds(prev => [...new Set([...prev, ...weekagoIds])]);
    } else {
      setSelectedIds(prev => prev.filter(id => !weekagoIds.includes(id)));
    }
  };

  const handleSelectChange = (id, checked) => {
    setSelectedIds(prev =>
      checked ? [...prev, id] : prev.filter(item => item !== id)
    );
  };

  const buildItems = (list) => list.map((item) => ({
    key: item.id,
    disabled: batchMode,
    label: (
      <Flex align="center" justify="space-between" style={{ width: '100%' }}>
        <Flex align="center" gap={8} style={{ flex: 1, minWidth: 0 }}>
          {batchMode && (
            <Checkbox
              checked={selectedIds.includes(item.id)}
              onChange={(e) => handleSelectChange(item.id, e.target.checked)}
            />
          )}
          <span className="chat-title">{extractTitle(item.title)}</span>
        </Flex>
        <span className="chat-time-stamp" style={{ fontSize: '12px', color: token.colorTextSecondary, opacity: 0.8, marginRight: '8px' }}>{item.update_time}</span>
      </Flex>
    ),
  }));

  const menuConfig = (item) => ({
    items: [
      {
        label: t("delete"),
        key: "delete",
        icon: <DeleteOutlined />,
        danger: true,
      },
    ],
    onClick: (menuInfo) => {
      menuInfo.domEvent.stopPropagation();
      if (menuInfo.key === "delete" && item?.key) {
        setConversationsLoading(true);
        deleteSession({ sessionId: item.key })
          .then((res) => { })
          .finally(() => {
            setConversationsLoading(false);
            searchSessionListFn();
          });
      }
    },
  });

  const handleJump = (sessionId) => {
    onHandleJump("record", sessionId);
  };

  const formatDateToday = (date) => {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${month}/${day}/${year}`;
  };

  const formatDateWeek = (date) => {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${month}/${day}/${year}`;
  };

  const getLast7DaysRange = () => {
    const today = new Date();
    const endDate = new Date(today);
    endDate.setDate(today.getDate() - 1);

    const startDate = new Date(today);
    startDate.setDate(today.getDate() - 7);
    return `${formatDateWeek(startDate)}--`;
  };

  const getBefore7DaysRange = () => {
    const today = new Date();
    const endDate = new Date(today);
    endDate.setDate(today.getDate() - 1);

    const startDate = new Date(today);
    startDate.setDate(today.getDate() - 7);
    return `--${formatDateWeek(startDate)}`;
  };

  return (
    <div className={cx(styles.chatRecordContainer, "chatRecordContainerId")}>
      <div className="chat-records">
        <div className="chat-records-header">
          {t("genAi.record")}
          <div className={cx(styles.batchButtons)}>
            <Button size="small" icon={batchMode ? <UndoOutlined /> : <DeleteOutlined />} onClick={() => setBatchMode(!batchMode)}>
              {batchMode ? t("cancel") : t("batchDelete")}
            </Button>
            {batchMode && (
              <Button
                size="small"
                danger
                icon={<DeleteOutlined />}
                disabled={selectedIds.length === 0}
                onClick={handleBatchDelete}
              >
                {t("deleteSelected")} ({selectedIds.length})
              </Button>
            )}
          </div>
        </div>
        <div className="chat-records-info">
          <div className="records-panel">
            <div className="chat-records-subheader">
              {t("genAi.todayRecord")} <div className="chat-time">{formatDateToday(new Date())}</div>
              {batchMode && !conversationsLoading && (
                <Checkbox
                  checked={conversationTodayItems.every(item => selectedIds.includes(item.id)) && conversationTodayItems.length > 0}
                  indeterminate={conversationTodayItems.some(item => selectedIds.includes(item.id)) && !conversationTodayItems.every(item => selectedIds.includes(item.id))}
                  onChange={(e) => handleSelectAllToday(e.target.checked)}
                  style={{ marginLeft: 8 }}
                />
              )}
            </div>
            <div className="chat-records-today">
              {conversationsLoading ? (
                <div className={cx(styles.centerLoading)}>
                  <Loading className={cx(styles.loading, "loadingId")} />
                </div>
              ) : (
                dataLoaded && (
                  <Conversations
                    items={buildItems(conversationTodayItems)}
                    className={`conversations ${batchMode ? 'batch-mode' : ''}`}
                    menu={batchMode ? undefined : menuConfig}
                    onActiveChange={batchMode ? undefined : handleJump}
                  />
                )
              )}
            </div>
            <Divider className="h-divider" style={{ width: "100%" }} />
            <div className="chat-records-subheader">
              {t("genAi.weekRecord")}<div className="chat-time">{getLast7DaysRange()}</div>
              {batchMode && !conversationsLoading && (
                <Checkbox
                  checked={conversationWeekItems.every(item => selectedIds.includes(item.id)) && conversationWeekItems.length > 0}
                  indeterminate={conversationWeekItems.some(item => selectedIds.includes(item.id)) && !conversationWeekItems.every(item => selectedIds.includes(item.id))}
                  onChange={(e) => handleSelectAllWeek(e.target.checked)}
                  style={{ marginLeft: 8 }}
                />
              )}
            </div>
            <div className="chat-records-week">
              {!conversationsLoading && dataLoaded && (
                <Conversations
                  items={buildItems(conversationWeekItems)}
                  className={`conversations ${batchMode ? 'batch-mode' : ''}`}
                  menu={batchMode ? undefined : menuConfig}
                  onActiveChange={batchMode ? undefined : handleJump}
                />
              )}
            </div>
          </div>
          <Divider className="v-divider" type="vertical" style={{ height: "90%", bottom: "0px" }} />
          <div className="records-panel">
            <div className="chat-records-subheader">
              {t("genAi.weekagoRecord")}<div className="chat-time">{getBefore7DaysRange()}</div>
              {batchMode && !conversationsLoading && (
                <Checkbox
                  checked={conversationWeekagoItems.every(item => selectedIds.includes(item.id)) && conversationWeekagoItems.length > 0}
                  indeterminate={conversationWeekagoItems.some(item => selectedIds.includes(item.id)) && !conversationWeekagoItems.every(item => selectedIds.includes(item.id))}
                  onChange={(e) => handleSelectAllWeekago(e.target.checked)}
                  style={{ marginLeft: 8 }}
                />
              )}
            </div>
            <div className="chat-records-weekago">
              {!conversationsLoading && dataLoaded && (
                <Conversations
                  items={buildItems(conversationWeekagoItems)}
                  className={`conversations ${batchMode ? 'batch-mode' : ''}`}
                  menu={batchMode ? undefined : menuConfig}
                  onActiveChange={batchMode ? undefined : handleJump}
                />
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ChatRecords;
