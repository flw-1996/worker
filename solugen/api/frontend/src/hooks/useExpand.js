// src/hooks/useExpand.js
import { useState } from 'react';

const useExpand = (rowKey) => {
    const [expandedRowKeys, setExpandedRowKeys] = useState([]);

    const handleExpand = (expanded, row) => {
        if (expanded) {
            setExpandedRowKeys([...expandedRowKeys, row[rowKey]]);
        } else {
            setExpandedRowKeys(expandedRowKeys.filter(key => key !== row[rowKey]));
        }
    };

    return { expandedRowKeys, setExpandedRowKeys, handleExpand };
};

export default useExpand;