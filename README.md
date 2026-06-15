# Part 2: RFM Segmentation & Retention Strategy
## D2C Customer Churn Intelligence Capstone

---

## Overview

This repository contains Part 2 of the D2C Customer Churn Capstone. Customers are segmented using RFM (Recency, Frequency, Monetary) scores combined with four additional behavioural signals, and actionable retention strategies are designed for each segment.

**Dataset snapshot date:** 2025-09-30 | **Customers:** 2,400 | **Overall churn rate:** 46.96%

---

## Repository Structure

```
part2/
├── rfm_segmentation.ipynb     # Full segmentation notebook
├── segments.csv               # Customer-level segment assignments
├── retention_strategy.md      # Segment-wise retention recommendations
├── manual_review_cases.md     # 10 edge-case customers with reasoned decisions
├── requirements.txt
├── charts/
│   ├── 01_segment_distribution.png
│   ├── 02_rfm_scatter.png
│   ├── 03_segment_heatmap.png
│   ├── 04_rfm_score_by_segment.png
│   └── 05_non_rfm_signals.png
└── README.md
```

---

## Setup Instructions

```bash
pip install -r requirements.txt
```

Place the dataset at `../d2c_data/` (relative to this repo). Then:

```bash
jupyter notebook rfm_segmentation.ipynb
```

---

## Segments Created

| Segment | Count | Churn Rate | Avg Spend (180d) | Priority |
|---------|-------|-----------|-----------------|----------|
| Champions | 236 | 8% | ₹2,907 | Protect |
| Loyal Customers | 561 | 21% | ₹1,678 | Retain |
| New Customers | 417 | 23% | ₹734 | Onboard |
| High-Value Unhappy | 72 | 51% | ₹2,422 | Rescue |
| At-Risk | 438 | 76% | ₹1,182 | Win-back urgently |
| Casual Buyers | 354 | 67% | ₹588 | Low-cost engagement |
| Dormant | 320 | 91% | ₹22 | Single re-engagement attempt |
| Discount-Sensitive | 2 | 100% | ₹369 | Monitor |

---

## Non-RFM Signals Used

1. **Support ticket count & average sentiment** — identifies unhappy customers regardless of spending level
2. **Return rate** — flags product dissatisfaction that spend data alone misses
3. **Web/app activity** (sessions, last visit) — measures current engagement
4. **Campaign history & CRM manual priority** — incorporates existing business intelligence

---

## Key Output Files

| File | Description |
|------|-------------|
| `segments.csv` | customer_id, segment_name, RFM scores, recency, frequency, monetary, return_rate, ticket_count, sessions_30d, churn_next_60d |
| `retention_strategy.md` | Per-segment behaviour analysis, retention action, budget prioritisation |
| `manual_review_cases.md` | 10 specific customers with non-obvious retention decisions, backed by data |
