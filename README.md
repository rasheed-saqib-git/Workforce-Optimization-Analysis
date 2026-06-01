# 🚀 Enterprise Workforce Optimization & Attrition Analytics Pipeline

## 📌 Project Overview
This repository contains a production-grade, end-to-end data engineering and descriptive analytics pipeline designed to evaluate corporate workforce data, isolate employee attrition vectors, and automatically flag operational bottlenecks. 

By engineering multi-variable friction models, this project shifts raw data into proactive, actionable business intelligence for HR executives and operations leaders.

---

## 💡 Key Business & Strategic Insights

Our algorithmic audit successfully scanned the organization and uncovered critical, targeted insights:
* **The Overwork Crisis:** The **Engineering (201.28 hrs/mo)** and **Marketing (203.67 hrs/mo)** departments have crossed maximum capacity safety limits, triggering automatic high-priority retention alerts.
* **The Friction Catalyst:** While baseline corporate attrition remains remarkably healthy at ~5%, employees operating within the **High Friction Zone (Overworked >220 monthly hours AND Underpaid <$5,000/mo)** experience a catastrophic turnover rate exceeding **60%**.
* **Strategic Recommendation:** Executive leadership should transition away from sweeping, company-wide retention initiatives. Instead, capital allocations should be immediately directed toward targeted salary adjustments and resource balancing within the Engineering and Marketing subdivisions.

---

## 🎨 Executive Reporting Dashboard
The automated reporting pipeline generates and exports crisp, high-definition data products for non-technical stakeholders:

![Workforce Analytics Dashboard](reports/workforce_attrition_dashboard.png)

---

## 🛠️ Tech Stack & Pipeline Architecture
* **Language & Runtime:** Python 3.13 (Isolated Virtual Environment)
* **Core Analytics Framework:** Pandas, NumPy
* **Data Visualization Suite:** Matplotlib, Seaborn
* **Development Interface:** Jupyter Notebooks & VS Code

### 📂 Repository Structure
```text
├── data/
│   └── raw/                    # Ingested workforce database snapshots
├── reports/
│   └── workforce_attrition_dashboard.png  # Auto-generated visual data product
├── 01_workforce_analysis.ipynb # Interactive EDA and prototyping sandbox
├── data_generator.py          # Synthetic corporate simulation engine
├── run_pipeline.py            # Automated master deployment execution script
├── requirements.txt           # Documented project dependencies
└── .gitignore                 # Environment file exclusions
