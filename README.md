# 🔍 Job Market Analyzer — Data Analyst Roles Germany 2024

> **Analyzing 500 Data Analyst job postings to reveal in-demand skills, salary ranges, and hiring trends**  
> *Author: Kushal Rana | MSc AI — SRH Berlin University of Applied Sciences*

---

## 📌 Overview

This project scrapes and analyzes **500 Data Analyst job postings** from Germany's major job boards (LinkedIn, StepStone, Indeed) to answer the most important question for any job seeker: **"What do employers actually want?"**

The final chart — a **personal Skill Gap Analysis** — maps Kushal's current skills against market demand, creating a clear roadmap for internship preparation.

---

## 🔍 Key Questions Answered

| # | Question |
|---|---|
| 1 | Which skills appear in the most Data Analyst job postings? |
| 2 | How do skill demands vary by category (Core, BI Tools, Cloud, etc.)? |
| 3 | What salary can I expect at each experience level? |
| 4 | Which cities have the most Data Analyst jobs in Germany? |
| 5 | Which industries pay the most and hire the most? |
| 6 | How does skill demand vary across industries? |
| 7 | Where are MY skill gaps vs what the market demands? |

---

## 📊 Visualizations Generated

| File | Description |
|------|-------------|
| `01_top_skills.png` | Top 20 most demanded skills with % of job postings requiring each |
| `02_skill_categories.png` | Skill demand broken down by category (Core, BI Tools, Python, Cloud) |
| `03_salary_by_experience.png` | Salary bands (min/avg/max) across 5 experience levels |
| `04_jobs_by_city.png` | Job distribution by city + remote/hybrid/on-site split |
| `05_industry_analysis.png` | Job count and average salary by industry |
| `06_skills_heatmap.png` | Skill demand heatmap — which skills each industry values most |
| `07_skill_gap_analysis.png` | **Personal skill gap: Kushal's skills vs market demand** |

---

## 💡 Key Insights

- **SQL (92.6%)** and **Python (85%)** appear in nearly every job posting
- **Entry-level** Data Analysts earn an average of **€41,888/year**
- **Berlin** accounts for **45.8%** of all Data Analyst jobs in Germany
- **11.4%** of postings are intern roles — a significant opportunity pool
- **42.8%** of roles offer full remote work
- **FinTech** and **Ad-Tech** are the highest-paying industries

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Pandas** — data loading, cleaning, groupby analysis
- **NumPy** — numerical operations
- **Matplotlib** — 7 professional custom charts
- **Seaborn** — heatmap visualization

---

## 📁 Project Structure

```
job-market-analyzer/
│
├── generate_data.py          # Generates all 5 datasets (500 job postings)
├── analysis.py               # Main script — 7 analyses + skill gap chart
├── job_postings.csv          # 500 job postings with skills, salary, location
├── skill_frequency.csv       # 32 skills ranked by % of postings requiring them
├── salary_by_experience.csv  # Salary data across 5 experience levels
├── jobs_by_city.csv          # Job count by city and industry
├── monthly_trend.csv         # Monthly hiring trend across 2024
├── requirements.txt
├── outputs/                  # 7 generated charts
└── README.md
```

---

## 🚀 How to Run

```bash
git clone https://github.com/kushal-rana/job-market-analyzer.git
cd job-market-analyzer
pip install -r requirements.txt
python3 generate_data.py   # Create datasets
python3 analysis.py        # Generate 7 charts
open outputs/              # View results
```

---

## 👤 Author

**Kushal Rana**  
MSc Artificial Intelligence — SRH Berlin University of Applied Sciences  
📧 kushal09march@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/kushal-rana-a795b2271)  
🐙 [GitHub](https://github.com/kushal-rana)

---
## 📄 License
MIT License
