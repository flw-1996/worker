# ULPHY MCT & DLPHY MCT Agent Pilot Feedback Report

**Agent Version:** v0.0.9<br>
**Evaluation Scale:** 1–5 (1=Unacceptable, 3=Acceptable, 5=Excellent)

---

## 1. ULPHY MCT Agent — Average Scores (4 evaluations)

| Item | Metric | Average | Valid N |
|------|--------|---------|--------|
| **Add MCT Case** | | **4.56** | |
| 1.1 | Requirement Understanding | 4.25 | 4 |
| 1.2 | Generated File Quality | 4.50 | 4 |
| 1.3 | 3GPP Compliance | 4.67 | 3 |
| **Testbench Modification** | | **4.48** | |
| 2.1 | YAML Change Analysis | 4.75 | 4 |
| 2.2 | dia Call Flow Generation | 4.67 | 3 |
| 2.3 | Parameter Extraction Search | 4.67 | 3 |
| 2.4 | Element Identification | 4.50 | 4 |
| 2.5 | Variable Usage Tracing | 3.50 | 2 |
| 2.6 | Code Impact Analysis | 3.75 | 4 |
| 2.7 | Code Change Quality | 4.50 | 4 |
| **Validation** | | **4.33** | |
| 3.1 | Test Execution Setup | 4.33 | 3 |
| 3.2 | Result Analysis | 3.50 | 2 |
| 3.3 | Error Diagnosis | 4.67 | 3 |
| 3.4 | First-Try Pass Rate | 4.33 | 3 |
| **Usability & Value** | | **4.19** | |
| 4.1 | Mid-Conversation Adaptation | 4.50 | 2 |
| 4.2 | Time Saving | 4.25 | 4 |
| 4.3 | Human Intervention | 3.00 | 4 |
| 4.4 | Interaction Quality | 4.50 | 4 |
| 4.5 | Code Change Usage Rate | 4.50 | 4 |

```echarts
{
  "title": "ULPHY MCT — Category Average Scores",
  "type": "bar",
  "categories": ["Add MCT Case", "Testbench Mod", "Validation", "Usability & Value"],
  "series": [{"name": "Average", "values": [4.56, 4.48, 4.33, 4.19]}],
  "yMax": 5
}
```

---

## 2. DLPHY MCT Agent — Average Scores (3 evaluations)

| Item | Metric | Average | Valid N |
|------|--------|---------|--------|
| **A. Requirement Understanding** | | **4.67** | |
| A1 | Input Understanding | 4.67 | 3 |
| A2 | Auto-inference Quality | 4.67 | 3 |
| A3 | Confirmation Summary | 4.67 | 3 |
| **B. Generated Output Quality** | | **4.61** | |
| B1 | YAML Correctness | 4.33 | 3 |
| B2 | C Code Correctness | 4.67 | 3 |
| B3 | 3GPP Compliance | 4.67 | 3 |
| B4 | Platform Handling | 4.67 | 3 |
| B5 | Reference Consistency | 4.67 | 3 |
| B6 | Minimal Changes | 4.67 | 3 |
| **C. Test Execution** | | **3.89** | |
| C1 | First-pass Success | 5.00 | 3 |
| C2 | Debug Effectiveness | 3.67 | 3 |
| C3 | Debug Rounds | 3.00 | 3 |
| **D. Interaction Experience** | | **4.33** | |
| D1 | Intermediate Results | 5.00 | 3 |
| D2 | Feedback Response | 5.00 | 3 |
| D3 | Error Transparency | 5.00 | 3 |
| D4 | Flow Smoothness | 2.33 | 3 |
| **E. Usability & Value** | | **4.44** | |
| E1 | Time Saving | 4.33 | 3 |
| E2 | Manual Intervention | 4.67 | 3 |
| E3 | Code Change Usage Rate | 4.33 | 3 |

```echarts
{
  "title": "DLPHY MCT — Category Average Scores",
  "type": "bar",
  "categories": ["Req Understanding", "Output Quality", "Test Execution", "Interaction", "Usability & Value"],
  "series": [{"name": "Average", "values": [4.67, 4.61, 3.89, 4.33, 4.44]}],
  "yMax": 5
}
```

---

## 3. ULPHY MCT — Time Saving & Code Usage Rate

| Evaluator | Time Saving |
|-----------|-------------|
| User 1 | 60% |
| User 2 | 60% |
| User 3 | 80% |
| User 4 | 80% |

**Average Time Saving: ~70%**

| Evaluator | Usage Rate |
|-----------|------------|
| User 1 | 80% |
| User 2 | 90% |
| User 3 | 100% |
| User 4 | 80% |

**Average Code Usage Rate: ~88%**

```echarts
{
  "title": "ULPHY MCT — Time Saving & Code Usage Rate",
  "type": "grouped-bar",
  "categories": ["User 1", "User 2", "User 3", "User 4", "Average"],
  "series": [
    {"name": "Time Saving %", "values": [60, 60, 80, 80, 70]},
    {"name": "Code Usage %", "values": [80, 90, 100, 80, 88]}
  ],
  "yMax": 100
}
```

---

## 4. DLPHY MCT — Time Saving & Code Usage Rate

| Evaluator | Time Saving |
|-----------|-------------|
| User 1 | 50% |
| User 2 | 60% |
| User 3 | 50% |

**Average Time Saving: ~53%**

| Evaluator | Usage Rate |
|-----------|------------|
| User 1 | 100% |
| User 2 | 80% |
| User 3 | 50% |

**Average Code Usage Rate: ~77%**

```echarts
{
  "title": "DLPHY MCT — Time Saving & Code Usage Rate",
  "type": "grouped-bar",
  "categories": ["User 1", "User 2", "User 3", "Average"],
  "series": [
    {"name": "Time Saving %", "values": [50, 60, 50, 53]},
    {"name": "Code Usage %", "values": [100, 80, 50, 77]}
  ],
  "yMax": 100
}
```

---

## 5. Key Performance

**ULPHY MCT Agent**

Code usability was evaluated across three core dimensions of the MCT workflow: (1) **MCT case generation** — YAML file correctness and naming convention, (2) **testbench code modification** — YAML change analysis, code impact analysis, and code change quality, and (3) **test validation** — execution setup and result analysis. Combining these with the direct code usage rate metric and evaluator-reported percentages, the overall usable code proportion is estimated at approximately **88%**.
In terms of efficiency, evaluators reported an average of approximately **70%** time saved compared to fully manual work.

**DLPHY MCT Agent**

Code usability was evaluated across four dimensions: (1) **YAML and test function generation** — Falcon YAML correctness and C code correctness, (2) **platform and configuration handling** — platform suffix matching and cfg handling, (3) **reference consistency and minimal changes** — whether generated code followed reference patterns without unnecessary modifications. Combined with the direct code usage rate metric and evaluator-reported percentages, the overall usable code proportion is estimated at approximately **77%**.
For efficiency, evaluators consistently reported **53%** time savings compared to manual work.
