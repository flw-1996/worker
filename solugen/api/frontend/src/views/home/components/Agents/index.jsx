import { Avatar, Card, Modal, Divider, Input } from "antd";
import { ExpandAltOutlined, MessageOutlined, SearchOutlined } from '@ant-design/icons';
import { useTranslation } from "react-i18next";
import { useState } from "react";
import { useStyles } from "@/views/home/components/Agents/style.jsx";
import { useTheme } from 'antd-style';
import { agentMap } from "@/views/home/components/Search/model";

const _xtermOnlyNames = new Set(agentMap.filter(a => a.xtermOnly).map(a => a.backend));
const _agentMapBackends = new Set(agentMap.map(a => a.backend));



const { Meta } = Card;

function Agents({ onHandleJump, agents }) {
  const { t } = useTranslation();
  const { styles, cx } = useStyles();
  const token = useTheme();
  const [modalVisible, setModalVisible] = useState(false);
  const [selectedAgent, setSelectedAgent] = useState(null);
  const [searchText, setSearchText] = useState('');

  const handleExpandClick = (agent) => {
    setSelectedAgent(agent);
    setModalVisible(true);
  };

  const handleJump = (agent) => {
    onHandleJump("agent", agent);
  };

  const getInitials = (name) => {
    return name
      .split(' ')
      .map(word => word.charAt(0))
      .join('')
      .substring(0, 2)
      .toUpperCase();
  };

  const cardLabels = ['ALPHA', 'BETA', 'GAMMA', 'DELTA', 'EPSILON', 'ZETA', 'ETA', 'THETA'];

  const visibleAgents = agents
    .filter(a => !_xtermOnlyNames.has(a.name) && _agentMapBackends.has(a.name))
    .filter(a => {
      if (!searchText) return true;
      const q = searchText.toLowerCase();
      const avatarText = a.name.replace(/Agent/gi, '').trim();
      return (
        (a.fullName || a.name || '').toLowerCase().includes(q) ||
        (a.description || '').toLowerCase().includes(q) ||
        (a.introduction || '').toLowerCase().includes(q) ||
        avatarText.toLowerCase().includes(q)
      );
    });

  return (
    <div className={styles.agentContainer}>
      <div className="agent-header">
        <span style={{ flexShrink: 0 }}>{t("genAi.agents")}</span>
        <Input
          prefix={<SearchOutlined style={{ color: '#888' }} />}
          placeholder={t("genAi.searchAgents")}
          allowClear
          value={searchText}
          onChange={e => setSearchText(e.target.value)}
          style={{ width: 220 }}
        />
      </div>
      <div className="agent-flex">
        {visibleAgents.map((agent, index) => (
          <Card
            key={agent.id}
            hoverable
            cover={<div className="card-header" />}
          >
            <div style={{ display: 'flex', flexDirection: 'column', minHeight: '120px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
                <Avatar 
                  className={styles.avatar}
                  size={52}
                  style={{ flexShrink: 0 }}
                >
                  {agent.avatar || agent.name.replace(/Agent/gi, '').trim()}
                </Avatar>
                <div style={{ flex: 1, minWidth: 0 }}>
                  <div style={{ fontSize: '15px', fontWeight: 500, marginBottom: '4px', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', color: token.colorTextDefineAgentName }}>
                    {agent.fullName || agent.name}
                  </div>
                </div>
              </div>
              <div 
                style={{
                  flex: 1,
                  maxHeight: '66px',
                  overflow: 'hidden',
                  textOverflow: 'ellipsis',
                  fontSize: '12px',
                  lineHeight: 1.7,
                  paddingLeft: '68px',
                  marginTop: '6px',
                  color: token.colorTextDefineAgentDesc
                }}
              >
                {agent.introduction || agent.description?.substring(0, 90) + '...'}
              </div>
              <Divider style={{ position: 'absolute', bottom: '47px', left: '5%', right: '5%', width: '90%', margin: 0, opacity: 0.5, minWidth: 'unset' }} />
            </div>
            <div className="card-label">{agent.releaseTime || cardLabels[index % cardLabels.length]}</div>
            <div className="card-public-label">{agent.visibility || 'Public'}</div>
            <div className="floating-actions">
              <div 
                className="floating-btn"
                onClick={(e) => { 
                  e.stopPropagation();
                  handleJump(agent.key_word);
                }}
              >
                <MessageOutlined />
              </div>
              <div 
                className="floating-btn"
                onClick={(e) => {
                  e.stopPropagation();
                  handleExpandClick(agent);
                }}
              >
                <ExpandAltOutlined />
              </div>
            </div>
          </Card>
        ))}

      </div>
      
      <Modal
        title={null}
        open={modalVisible}
        onCancel={() => setModalVisible(false)}
        footer={null}
        width={600}
      >
        {selectedAgent && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
              <Avatar 
                className={styles.avatar}
                size={64}
              >
                {selectedAgent.avatar || selectedAgent.name.replace(/Agent/gi, '').trim()}
              </Avatar>
              <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
                <h3 style={{ margin: 0 }}>{selectedAgent.fullName || selectedAgent.name}</h3>
                {selectedAgent.releaseTime && (
                  <div style={{ fontSize: '13px', color: '#888', marginTop: '4px' }}>{selectedAgent.releaseTime}</div>
                )}
              </div>
            </div>
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '4px' }}>✍️ Author:</div>
                <div>{selectedAgent.author || 'N/A'}</div>
              </div>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '4px' }}>📝 Description:</div>
                <div dangerouslySetInnerHTML={{ __html: selectedAgent.description }} />
              </div>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '4px' }}>👨‍💻 Developer:</div>
                <div>{selectedAgent.developer || 'N/A'}</div>
              </div>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '4px' }}>🤝 Contributor:</div>
                <div>{selectedAgent.contributor || 'N/A'}</div>
              </div>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '4px' }}>📦 Status:</div>
                <div>
                  {selectedAgent.visibility === 'Public' ? (
                    <span>Public - Fully operational and ready for use</span>
                  ) : (
                    <span>Develop - Under development, may have issues. Please use the rate button below answers if you encounter any problems.</span>
                  )}
                </div>
              </div>
            </div>
          </div>
        )}
      </Modal>
    </div>
  );
}


{/*
  <div className="agentContainer-item" key={agent.id}>
                  <div className="panel-header">
                      <div className="panel-title">
                        <Avatar style={{ backgroundColor: '#87d068',marginRight:"5px" }} size={40}>{agent.name.split(' ')[0]}</Avatar>
                        <div className="panel-title-text">{agent.name}</div>
                      </div>
                      <div className="panel-title-right-icon" onClick={()=>{ handleJump(agent.key_word)}}>
                        <i className="icon icon-message-contact-us"></i>
                      </div>
                  </div>
                   <div className="panel-body">
                      {agent.description}
                   </div>
              </div>
*/}

export default Agents;
