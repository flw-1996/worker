import React from "react";
import PropTypes from "prop-types";
import { useState } from "react";
import { useCallback } from "react";
import { Button } from "@dsi/react-eds";
import { CreateNotification } from "@/components";
import { useTranslation } from "react-i18next";

function ExportButton(props) {
  const { t } = useTranslation();
  const { label, api, params } = props;
  const [loading, setLoading] = useState(false);

  const onExport = useCallback(() => {
    setLoading(true);
    api(params()).then(async (res) => {
      if (res && res.type) {
        if (res.type && res.type !== "application/json") {
          const blob = new Blob([res]);
          const elink = document.createElement("a");
          elink.download = res['input-filename'];
          elink.style.display = "none";
          elink.href = URL.createObjectURL(blob);
          document.body.appendChild(elink);
          elink.click();
          URL.revokeObjectURL(elink.href);
          document.body.removeChild(elink);
        } else {
          CreateNotification({
            title: "Error",
            description: "Export Fail",
            icon: "icon-fault",
            stripeColor: "red",
            timeout: 5000, // 5 seconds
          });
        }
      }
      setLoading(false);
    });
  }, []);

  return (
    <Button title={t("export")} primary icon="download-save" onClick={onExport} loading={loading}>
      {label}
    </Button>
  );
}

ExportButton.propTypes = {};

export default ExportButton;
