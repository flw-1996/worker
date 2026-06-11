
import { Tabs, Tab, Dropdown, MenuItem } from "@dsi/react-eds";
import { useState, useMemo, useEffect } from "react";
import { useTranslation } from "react-i18next";
import AccountApproval from "./AccountApproval.jsx";
import AccountAll from "./AccountAll.jsx";
import AccountSso from "./AccountSso.jsx";
import AccountNotification from "./AccountNotification.jsx";
import * as Params from "./Params.jsx";
import { getAccountPending, getAccountAll, getAccountSso } from "@/servers/api/bai";
import { notification } from "@/utils/func.js";
import { Loading } from "@dsi/react-eds";
import { useStyles } from "./indexStyle.jsx";

function AccountMg() {
  const { t } = useTranslation();
  const [loading, setLoading] = useState(false);
  const { styles, cx } = useStyles();

  const [tab, setTab] = useState("tab1")
  const [selectedDropdownValue, setSelectedDropdownValue] = useState(3);

  const [accountApproveData, setAccountApproveData] = useState({
    accountApproval: Params.accountApproval,
  });

  const [accountAllData, setAccountAllData] = useState({
    accountAll: Params.accountAll,
  });

  const [accountSsoData, setAccountSsoData] = useState({
    accountSso: Params.accountSso,
  });


  const getAccountApproveData = async () => {
    try {
      const res = await getAccountPending({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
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
  const getAccountAllData = async () => {
    try {
      const res = await getAccountAll({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
      } else {
        notification.error("Feedback", "Get all account failed");
        return null;
      }
    } catch (error) {
      console.error('request failed', error);
      notification.error("Error", "Network error!");
      return null;
    }
  };

  const getAccountSsoData = async () => {
    try {
      const res = await getAccountSso({ selectedDropdownValue });
      if (res.code === 200) {
        return res.data;
      } else {
        notification.error("Feedback", "Get SSO account failed");
        return null;
      }
    } catch (error) {
      console.error('request failed', error);
      notification.error("Error", "Network error!");
      return null;
    }
  };

  const handleTabSelect = async (tab) => {
    let data;
    setLoading(true);
    try {
      if (tab === "tab1") {
        data = await getAccountApproveData();
        if (data) {
          setAccountApproveData(data);
        }
      } else if (tab === "tab2") {
        data = await getAccountAllData();
        if (data) {
          setAccountAllData(data);
        }
      } else if (tab === "tab3") {
        data = await getAccountSsoData();
        if (data) {
          setAccountSsoData(data);
        }
      }
    } catch (error) {
      console.error(`get ${tab} failed:`, error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    handleTabSelect(tab);
  }, [selectedDropdownValue, tab]);

  const monthOptions = [
    { value: 0, label: '1 Month' },
    { value: 1, label: '3 Month' },
    { value: 2, label: '6 Month' },
    { value: 3, label: '12 Month' },
    { value: 4, label: 'Infinite Month' }
  ];
  const getSelectedLabel = (value) => {
    const selectedOption = monthOptions.find(option => option.value === value);
    return selectedOption ? selectedOption.label : '';
  };

  const dropDownLabel = useMemo(() => {
    return getSelectedLabel(selectedDropdownValue);
  }, [selectedDropdownValue]);

  return (
    <div className={styles.statisticContainer}>
      <div className="statistic-firstDiv">
        <div className="statistic-header">
          {t("genAi.accountMg")}
        </div>
        <div className="statistic-dropdown">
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
      <Tabs>
        <Tab
          title={t("genAi.accountApproval")}
          selected={tab === "tab1"}
          onClick={() => { setTab("tab1"); }}
          style={{ userSelect: "none" }}
        >
          {loading ? (<Loading className={cx(styles.loading, "loadingId")}/>) : <AccountApproval {...accountApproveData} selectedDropdownValue={selectedDropdownValue} />}

        </Tab>
        <Tab
          title={t("genAi.accountAll")}
          selected={tab === "tab2"}
          onClick={() => { setTab("tab2"); }}
          style={{ userSelect: "none" }}
        >
          {loading ? (<Loading className={cx(styles.loading, "loadingId")}/>) : <AccountAll {...accountAllData} selectedDropdownValue={selectedDropdownValue} />}

        </Tab>
        <Tab
          title={t("genAi.accountSso")}
          selected={tab === "tab3"}
          onClick={() => { setTab("tab3"); }}
          style={{ userSelect: "none" }}
        >
          {loading ? (<Loading className={cx(styles.loading, "loadingId")}/>) : <AccountSso {...accountSsoData} selectedDropdownValue={selectedDropdownValue} />}

        </Tab>
        <Tab
          title={t("genAi.accountNotification")}
          selected={tab === "tab4"}
          onClick={() => { setTab("tab4"); }}
          style={{ userSelect: "none" }}
        >
          <AccountNotification />
        </Tab>
      </Tabs>
    </div >
  )
}

export default AccountMg;