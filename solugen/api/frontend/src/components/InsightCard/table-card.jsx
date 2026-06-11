import React, { useRef, useEffect, useImperativeHandle, forwardRef } from 'react';
import './style.less';
import PageQueryTable from "@/components/common/PageQueryTable";
import { useActivate, useUnactivate } from 'react-activation';

const TableCard = forwardRef((props, ref) => {
    const {
        title,
        useExport = false,
        exportData = () => { },
        columns = [],
        fetchData = () => { },
        rowKey = "id",
    } = props;

    const tableRef = useRef();
    const containerRef = useRef(null);
    const bottomRef = useRef(null);

    const query = (params) => {
        tableRef.current?.query(params);
    };

    const clear = () => {
        tableRef.current?.clear();
    };

    useImperativeHandle(ref, () => ({
        query,
        clear
    }));

    const setTableHeight = () => {
        const container = containerRef.current;
        const bottom = bottomRef.current;
        if (container && bottom) {
            const containerHeight = container.offsetHeight;
            const topHeight = container.querySelector('.insight-table-card-top').offsetHeight;
            const bottomHeight = containerHeight - topHeight;
            bottom.style.height = `${bottomHeight}px`;
        }
    };

    useEffect(() => {
        setTableHeight();
        window.addEventListener('resize', setTableHeight);
        return () => {
            window.removeEventListener('resize', setTableHeight);
        };
    }, []);

    useActivate(() => {
        setTableHeight();
    });

    return (
        <div ref={containerRef} className="insight-table-card">
            <div className="insight-table-card-top">
                <div className="insight-table-card-top-title"> {title}</div>
                {useExport && (
                    <div className="insight-table-card-top-extra" onClick={exportData}>
                        <div className='icon icon-download-save' />
                    </div>
                )}
            </div>
            <div ref={bottomRef} className="insight-table-card-bottom">
                <div style={{ height: 'calc(100 % - 1px)', overflowY: 'auto' }}>
                    <PageQueryTable
                        ref={tableRef}
                        size={'small'}
                        columns={columns}
                        fetchData={fetchData}
                        rowKey={rowKey}
                    />
                </div>
            </div>
        </div>
    );
});

export default TableCard;
