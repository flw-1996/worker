import React from 'react';
import { Dropdown, MenuItem } from '@dsi/react-eds';
import { kiroclLlmList, ericAILlmList } from '../model';

const LlmSelector = ({ agentInterface, selectedLlm, onLlmChange, borderless }) => {
  const llmOptions = agentInterface === 'all'
    ? [...ericAILlmList, ...kiroclLlmList]
    : agentInterface === 'kirocli' ? kiroclLlmList : ericAILlmList;

  const getDisplayLabel = () => {
    const option = llmOptions.find(opt => opt.value === selectedLlm);
    return option?.label || selectedLlm || 'Select LLM';
  };

  return (
    <Dropdown label={getDisplayLabel()} className="llm-selector-dropdown" style={borderless ? { border: 'none', boxShadow: 'none', background: 'transparent', fontSize: '15px' } : {}}>
      {llmOptions.map(item => (
        <MenuItem
          key={item.value}
          value={item.value}
          active={selectedLlm === item.value}
          onClick={() => onLlmChange(item.value)}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 24, width: '100%' }}>
            <span>{item.label}</span>
            <span style={{ fontSize: 11, color: '#8c8c8c', whiteSpace: 'nowrap' }}>{(item.maxTokens / 1000).toFixed(0)}K</span>
          </div>
        </MenuItem>
      ))}
    </Dropdown>
  );
};

export default LlmSelector;
