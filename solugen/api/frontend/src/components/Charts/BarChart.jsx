// import React from "react";
// import PropTypes from "prop-types";
import { uniqueId } from "lodash";
// import { useState } from "react";
// import { useEffect } from "react";

// function BarChart(props) {
//   const chartId = uniqueId();
//   const [chart, setChart] = useState();
//   const initChart = () => {
//     const chart = new window.eds.BarChart({
//       element: document.getElementsByClassName(`histogram${chartId}`)[0],
//       data: {"series": []},
//       x: {
//         unit: "milliseconds",
//       },
//     });
//     setChart(chart);

//     chart.init();
//   };
//   const update = (data) => {
//     chart.draw(data);
//   };

//   useEffect(() => {
//     initChart();
//   }, []);

//   return <div className={`histogram${chartId}`}></div>;
// }

// BarChart.propTypes = {};

// export default BarChart;

import React, { Component, componentDidMount } from "react";

export default class BarChart extends Component {
  constructor(props) {
    super(props);
    this.state = { chartId: uniqueId(), chart: null };
  }
  initChart = () => {
    const { type } = this.props;
    this.chart = new window.eds[type]({
      element: document.getElementsByClassName(`histogram${this.chartId}`)[0],
      data: { series: [] },
      onSelect: (common) => {
        this.props.onSelect && this.props.onSelect(common);
      },
    });

    this.chart.init();
  };
  update = (data) => {
    this.chart.draw(data);
  };
  componentDidMount() {
    this.initChart();
  }
  render() {
    return <div className={`histogram${this.chartId}`}></div>;
  }
}
