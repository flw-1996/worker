import React, { useState, useMemo, useImperativeHandle, forwardRef } from 'react';
import { Button, Modal, Avatar, Tooltip } from 'antd';
import { useTranslation } from 'react-i18next';
import { useStyles } from './style.jsx';
import { agentMap as defaultAgentMap } from '../model';

const AgentSelector = forwardRef(({ 
  agents = [], 
  prompts = [],
  selectedAgent,
  selectedPrompt,
  onAgentChange,
  onPromptChange,
  backendAgentName = 'Agent' 
}, ref) => {
  const { t } = useTranslation();
  const { styles, cx } = useStyles();
  const [promptModalVisible, setPromptModalVisible] = useState(false);
  const [agentModalVisible, setAgentModalVisible] = useState(false);

  const filteredAgents = useMemo(() => 
    defaultAgentMap.filter(item => 
      !item.xtermOnly && agents.some(agent => agent.name === item.backend)
    ),
    [agents]
  );

  const handleAgentSelect = (agent) => {
    onAgentChange(agent.frontend);
    setAgentModalVisible(false);
  };

  useImperativeHandle(ref, () => ({
    openPromptModal: () => setPromptModalVisible(true),
    openAgentModal: () => setAgentModalVisible(true),
  }));
  const promptDisplayName = selectedPrompt ? selectedPrompt.name : t('genAi.prompt', 'Prompt');
  const agentDisplayName = backendAgentName || 'Agent';

  return (
    <div className={cx(styles.agentSelectorWrapper)}>
      {/* Prompt Button */}
      <Button
        className={`mindInsight${selectedPrompt ? ' active-selector' : ''}`}
        title={promptDisplayName}
        icon={<i className="icon icon-document"></i>}
        onClick={() => setPromptModalVisible(true)}
      >
        {promptDisplayName}
      </Button>

      {/* Agent Button */}
      <Button
        className={`mindInsight${!selectedPrompt ? ' active-selector' : ''}`}
        title={agentDisplayName}
        icon={<i className="icon icon-robot-head"></i>}
        onClick={() => setAgentModalVisible(true)}
      >
        {agentDisplayName}
      </Button>

      {/* Prompt Modal */}
      <Modal
        title={t('genAi.selectPrompt', 'Select Prompt')}
        open={promptModalVisible}
        onCancel={() => setPromptModalVisible(false)}
        footer={null}
        width={600}
        className={cx(styles.agentModal)}
      >
        <div className={cx(styles.tabContent, styles.agentGrid)}>
          {prompts.map((prompt) => (
            <Tooltip
              key={`prompt-${prompt.id}`}
              title={
                <div>
                  <div className={cx(styles.tooltipTitle)}>{prompt.name}</div>
                  {prompt.description && <div className={cx(styles.tooltipDescription)}>{prompt.description}</div>}
                  <div className={cx(styles.tooltipPrompt)}>{prompt.content}</div>
                </div>
              }
              placement="right"
              mouseEnterDelay={1}
              styles={{ root: { maxWidth: '700px' } }}
            >
              <div
                className={`agent-card${selectedPrompt?.id === prompt.id ? ' selected' : ''}`}
                onClick={() => { onPromptChange?.(prompt); setPromptModalVisible(false); }}
              >
                <div className="card-header" />
                <div className="card-body">
                  <div className="card-meta">
                    <Avatar className="card-avatar" style={{ backgroundColor: '#52c41a' }}>
                      {prompt.name.substring(0, 2).toUpperCase()}
                    </Avatar>
                    <div className="card-content">
                      <div className="card-title">{prompt.name}</div>
                      <div className={cx('card-description', styles.promptDescription)}>
                        {prompt.description?.substring(0, 100) || prompt.content?.substring(0, 100) || 'No description'}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </Tooltip>
          ))}
        </div>
      </Modal>

      {/* Agent Modal */}
      <Modal
        title={t('genAi.selectAgent', 'Select Agent')}
        open={agentModalVisible}
        onCancel={() => setAgentModalVisible(false)}
        footer={null}
        width={600}
        className={cx(styles.agentModal)}
      >
        <div className={cx(styles.tabContent, styles.agentGrid)}>
          {filteredAgents.map((item) => {
            const matchedAgent = agents.find(agent => agent.name === item.backend);
            return (
              <Tooltip
                key={item.frontend}
                title={
                  <div>
                    <div className={cx(styles.tooltipTitle)}>{item.backend}</div>
                    {matchedAgent?.description && (
                      <div className={cx(styles.tooltipDescription)} dangerouslySetInnerHTML={{ __html: matchedAgent.description }} />
                    )}
                  </div>
                }
                placement="right"
                mouseEnterDelay={1}
                styles={{ root: { maxWidth: '400px' } }}
              >
                <div
                  className={`agent-card`}
                  onClick={() => handleAgentSelect(item)}
                >
                  <div className="card-header" />
                  <div className="card-body">
                    <div className="card-meta">
                      <Avatar className="card-avatar">
                        {item.backend.split(' ')[0]}
                      </Avatar>
                      <div className="card-content">
                        <div className="card-title">{item.backend}</div>
                        <div className="card-description"
                             dangerouslySetInnerHTML={{
                               __html: matchedAgent?.description?.substring(0, 60) + '...' || 'No description'
                             }}
                        />
                      </div>
                    </div>
                  </div>
                </div>
              </Tooltip>
            );
          })}
        </div>
      </Modal>
    </div>
  );
});

export default AgentSelector;
