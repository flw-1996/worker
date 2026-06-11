import { Card, Modal, Button, Input, Select, Space, message, Divider } from "antd";
import { ExpandAltOutlined, PlusOutlined, MinusCircleOutlined, DeleteOutlined, MessageOutlined, EditOutlined, CheckOutlined, CloseOutlined, SearchOutlined } from '@ant-design/icons';
import { useTranslation } from "react-i18next";
import { useState } from "react";
import { useStyles } from "./style.jsx";
import { useTheme } from 'antd-style';
import { addPrompt, deletePrompt, updatePrompt, approvePrompt, rejectPrompt } from "@/servers/api/bai";
import { getStorage } from "@/utils/storage";


function Prompts({ prompts, onRefresh, onHandleJump }) {
  const { t } = useTranslation();
  const { styles } = useStyles();
  const token = useTheme();
  const [modalVisible, setModalVisible] = useState(false);
  const [selectedPrompt, setSelectedPrompt] = useState(null);
  const [addModalVisible, setAddModalVisible] = useState(false);
  const [editModalVisible, setEditModalVisible] = useState(false);
  const [deleteMode, setDeleteMode] = useState(false);
  const [searchText, setSearchText] = useState('');
  const [editingPrompt, setEditingPrompt] = useState(null);
  const [editFormData, setEditFormData] = useState({
    name: '',
    description: '',
    visibility: 'private',
    promptItems: ['']
  });
  const [editWordCounts, setEditWordCounts] = useState({ name: 0, description: 0, items: [0] });
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    visibility: 'private',
    promptItems: ['']
  });
  const [wordCounts, setWordCounts] = useState({ name: 0, description: 0, items: [0] });

  const userInfoStr = getStorage("userInfo");
  const userInfo = userInfoStr ? JSON.parse(userInfoStr) : {};
  const currentEid = userInfo?.eid;
  const userGroup = userInfo?.solu_group;
  const isSuperUser = userGroup === 'Solu-Group101';

  const getEmojiNumber = (num) => {
    const emojiNumbers = ['', '1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '8️⃣', '9️⃣'];
    return emojiNumbers[num] || `${num}.`;
  };

  const capitalizeFirstLetter = (str) => {
    if (!str) return str;
    const firstChar = str.charAt(0);
    if (/[a-z]/.test(firstChar)) {
      return firstChar.toUpperCase() + str.slice(1);
    }
    return str;
  };

  const handleDeletePrompt = async (promptId) => {
    try {
      const res = await deletePrompt({ id: promptId, eid: currentEid });
      if (res.code === 200) {
        message.success(t('genAi.prompt.deleteSuccess'));
        setDeleteMode(false);
        onRefresh?.();
      } else {
        message.error(t('genAi.prompt.deleteFailed'));
      }
    } catch (error) {
      message.error(t('genAi.prompt.deleteFailed'));
    }
  };

  const handleChatClick = (prompt) => {
    onHandleJump?.("prompt", prompt);
  };

  const handleAddItem = () => {
    if (formData.promptItems.length >= 6) {
      message.error(t('genAi.prompt.maxItems', { max: 6 }));
      return;
    }
    setFormData(prev => ({
      ...prev,
      promptItems: [...prev.promptItems, '']
    }));
    setWordCounts(prev => ({ ...prev, items: [...prev.items, 0] }));
  };

  const handleRemoveItem = (index) => {
    setFormData(prev => ({
      ...prev,
      promptItems: prev.promptItems.filter((_, i) => i !== index)
    }));
    setWordCounts(prev => ({ ...prev, items: prev.items.filter((_, i) => i !== index) }));
  };

  const handleItemChange = (index, value) => {
    const chars = value.length;
    setFormData(prev => {
      const newItems = [...prev.promptItems];
      newItems[index] = value;
      return { ...prev, promptItems: newItems };
    });
    setWordCounts(prev => {
      const newCounts = [...prev.items];
      newCounts[index] = chars;
      return { ...prev, items: newCounts };
    });
  };

  const handleSubmit = async () => {
    if (!formData.name.trim()) {
      message.error(t('genAi.prompt.enterName'));
      return;
    }
    
    // Validate name character count (max 25 characters)
    if (formData.name.trim().length > 25) {
      message.error(t('genAi.prompt.nameMax', { max: 25 }));
      return;
    }
    
    // Validate description character count (max 100 characters)
    if (formData.description.trim() && formData.description.trim().length > 100) {
      message.error(t('genAi.prompt.descMax', { max: 100 }));
      return;
    }
    
    const validItems = formData.promptItems.filter(item => item.trim());
    if (validItems.length === 0) {
      message.error(t('genAi.prompt.addItem'));
      return;
    }
    
    // Validate each item character count (max 200 characters)
    for (let i = 0; i < validItems.length; i++) {
      if (validItems[i].trim().length > 200) {
        message.error(t('genAi.prompt.itemMax', { index: i + 1, max: 200 }));
        return;
      }
    }
    
    const userInfoStr = getStorage("userInfo");
    const userInfo = userInfoStr ? JSON.parse(userInfoStr) : {};
    const eid = userInfo?.eid || 'unknown';
    
    const numberedItems = validItems.map((item, index) => `${getEmojiNumber(index + 1)} ${item}`);
    
    try {
      const res = await addPrompt({
        name: formData.name,
        description: formData.description,
        eid: eid,
        public: formData.visibility === 'public',
        prompt: numberedItems.join('\n')
      });
      
      if (res.code === 200) {
        message.success(t('genAi.prompt.addSuccess'));
        setAddModalVisible(false);
        setFormData({ name: '', description: '', visibility: 'private', promptItems: [''] });
        onRefresh?.();
      } else {
        message.error(t('genAi.prompt.addFailed'));
      }
    } catch (error) {
      message.error(t('genAi.prompt.addFailed'));
    }
  };

  const handleCancel = () => {
    setAddModalVisible(false);
    setFormData({ name: '', description: '', visibility: 'private', promptItems: [''] });
    setWordCounts({ name: 0, description: 0, items: [0] });
  };

  const handleEditClick = (prompt) => {
    const items = prompt.content?.split('\n').map(item => {
      return item.replace(/^[0-9️⃣]+\.?\s*/, '');
    }) || [''];
    
    // Parse backup items if exists
    const backupItems = prompt.backup_prompt?.split('\n').map(item => {
      return item.replace(/^[0-9️⃣]+\.?\s*/, '');
    }) || null;
    
    setEditingPrompt(prompt);
    setEditFormData({
      name: prompt.name,
      description: prompt.description || '',
      visibility: prompt.public === 1 ? 'public' : 'private',
      promptItems: items,
      originalData: {
        name: prompt.name,
        description: prompt.description || '',
        visibility: prompt.public === 1 ? 'public' : 'private',
        promptItems: items
      },
      backupData: prompt.backup_name ? {
        name: prompt.backup_name,
        description: prompt.backup_description || '',
        promptItems: backupItems
      } : null
    });
    setEditWordCounts({
      name: prompt.name.length,
      description: (prompt.description || '').length,
      items: items.map(item => item.length)
    });
    setEditModalVisible(true);
  };

  const handleEditCancel = () => {
    setEditModalVisible(false);
    setEditingPrompt(null);
    setEditFormData({ name: '', description: '', visibility: 'private', promptItems: [''] });
    setEditWordCounts({ name: 0, description: 0, items: [0] });
  };

  const handleEditItemChange = (index, value) => {
    const chars = value.length;
    setEditFormData(prev => {
      const newItems = [...prev.promptItems];
      newItems[index] = value;
      return { ...prev, promptItems: newItems };
    });
    setEditWordCounts(prev => {
      const newCounts = [...prev.items];
      newCounts[index] = chars;
      return { ...prev, items: newCounts };
    });
  };

  const handleEditAddItem = () => {
    if (editFormData.promptItems.length >= 6) {
      message.error(t('genAi.prompt.maxItems', { max: 6 }));
      return;
    }
    setEditFormData(prev => ({
      ...prev,
      promptItems: [...prev.promptItems, '']
    }));
    setEditWordCounts(prev => ({ ...prev, items: [...prev.items, 0] }));
  };

  const handleEditRemoveItem = (index) => {
    setEditFormData(prev => ({
      ...prev,
      promptItems: prev.promptItems.filter((_, i) => i !== index)
    }));
    setEditWordCounts(prev => ({ ...prev, items: prev.items.filter((_, i) => i !== index) }));
  };

  const handleEditSubmit = async () => {
    if (!editFormData.name.trim()) {
      message.error(t('genAi.prompt.enterName'));
      return;
    }
    
    if (editFormData.name.trim().length > 25) {
      message.error(t('genAi.prompt.nameMax', { max: 25 }));
      return;
    }
    
    if (editFormData.description.trim() && editFormData.description.trim().length > 100) {
      message.error(t('genAi.prompt.descMax', { max: 100 }));
      return;
    }
    
    const validItems = editFormData.promptItems.filter(item => item.trim());
    if (validItems.length === 0) {
      message.error(t('genAi.prompt.addItem'));
      return;
    }
    
    for (let i = 0; i < validItems.length; i++) {
      if (validItems[i].trim().length > 300) {
        message.error(t('genAi.prompt.itemMax', { index: i + 1, max: 300 }));
        return;
      }
    }
    
    // Check if any changes were made
    const original = editFormData.originalData;
    const isRejected = editingPrompt.is_active === -1;
    const isPublicApproved = editingPrompt.public === 1 && editingPrompt.is_active === 1;
    const hasChanges = 
      editFormData.name !== original.name ||
      editFormData.description !== original.description ||
      editFormData.visibility !== original.visibility ||
      JSON.stringify(editFormData.promptItems) !== JSON.stringify(original.promptItems) ||
      isRejected || // Always allow update for rejected prompts to change is_active
      isPublicApproved; // Always allow update for approved public prompts
    
    if (!hasChanges) {
      message.warning(t('genAi.prompt.noChanges'));
      return;
    }
    
    const numberedItems = validItems.map((item, index) => `${getEmojiNumber(index + 1)} ${item}`);
    const isChangingToPublic = editingPrompt.public === 0 && editFormData.visibility === 'public';
    const isChangingToPrivate = editingPrompt.public === 1 && editFormData.visibility === 'private';
    
    try {
      const res = await updatePrompt({
        id: editingPrompt.id,
        name: editFormData.name,
        description: editFormData.description,
        eid: currentEid,
        public: editFormData.visibility === 'public',
        prompt: numberedItems.join('\n')
      });
      
      if (res.code === 200) {
        if (isPublicApproved && editFormData.visibility === 'public') {
          message.success(t('genAi.prompt.submitApproval'));
        } else if (isChangingToPublic) {
          message.success(t('genAi.prompt.submitPublic'));
        } else if (isChangingToPrivate) {
          message.success(t('genAi.prompt.changedPrivate'));
        } else {
          message.success(t('genAi.prompt.updateSuccess'));
        }
        setEditModalVisible(false);
        setEditingPrompt(null);
        setEditFormData({ name: '', description: '', visibility: 'private', promptItems: [''] });
        setEditWordCounts({ name: 0, description: 0, items: [0] });
        await onRefresh?.();
      } else {
        message.error(t('genAi.prompt.updateFailed'));
      }
    } catch (error) {
      message.error(t('genAi.prompt.updateFailed'));
    }
  };

  const handleApprovePrompt = async (promptId) => {
    try {
      const res = await approvePrompt({ id: promptId, eid: currentEid });
      if (res.code === 200) {
        message.success(t('genAi.prompt.approveSuccess'));
        onRefresh?.();
      } else {
        message.error(t('genAi.prompt.approveFailed'));
      }
    } catch (error) {
      message.error(t('genAi.prompt.approveFailed'));
    }
  };

  const handleRejectPrompt = async (promptId) => {
    try {
      const res = await rejectPrompt({ id: promptId, eid: currentEid });
      if (res.code === 200) {
        message.success(t('genAi.prompt.rejectSuccess'));
        onRefresh?.();
      } else {
        message.error(t('genAi.prompt.rejectFailed'));
      }
    } catch (error) {
      message.error(t('genAi.prompt.rejectFailed'));
    }
  };


  return (
    <div className={styles.agentContainer}>
      <div className="agent-header">
        {t("genAi.prompts")}
        <div className={styles.headerActions}>
          <Button 
            type="primary" 
            icon={<PlusOutlined />} 
            onClick={() => setAddModalVisible(true)}
            className={styles.addPromptBtn}
          >
            {t('genAi.prompt.addPrompt')}
          </Button>
          <Button 
            type="text"
            icon={<DeleteOutlined />} 
            onClick={() => setDeleteMode(!deleteMode)}
            className={`delete-btn ${deleteMode ? 'delete-active' : ''}`}
          >
            {deleteMode ? t('genAi.prompt.cancelDelete') : t('genAi.delete')}
          </Button>
          <Input
            prefix={<SearchOutlined style={{ color: '#888' }} />}
            placeholder={t('genAi.prompt.searchPlaceholder')}
            allowClear
            value={searchText}
            onChange={e => setSearchText(e.target.value)}
            style={{ width: 200, height: 36 }}
          />
        </div>
      </div>
      <div className="agent-flex">
        {prompts.filter(p => {
            if (!searchText) return true;
            const q = searchText.toLowerCase();
            return (p.name || '').toLowerCase().includes(q) || (p.description || '').toLowerCase().includes(q);
          }).map((prompt, index) => (
          <Card
            key={prompt.id}
            hoverable
            cover={<div className="card-header" />}
          >
            <div className={`card-public-label ${prompt.is_active === -1 && prompt.eid === currentEid ? 'rejected' : prompt.public === 1 && prompt.is_active === 0 && (isSuperUser || prompt.eid === currentEid) ? 'pending' : ''}`}>
              {prompt.is_active === -1 && prompt.eid === currentEid
                ? t('genAi.prompt.publicRejected')
                : prompt.public === 1 && prompt.is_active === 0 && (isSuperUser || prompt.eid === currentEid)
                ? t('genAi.prompt.pendingApproval')
                : prompt.public === 1 ? t('genAi.prompt.publicLabel') : t('genAi.prompt.privateLabel')
              }
            </div>
            <div className={styles.cardContent}>
              <div className={styles.cardTitle}>
                {capitalizeFirstLetter(prompt.name)}
              </div>
              <div className={styles.cardDescription}>
                {prompt.description || t('genAi.prompt.noDescription')}
              </div>
            </div>
            <div style={{ position: 'absolute', bottom: '46px', left: '24px', right: '24px', fontSize: '12px', color: '#888' }}>
              {t('genAi.prompt.createdBy')} {prompt.user_name || t('genAi.prompt.unknown')} - {prompt.eid}
            </div>
            <div style={{ position: 'absolute', bottom: '34px', left: '0', right: '0', paddingLeft: '24px', paddingRight: '24px' }}>
              <Divider style={{ margin: '5px 0', opacity: 0.5 }} />
            </div>
            <div className="floating-actions">
              <div 
                className="floating-btn"
                onClick={(e) => { 
                  e.stopPropagation();
                  handleChatClick(prompt);
                }}
              >
                <MessageOutlined />
              </div>
              {isSuperUser && prompt.public === 1 && prompt.is_active === 0 && (
                <>
                  <div 
                    className="floating-btn"
                    style={{ color: '#52c41a' }}
                    onClick={(e) => {
                      e.stopPropagation();
                      Modal.confirm({
                        title: t('genAi.prompt.approveTitle'),
                        content: t('genAi.prompt.approveContent', { name: prompt.name }),
                        onOk: () => handleApprovePrompt(prompt.id)
                      });
                    }}
                  >
                    <CheckOutlined />
                  </div>
                  <div 
                    className="floating-btn"
                    style={{ color: '#ff4d4f' }}
                    onClick={(e) => {
                      e.stopPropagation();
                      Modal.confirm({
                        title: t('genAi.prompt.rejectTitle'),
                        content: t('genAi.prompt.rejectContent', { name: prompt.name }),
                        onOk: () => handleRejectPrompt(prompt.id)
                      });
                    }}
                  >
                    <CloseOutlined />
                  </div>
                </>
              )}
              <div 
                className="floating-btn"
                onClick={(e) => {
                  e.stopPropagation();
                  setSelectedPrompt(prompt);
                  setModalVisible(true);
                }}
              >
                <ExpandAltOutlined />
              </div>
              {(prompt.eid === currentEid || (isSuperUser && prompt.public === 1)) && (
                <div 
                  className="floating-btn"
                  onClick={(e) => {
                    e.stopPropagation();
                    handleEditClick(prompt);
                  }}
                >
                  <EditOutlined />
                </div>
              )}
              {deleteMode && ((prompt.eid === currentEid && prompt.public !== 1) || isSuperUser) && (
                <div 
                  className="floating-btn"
                  onClick={(e) => {
                    e.stopPropagation();
                    Modal.confirm({
                      title: t('genAi.prompt.deleteTitle'),
                      content: t('genAi.prompt.deleteContent', { name: prompt.name }),
                      onOk: () => handleDeletePrompt(prompt.id)
                    });
                  }}
                >
                  <DeleteOutlined style={{ color: '#ff4d4f' }} />
                </div>
              )}
            </div>
          </Card>
        ))}
      </div>
      
      <Modal
        title={t('genAi.prompt.addModalTitle')}
        open={addModalVisible}
        onOk={handleSubmit}
        onCancel={handleCancel}
        width={800}
        okButtonProps={{ className: styles.modalOkBtn }}
      >
        <Space direction="vertical" style={{ width: '100%' }} size="large">
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
            <div style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between', gap: '5px' }}>
              <div>
                <label className={styles.modalLabel}>{t('genAi.prompt.name')} {t('genAi.prompt.charCount', { count: wordCounts.name, max: 25 })} {wordCounts.name > 25 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</label>
                <Input 
                  placeholder={t('genAi.prompt.enterPromptName')}
                  value={formData.name}
                  onChange={(e) => {
                    const chars = e.target.value.length;
                    setFormData(prev => ({ ...prev, name: e.target.value }));
                    setWordCounts(prev => ({ ...prev, name: chars }));
                  }}
                  status={wordCounts.name > 25 ? 'error' : ''}
                  className={styles.customInput}
                />
              </div>
              
              <div>
                <label className={styles.modalLabel}>{t('genAi.prompt.visibility')}</label>
                <Select 
                  value={formData.visibility}
                  onChange={(value) => setFormData(prev => ({ ...prev, visibility: value }))}
                  style={{ width: '100%' }}
                  className={styles.customSelect}
                >
                  <Select.Option value="public">{t('genAi.prompt.public')}</Select.Option>
                  <Select.Option value="private">{t('genAi.prompt.private')}</Select.Option>
                </Select>
              </div>
            </div>
            
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              <label className={styles.modalLabel}>{t('genAi.prompt.description')} {t('genAi.prompt.charCount', { count: wordCounts.description, max: 100 })} {wordCounts.description > 100 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</label>
              <Input.TextArea
                placeholder={t('genAi.prompt.enterDescription')}
                value={formData.description}
                onChange={(e) => {
                  const chars = e.target.value.length;
                  setFormData(prev => ({ ...prev, description: e.target.value }));
                  setWordCounts(prev => ({ ...prev, description: chars }));
                }}
                style={{ flex: 1 }}
                status={wordCounts.description > 100 ? 'error' : ''}
                className={styles.customInput}
              />
            </div>
          </div>

          
          <div>
            <div className={styles.modalItemsHeader}>
              <label style={{ fontWeight: 500 }}>{t('genAi.prompt.promptItems')} {t('genAi.prompt.maxCharsEach', { max: 200 })}</label>
              <Button type="dashed" icon={<PlusOutlined />} onClick={handleAddItem} size="small">
                {t('genAi.prompt.addItemBtn')}
              </Button>
            </div>
            <div className={styles.modalItemRow}>
              {formData.promptItems.map((item, index) => (
                <div key={index} className={styles.modalItemContent}>
                  <div className={styles.modalItemLabel}>{t('genAi.prompt.item', { index: index + 1 })} {t('genAi.prompt.charCount', { count: wordCounts.items[index], max: 200 })} {wordCounts.items[index] > 200 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</div>
                  <Input.TextArea
                    placeholder={t('genAi.prompt.enterItem', { index: index + 1 })}
                    value={item}
                    onChange={(e) => handleItemChange(index, e.target.value)}
                    style={{ width: '100%', height: '100px', resize: 'none' }}
                    status={wordCounts.items[index] > 200 ? 'error' : ''}
                    className={styles.customInput}
                  />
                  {formData.promptItems.length > 1 && (
                    <MinusCircleOutlined 
                      onClick={() => handleRemoveItem(index)}
                      className={styles.removeIcon}
                      style={{ marginTop: 0, alignSelf: 'flex-start' }}
                    />
                  )}
                </div>
              ))}
            </div>
          </div>
        </Space>
      </Modal>
      
      <Modal
        title={null}
        open={modalVisible}
        onCancel={() => setModalVisible(false)}
        footer={null}
        width={600}
      >
        {selectedPrompt && (
          <div className={styles.modalContainer}>
            <h3 className={styles.modalTitle}>✨ {capitalizeFirstLetter(selectedPrompt.name)}</h3>
            
            <div className={styles.modalSections}>
              <div>
                <div className={styles.modalSectionTitle}>📝 {t('genAi.prompt.description')}</div>
                <div>{selectedPrompt.description || 'N/A'}</div>
              </div>
              <div>
                <div className={styles.modalSectionTitle}>💬 {t('genAi.prompt.promptLabel')}</div>
                <div className={styles.modalPromptContent}>
                  {selectedPrompt.content?.split('\n').map((line, index) => {
                    const match = line.match(/^(\d+)\. (.*)$/);
                    if (match) {
                      const num = parseInt(match[1]);
                      const text = match[2];
                      return `${getEmojiNumber(num)} ${text}`;
                    }
                    return line;
                  }).join('\n')}
                </div>
              </div>
              <div>
                <div className={styles.modalSectionTitle}>✍️ {t('genAi.prompt.createdBy')}</div>
                <div>{selectedPrompt.user_name || t('genAi.prompt.unknown')} - {selectedPrompt.eid}</div>
              </div>
              <div>
                <div className={styles.modalSectionTitle}>📦 {t('genAi.prompt.statusLabel')}</div>
                <div>
                  {selectedPrompt.public === 1 && selectedPrompt.is_active === 0 && (isSuperUser || selectedPrompt.eid === currentEid) ? (
                    <span>{t('genAi.prompt.pendingStatus')}</span>
                  ) : selectedPrompt.public === 1 ? (
                    <span>{t('genAi.prompt.publicStatus')}</span>
                  ) : (
                    <span>{t('genAi.prompt.privateStatus')}</span>
                  )}
                </div>
              </div>
            </div>
          </div>
        )}
      </Modal>
      
      <Modal
        title={t('genAi.prompt.editModalTitle')}
        open={editModalVisible}
        onOk={handleEditSubmit}
        onCancel={handleEditCancel}
        width={800}
        okButtonProps={{ className: styles.modalOkBtn }}
      >
        <Space direction="vertical" style={{ width: '100%' }} size="large">
          {editFormData.backupData && isSuperUser && (
            <div style={{ padding: '12px', backgroundColor: '#fff7e6', border: '1px solid #ffd591', borderRadius: '4px' }}>
              <div style={{ fontWeight: 'bold', marginBottom: '8px', color: '#d46b08' }}>📋 {t('genAi.prompt.originalVersion')}</div>
              <div style={{ fontSize: '12px', color: '#595959' }}>
                <div><strong>{t('genAi.prompt.name')}</strong> {editFormData.backupData.name}</div>
                <div><strong>{t('genAi.prompt.description')}</strong> {editFormData.backupData.description || 'N/A'}</div>
                <div><strong>{t('genAi.prompt.promptItems')}</strong></div>
                <div style={{ marginLeft: '16px', whiteSpace: 'pre-wrap' }}>
                  {editFormData.backupData.promptItems?.map((item, idx) => (
                    <div key={idx}>{idx + 1}. {item}</div>
                  ))}
                </div>
              </div>
            </div>
          )}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
            <div style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between', gap: '5px' }}>
              <div>
                <label className={styles.modalLabel}>{t('genAi.prompt.name')} {t('genAi.prompt.charCount', { count: editWordCounts.name, max: 25 })} {editWordCounts.name > 25 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</label>
                <Input 
                  placeholder={t('genAi.prompt.enterPromptName')}
                  value={editFormData.name}
                  onChange={(e) => {
                    const chars = e.target.value.length;
                    setEditFormData(prev => ({ ...prev, name: e.target.value }));
                    setEditWordCounts(prev => ({ ...prev, name: chars }));
                  }}
                  status={editWordCounts.name > 25 ? 'error' : ''}
                  className={styles.customInput}
                />
              </div>
              
              {((editingPrompt?.eid === currentEid && (editingPrompt?.public === 0 || editingPrompt?.is_active === -1)) || 
                (isSuperUser && editingPrompt?.public === 1 && editingPrompt?.is_active === 1)) && (
                <div>
                  <label className={styles.modalLabel}>{t('genAi.prompt.visibility')}</label>
                  <Select 
                    value={editFormData.visibility}
                    onChange={(value) => setEditFormData(prev => ({ ...prev, visibility: value }))}
                    style={{ width: '100%' }}
                    className={styles.customSelect}
                  >
                    <Select.Option value="public">{t('genAi.prompt.publicPending')}</Select.Option>
                    <Select.Option value="private">{t('genAi.prompt.private')}</Select.Option>
                  </Select>
                </div>
              )}
            </div>
            
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              <label className={styles.modalLabel}>{t('genAi.prompt.description')} {t('genAi.prompt.charCount', { count: editWordCounts.description, max: 100 })} {editWordCounts.description > 100 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</label>
              <Input.TextArea
                placeholder={t('genAi.prompt.enterDescription')}
                value={editFormData.description}
                onChange={(e) => {
                  const chars = e.target.value.length;
                  setEditFormData(prev => ({ ...prev, description: e.target.value }));
                  setEditWordCounts(prev => ({ ...prev, description: chars }));
                }}
                style={{ flex: 1 }}
                status={editWordCounts.description > 100 ? 'error' : ''}
                className={styles.customInput}
              />
            </div>
          </div>

          <div>
            <div className={styles.modalItemsHeader}>
              <label style={{ fontWeight: 500 }}>{t('genAi.prompt.promptItems')} {t('genAi.prompt.maxCharsEach', { max: 300 })}</label>
              <Button type="dashed" icon={<PlusOutlined />} onClick={handleEditAddItem} size="small">
                {t('genAi.prompt.addItemBtn')}
              </Button>
            </div>
            <div className={styles.modalItemRow}>
              {editFormData.promptItems.map((item, index) => (
                <div key={index} className={styles.modalItemContent}>
                  <div className={styles.modalItemLabel}>{t('genAi.prompt.item', { index: index + 1 })} {t('genAi.prompt.charCount', { count: editWordCounts.items[index], max: 300 })} {editWordCounts.items[index] > 300 && <span style={{ color: 'red' }}>{t('genAi.prompt.exceeded')}</span>}</div>
                  <Input.TextArea
                    placeholder={t('genAi.prompt.enterItem', { index: index + 1 })}
                    value={item}
                    onChange={(e) => handleEditItemChange(index, e.target.value)}
                    style={{ width: '100%', height: '100px', resize: 'none' }}
                    status={editWordCounts.items[index] > 300 ? 'error' : ''}
                    className={styles.customInput}
                  />
                  {editFormData.promptItems.length > 1 && (
                    <MinusCircleOutlined 
                      onClick={() => handleEditRemoveItem(index)}
                      className={styles.removeIcon}
                      style={{ marginTop: 0, alignSelf: 'flex-start' }}
                    />
                  )}
                </div>
              ))}
            </div>
          </div>
        </Space>
      </Modal>
    </div>
  );
}

export default Prompts;
