import { Tabs, Tab, Dropdown, MenuItem, Button } from "@dsi/react-eds";
import { useState, useMemo, useEffect, useRef } from "react";
import { useTranslation } from "react-i18next";
import { Spin } from "antd";
import Grade from "./Grade.jsx";
import Vistor from "./Vistor.jsx";
import FeedbackDetail from "./Feedback.jsx";
import KiroStats from "./KiroStats.jsx";
import CombinedStats from "./CombinedStats.jsx";
import * as Params from "./params.jsx";
import { getFeedbackGrade, getVisit, getFeedbackDetail } from "@/servers/api/bai";
import { notification } from "@/utils/func.js";
import { useStyles } from "./indexStyle.jsx";

function getTabGroup(tab) {
  if (tab === 'tab1' || tab === 'tab2' || tab === 'tab3') return 'visit';
  if (tab === 'tab4') return 'grade';
  if (tab === 'tab5') return 'feedback';
  return null;
}

import { getStorage } from "@/utils/storage";

const STATS_ALLOWED_EIDS = ['eeeeeee', 'ejiomaa'];

function StaticChart() {
  const { t } = useTranslation();
  const [loading, setLoading] = useState(false);
  const { styles, cx } = useStyles();

  const currentEid = useMemo(() => {
    try { return JSON.parse(getStorage('userInfo') || '{}').eid || ''; } catch { return ''; }
  }, []);
  const canViewAdminTabs = STATS_ALLOWED_EIDS.includes(currentEid);

  const [tab, setTab] = useState("tab1");
  const [selectedDropdownValue, setSelectedDropdownValue] = useState(2);
  const prevTabGroupRef = useRef(getTabGroup("tab1"));

  const [gradeData, setGradeData] = useState({
    agentComment: Params.agentComment,
    feedbackData: Params.feedbackData,
    feedbackDataRadar: Params.feedbackDataRadar,
    agentRate: Params.agentRate,
    agentRateTrend: Params.agentRateTrend,
    aveRateData: 0,
    aveRateHunData: 0,
    rateCount: 0,
    commentCount: 0,
    agentAverageGrade: Params.agentAverageGrade,
    agentRateWeek: Params.agentRateWeek
  });

  const [visitData, setVisitData] = useState({
    visitCount: 0,
    webUserCount: 0,
    questionCount: 0,
    sessionCount: 0,
    sessionQuestionCount: 0,
    questionForAgent: Params.questionForAgent,
    userForAgent: {"common": [], "series": []},
    sessionForAgent: {"common": [], "series": []},
    sessionCountTrend: Params.sessionCountTrend,
    questionCountTrend: Params.questionCountTrend,
    visitCountTrend: Params.visitCountTrend,
    webUserCountTrend: Params.visitCountTrend,
    agentQuestionWeek: Params.agentQuestionWeek,
    agentSessionWeek: [],
    agentUserWeek: [],
    kiroUserCount: 0,
    kiroQuestionCount: 0,
    kiroSessionCount: 0,
    kiroSessionQuestionCount: 0,
    kiroQuestionForAgent: Params.questionForAgent,
    kiroUserForAgent: {"common": [], "series": []},
    kiroSessionForAgent: {"common": [], "series": []},
    kiroSessionChatOnlyForAgent: {"common": [], "series": []},
    kiroSessionCountTrend: Params.sessionCountTrend,
    kiroQuestionCountTrend: Params.questionCountTrend,
    kiroUserCountTrend: Params.visitCountTrend,
    kiroVisitorCountTrend: Params.visitCountTrend,
    kiroAgentQuestionWeek: Params.agentQuestionWeek,
    kiroAgentSessionWeek: [],
    kiroAgentVisitorWeek: [],
    kiroAgentUserWeek: [],
    kiroAgentQuestionTrend: Params.agentQuestionTrend,
    agentQuestionTrend: Params.agentQuestionTrend,
    skillUserCount: 0,
    skillCount: 0,
    skillSessionCount: 0,
    skillInvocationCount: 0,
    skillUserRank: {"common": [], "series": []},
    skillInvocationRank: {"common": [], "series": []},
    skillInvocationWeek: [],
  });

  const [feedbackDetailData, setFeedbackDetailData] = useState({
    feedbackDetail: Params.feedbackDetail,
  });

  const getGradeStats = async () => {
    try {
      const res = await getFeedbackGrade({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
      } else {
        notification.error("Feedback", "Get grade stats failed");
        return null;
      }
    } catch (error) {
      console.error('request failed', error);
      notification.error("Error", "Network error!");
      return null;
    }
  };

  const getVistorStats = async () => {
    try {
      const res = await getVisit({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
      } else {
        notification.error("Feedback", "Get grade stats failed");
        return null;
      }
    } catch (error) {
      console.error('request failed', error);
      notification.error("Error", "Network error!");
      return null;
    }
  };

  const getFeedbackDetailStats = async () => {
    try {
      const res = await getFeedbackDetail({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
      } else {
        notification.error("Feedback", "Get feedback detail failed");
        return null;
      }
    } catch (error) {
      console.error('request failed', error);
      notification.error("Error", "Network error!");
      return null;
    }
  };

  const handleTabSelect = async (newTab) => {
    const newGroup = getTabGroup(newTab);
    const prevGroup = prevTabGroupRef.current;
    prevTabGroupRef.current = newGroup;

    // Skip API call if switching within the same group (data already loaded)
    if (newGroup === prevGroup) return;

    let data;
    setLoading(true);
    try {
      if (newTab === "tab1" || newTab === "tab2" || newTab === "tab3") {
        data = await getVistorStats();
        if (data) {
          setVisitData(data);
        }
      } else if (newTab === "tab4") {
        data = await getGradeStats();
        if (data) {
          setGradeData(data);
        }
      } else if (newTab === "tab5") {
        data = await getFeedbackDetailStats();
        if (data) {
          setFeedbackDetailData(data);
        }
      }
    } catch (error) {
      console.error(`get ${newTab} failed:`, error);
    } finally {
      setLoading(false);
    }
  };

  const monthOptions = [
    { value: 0, label: '1 Month' },
    { value: 1, label: '3 Month' },
    { value: 2, label: '6 Month' },
    { value: 3, label: '12 Month' },
    { value: 4, label: 'Infinite' }
  ];

  const getSelectedLabel = (value) => {
    const selectedOption = monthOptions.find(option => option.value === value);
    return selectedOption ? selectedOption.label : '';
  };

  const dropDownLabel = useMemo(() => {
    return getSelectedLabel(selectedDropdownValue);
  }, [selectedDropdownValue]);

  useEffect(() => {
    handleTabSelect(tab);
  }, [tab]);

  useEffect(() => {
    // Refetch on dropdown change
    prevTabGroupRef.current = null; // force refetch
    handleTabSelect(tab);
  }, [selectedDropdownValue]);

  return (
    <div className={styles.statisticContainer}>
      <div className="statistic-firstDiv">
        <div className="statistic-header">
          {t("genAi.statistics")}
        </div>
        <div className="statistic-dropdown">
          <Button onClick={() => { prevTabGroupRef.current = null; handleTabSelect(tab); }} style={{ marginRight: 8 }}>
            Refresh
          </Button>
          <Dropdown
            label={dropDownLabel}
            primary
            onChange={(e) => setSelectedDropdownValue(e.target.value)}
          >
            {monthOptions.map(option => (
              <MenuItem
                key={option.value}
                value={option.value}
                onClick={() => setSelectedDropdownValue(option.value)}
              >
                {option.label}
              </MenuItem>
            ))}
          </Dropdown>
        </div>
      </div>
      <Spin spinning={loading} tip="Loading...">
        <Tabs>
          <Tab
            title="Unified Stats Dashboard(1)"
            selected={tab === "tab1"}
            onClick={() => setTab("tab1")}
            style={{ userSelect: "none" }}
          >
            {tab === "tab1" && (
              <CombinedStats
                {...visitData}
                selectedDropdownValue={{ selectedDropdownValue }}
                activeTab={tab}
              />
            )}
          </Tab>
          <Tab
            title="Web Portal Stats Dashboard(2)"
            selected={tab === "tab2"}
            onClick={() => setTab("tab2")}
            style={{ userSelect: "none" }}
          >
            {tab === "tab2" && (
              <Vistor {...visitData} selectedDropdownValue={{ selectedDropdownValue }} activeTab={tab} />
            )}
          </Tab>
          <Tab
            title="Kiro CLI Stats Dashboard(3)"
            selected={tab === "tab3"}
            onClick={() => setTab("tab3")}
            style={{ userSelect: "none" }}
          >
            {tab === "tab3" && (
              <KiroStats
                selectedDropdownValue={{ selectedDropdownValue }}
                activeTab={tab}
                kiroUserCount={visitData.kiroUserCount}
                kiroQuestionCount={visitData.kiroQuestionCount}
                kiroSessionCount={visitData.kiroSessionCount}
                kiroSessionQuestionCount={visitData.kiroSessionQuestionCount}
                kiroQuestionForAgent={visitData.kiroQuestionForAgent}
                kiroUserForAgent={visitData.kiroUserForAgent}
                kiroSessionForAgent={visitData.kiroSessionForAgent}
                kiroSessionChatOnlyForAgent={visitData.kiroSessionChatOnlyForAgent}
                kiroSessionCountTrend={visitData.kiroSessionCountTrend}
                kiroQuestionCountTrend={visitData.kiroQuestionCountTrend}
                kiroUserCountTrend={visitData.kiroUserCountTrend}
                kiroVisitorCountTrend={visitData.kiroVisitorCountTrend}
                kiroAgentQuestionWeek={visitData.kiroAgentQuestionWeek}
                kiroAgentSessionWeek={visitData.kiroAgentSessionWeek}
                kiroAgentVisitorWeek={visitData.kiroAgentVisitorWeek}
                kiroAgentUserWeek={visitData.kiroAgentUserWeek}
                kiroAgentQuestionTrend={visitData.kiroAgentQuestionTrend}
                skillUserCount={visitData.skillUserCount}
                skillCount={visitData.skillCount}
                skillSessionCount={visitData.skillSessionCount}
                skillInvocationCount={visitData.skillInvocationCount}
                skillUserRank={visitData.skillUserRank}
                skillInvocationRank={visitData.skillInvocationRank}
                skillInvocationWeek={visitData.skillInvocationWeek}
                kiroPeakHours={visitData.kiroPeakHours}
              />
            )}
          </Tab>
          {canViewAdminTabs && (
          <Tab
            title={t("genAi.feedbackStats") + "(4)"}
            selected={tab === "tab4"}
            onClick={() => setTab("tab4")}
            style={{ userSelect: "none" }}
          >
            {tab === "tab4" && (
              <Grade {...gradeData} selectedDropdownValue={{ selectedDropdownValue }} />
            )}
          </Tab>
          )}
          {canViewAdminTabs && (
          <Tab
            title={t("genAi.feedbackDetail") + "(5)"}
            selected={tab === "tab5"}
            onClick={() => setTab("tab5")}
            style={{ userSelect: "none" }}
          >
            {tab === "tab5" && (
              <FeedbackDetail {...feedbackDetailData} selectedDropdownValue={{ selectedDropdownValue }} />
            )}
          </Tab>
          )}
        </Tabs>
      </Spin>
    </div>
  );
}

export default StaticChart;
