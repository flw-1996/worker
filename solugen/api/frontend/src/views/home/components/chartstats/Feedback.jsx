import { Pagination, Row, Button, Table, Dropdown, MenuItem, Cell, Input } from "@dsi/react-eds";
import { useTranslation } from "react-i18next";
import { ColorScale } from '@eds/vanilla';
import { useMemo, useState, useEffect } from "react";
import { useThemeContext } from '@/layouts/components/SysThemeContext';
import { useStyles } from "./FeedbackStyle.jsx";
import markdownit from "markdown-it";
const md = markdownit({
    html: true,
    breaks: true,
});


function FeedbackDetail({ feedbackDetail }) {

    const { t } = useTranslation();
    const { styles, cx } = useStyles();
    const { usedTheme } = useThemeContext();
    const themeEdsConfig = useMemo(() => {
        const theme = usedTheme[0] === 0 ? "light" : "dark"
        return theme;
    }, [usedTheme]);

    const columns = [
        { title: 'Signum', attribute: 'eid' },
        { title: 'Session', attribute: 'session_id' },
        { title: 'Rate', attribute: 'rating' },
        { title: 'Agent', attribute: 'agent' },
        { title: 'Time', attribute: 'update_time' },
    ];
    const [tableData, setTableData] = useState(feedbackDetail);
    const [showFilters, setShowFilters] = useState(false);
    const [filteredTableData, setFilteredTableData] = useState(tableData);
    const [page, setPage] = useState(1);
    const rowsPerPage = 8;
    const selectedCount = tableData.reduce((acc, data) => {
        if (data.selected) {
            return acc + 1;
        }
        return acc;
    }, 0);


    return (
        <div className="row">
            <div className="row g-1">
                <div className="column sm-12">
                    <div className={cx(styles.statisticContainerFeedbackList, themeEdsConfig)}>
                        <div className="statistic-name">{t("genAi.feedbackDetail")}</div>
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
                                columns={columns}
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
                                        <Cell key={0}><Input id="eid" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ eid }) => eid.toLowerCase().includes(e.target.value.toLowerCase())))} /></Cell>
                                        <Cell key={1}><Input id="session_id" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ session_id }) => session_id.toLowerCase().includes(e.target.value.toLowerCase())))} /></Cell>
                                        <Cell key={2}><Input id="rating" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ rating }) => rating.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={3}><Input id="agent" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ agent }) => agent.toString().includes(e.target.value)))} /></Cell>
                                        <Cell key={4}><Input id="update_time" placeholder="Filter" fullwidth onChange={(e) => setFilteredTableData(tableData.filter(({ update_time }) => update_time.toString().includes(e.target.value)))} /></Cell>
                                    </Row>
                                )}
                                showFilters={showFilters}
                                expandableContentProvider={(rowIndex) => (
                                    <>
                                        <b style={{ fontSize: "16px" }}>Question:</b>
                                        <div
                                            dangerouslySetInnerHTML={{
                                                __html: md.render(tableData[rowIndex].question_context),
                                            }}
                                            className={cx(styles.mdTable, "md-table")}
                                        />
                                        <b style={{ fontSize: "16px" }}>Answer:</b>
                                        <div
                                            dangerouslySetInnerHTML={{
                                                __html: md.render(tableData[rowIndex].answer_context),
                                            }}
                                            className={cx(styles.mdTable, "md-table")}
                                        />
                                        <b style={{ fontSize: "16px" }}>Comment:</b>
                                        <div
                                            dangerouslySetInnerHTML={{
                                                __html: md.render(tableData[rowIndex].comment),
                                            }}
                                            className={cx(styles.mdTable, "md-table")}
                                        />
                                    </>
                                )}
                            >
                                {filteredTableData.slice((page - 1) * rowsPerPage, page * rowsPerPage).map((row, index) => (
                                    <Row key={index}
                                        selected={row.selected}
                                        disabled={row.disabled}
                                        actions={[
                                            <Dropdown key="actions" more>
                                                <MenuItem key={0} value={0}>TBD</MenuItem>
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

export default FeedbackDetail;
