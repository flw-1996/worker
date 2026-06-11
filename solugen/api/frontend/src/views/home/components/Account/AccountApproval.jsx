import { Pagination, Row, Button, Table, Dropdown, MenuItem, Cell, Input } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { approveAccountById, deleteAccountById } from "@/servers/api/bai";
import { useMemo, useState, useEffect } from "react";
import { notification } from "@/utils/func.js";
import { useCommonStore } from "#/useCommonStore";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { useStyles } from "./AccountApprovalStyle.jsx";



function AccountApproval({ accountApproval, selectedDropdownValue }) {
    const { eid, username } = useCommonStore();
    const { t } = useTranslation();
    const { styles, cx } = useStyles();
    const { usedTheme } = useThemeContext();
    const themeEdsConfig = useMemo(() => {
        const theme = usedTheme[0] === 0 ? "light" : "dark"
        return theme;
    }, [usedTheme]);

    const columns = [
        { title: 'ID', attribute: 'id', width: '60px' },
        { title: 'Signum', attribute: 'eid', width: '100px' },
        { title: 'Name', attribute: 'user_name', width: '120px' },
        { title: 'Email', attribute: 'email', width: '150px' },
        { title: 'Group', attribute: 'solu_group', width: '100px' },
        { title: 'Application Time', attribute: 'create_time', width: '150px' },
        { title: 'Update Time', attribute: 'update_time', width: '150px' },
        { title: 'Approver', attribute: 'approver', width: '120px' },
    ];
    const [tableData, setTableData] = useState(accountApproval);
    const [showFilters, setShowFilters] = useState(false);
    const [filteredTableData, setFilteredTableData] = useState(tableData);
    const [sortConfig, setSortConfig] = useState({ key: null, direction: 'asc' });

    const handleSort = (attribute) => {
        const direction = sortConfig.key === attribute && sortConfig.direction === 'asc' ? 'desc' : 'asc';
        setSortConfig({ key: attribute, direction });
    };

    const getSortedData = () => {
        if (!Array.isArray(tableData)) return [];
        let sortedData = [...tableData];
        if (sortConfig.key) {
            sortedData.sort((a, b) => {
                let aVal = a[sortConfig.key];
                let bVal = b[sortConfig.key];
                
                if (aVal == null) aVal = '';
                if (bVal == null) bVal = '';
                
                aVal = aVal.toString().toLowerCase();
                bVal = bVal.toString().toLowerCase();
                
                if (aVal < bVal) {
                    return sortConfig.direction === 'asc' ? -1 : 1;
                }
                if (aVal > bVal) {
                    return sortConfig.direction === 'asc' ? 1 : -1;
                }
                return 0;
            });
        }
        return sortedData;
    };

    useEffect(() => {
        setFilteredTableData(getSortedData());
    }, [tableData, sortConfig]);
    const [page, setPage] = useState(1);
    const rowsPerPage = 8;

    const selectedCount = useMemo(() => {
        return tableData.reduce((acc, data) => {
            if (data.selected) {
                return acc + 1;
            }
            return acc;
        }, 0);
    }, [tableData]);

    const approveThisAccount = async (idx) => {
        try {
            const res = await approveAccountById({ idx, selectedDropdownValue, approver:username });
            if (res.code === 200) {
                setTableData(Array.isArray(res.data) ? res.data : []);
            } else {
                notification.error("Feedback", "Get account that waiting for approval failed");
                return null;
            }
        } catch (error) {
            console.error('request failed', error);
            notification.error("Error", "Network error!");
            return null;
        }
    };

    const deleteThisAccount = async (idx) => {
        try {
            const res = await deleteAccountById({ idx, selectedDropdownValue, getApprovalData:true, approver:username });
            if (res.code === 200) {
                setTableData(Array.isArray(res.data) ? res.data : []);
            } else {
                notification.error("Feedback", "Delete account that waiting for approval failed");
                return null;
            }
        } catch (error) {
            console.error('request failed', error);
            notification.error("Error", "Network error!");
            return null;
        }
    };

    return (
        <div className="row">
            <div className="row g-1">
                <div className="column sm-12">
                    <div className={cx(styles.statisticContainerFeedbackList, themeEdsConfig)}>
                        <div className="statistic-name">{t("genAi.accountApproval")}</div>
                        <div className="feedback-list">
                            <div className="table-top">
                                <div className="table-top-left">
                                    <div className="table-info">
                                        <span>{(page - 1) * rowsPerPage + 1} - {Math.min(page * rowsPerPage, tableData.length)} of</span>
                                        <span> {tableData.length} items</span>
                                        <span>{selectedCount > 0 && ` | ${selectedCount} selected`}</span>
                                    </div>
                                </div>
                                <div className="table-top-right">
                                    <div className="table-buttons">
                                        <Button
                                            icon={showFilters ? 'filter' : 'filter-off'}
                                            onClick={() => setShowFilters(!showFilters)}
                                        >
                                            Filter
                                        </Button>
                                    </div>
                                </div>
                            </div>
                            <Table
                                id="multi-select-table"
                                className={styles.mdTable}
                                columns={columns.map(col => ({
                                    ...col,
                                    title: (
                                        <span 
                                            style={{ cursor: 'pointer', userSelect: 'none' }}
                                            onClick={() => handleSort(col.attribute)}
                                        >
                                            {col.title}
                                            {sortConfig.key === col.attribute && (
                                                <span style={{ marginLeft: '4px' }}>
                                                    {sortConfig.direction === 'asc' ? '↑' : '↓'}
                                                </span>
                                            )}
                                        </span>
                                    )
                                }))}
                                multiSelect={false}
                                rowActions
                                onSelect={(selectedRows) => {
                                    const startIndex = (page - 1) * rowsPerPage;
                                    const endIndex = page * rowsPerPage;
                                    const selectedRowsOffset = selectedRows.map((index) => index + ((page - 1) * rowsPerPage));
                                    setTableData(tableData.map((data, index) => {
                                        if (index >= startIndex && index < endIndex) {
                                            return {
                                                ...data,
                                                selected: selectedRowsOffset.includes(index),
                                                key: data.id || `row-${index}`
                                            };
                                        }
                                        return {
                                            ...data,
                                            key: data.id || `row-${index}`
                                        };
                                    }));
                                }}
                                filters={(
                                    <Row>
                                        <Cell key={7}><Input id="id" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ id }) => id.toLowerCase().includes(e.target.value.toLowerCase())))} /></Cell>
                                        <Cell key={0}><Input id="eid" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ eid }) => eid.toLowerCase().includes(e.target.value.toLowerCase())))} /></Cell>
                                        <Cell key={2}><Input id="user_name" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ user_name }) => user_name.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={1}><Input id="email" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ email }) => email.toLowerCase().includes(e.target.value.toLowerCase())))} /></Cell>
                                        <Cell key={3}><Input id="solu_group" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ solu_group }) => solu_group.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={4}><Input id="create_time" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ create_time }) => create_time.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={5}><Input id="update_time" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ update_time }) => update_time.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={6}><Input id="approver" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ approver }) => approver.toString().includes(e.target.value)))} /></Cell>
                                    </Row>
                                )}
                                showFilters={showFilters}
                            >
                                {filteredTableData.slice((page - 1) * rowsPerPage, page * rowsPerPage).map((row, index) => (
                                    <Row key={index}
                                        selected={row.selected}
                                        disabled={row.disabled}
                                        actions={[
                                            <Dropdown key="actions" more>
                                                <MenuItem key={0} value={0} id={row.id}
                                                    onClick={() => approveThisAccount(row.id)}
                                                >Approve
                                                </MenuItem>
                                                <MenuItem key={1} value={1} id={row.id}
                                                    onClick={() => deleteThisAccount(row.id)}
                                                >Delete
                                                </MenuItem>
                                                {/*
                                                <MenuItem key={1} value={1}>Action 2</MenuItem>
                                                <MenuItem key={2} value={2}>Action 3</MenuItem>*/}
                                            </Dropdown>,
                                        ]}
                                    >
                                        {columns.map(({ attribute }, idx) => (<Cell key={idx}>{row[attribute]}</Cell>))}
                                    </Row>
                                ))}
                            </Table>
                            <Pagination
                                numPages={Math.ceil(filteredTableData.length / rowsPerPage)}
                                selectedPage={page}
                                onPaginationChangePage={setPage}
                            />
                        </div>
                    </div>
                </div>
            </div>
        </div>
    )
}

export default AccountApproval;
