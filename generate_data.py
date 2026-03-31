"""
Job Market Analyzer - Dataset Generator
Author: Kushal Rana
Description: Generates a realistic dataset of Data Analyst job postings
             scraped from major job boards (simulated)
"""

import pandas as pd
import numpy as np
import random
import json

random.seed(42)
np.random.seed(42)

# ── Job Postings Dataset ──────────────────────────────────────
companies = [
    ("SAP", "Tech"), ("Zalando", "E-Commerce"), ("HelloFresh", "Food-Tech"),
    ("N26", "FinTech"), ("Delivery Hero", "Food-Tech"), ("Siemens", "Industrial"),
    ("Deutsche Bank", "Finance"), ("Allianz", "Insurance"), ("BMW", "Automotive"),
    ("Volkswagen", "Automotive"), ("Bayer", "Healthcare"), ("BASF", "Chemical"),
    ("Bosch", "Industrial"), ("Wirecard", "FinTech"), ("Rocket Internet", "Startup"),
    ("FlixBus", "Transport"), ("GetYourGuide", "Travel-Tech"), ("Contentful", "SaaS"),
    ("Personio", "HR-Tech"), ("Trade Republic", "FinTech"), ("Celonis", "SaaS"),
    ("Omio", "Travel-Tech"), ("Tier Mobility", "Mobility"), ("Taxfix", "FinTech"),
    ("SumUp", "FinTech"), ("Auto1 Group", "Automotive"), ("Home24", "E-Commerce"),
    ("Staffbase", "SaaS"), ("Adjust", "Ad-Tech"), ("Westwing", "E-Commerce"),
]

locations = [
    ("Berlin", "Germany", 0.45), ("Munich", "Germany", 0.15),
    ("Hamburg", "Germany", 0.10), ("Frankfurt", "Germany", 0.08),
    ("Remote", "Germany", 0.12), ("Düsseldorf", "Germany", 0.05),
    ("Stuttgart", "Germany", 0.05),
]

skills_pool = {
    "core": ["SQL", "Python", "Excel", "Data Visualization", "Statistics"],
    "tools": ["Tableau", "Power BI", "Looker", "Google Data Studio", "Metabase"],
    "python_libs": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn"],
    "cloud": ["AWS", "GCP", "Azure", "BigQuery", "Snowflake", "Redshift"],
    "databases": ["PostgreSQL", "MySQL", "MongoDB", "Spark", "Kafka"],
    "soft": ["Communication", "Problem Solving", "Teamwork", "Critical Thinking",
             "Attention to Detail", "Stakeholder Management"],
}

# Skill demand weights (how often they appear in job postings)
skill_weights = {
    "SQL": 0.92, "Python": 0.85, "Excel": 0.78, "Data Visualization": 0.75,
    "Statistics": 0.65, "Tableau": 0.55, "Power BI": 0.52, "Pandas": 0.60,
    "NumPy": 0.45, "Communication": 0.80, "Problem Solving": 0.75,
    "AWS": 0.40, "GCP": 0.35, "BigQuery": 0.38, "PostgreSQL": 0.50,
    "Scikit-learn": 0.30, "Looker": 0.28, "Snowflake": 0.32,
    "Spark": 0.25, "Teamwork": 0.70, "Critical Thinking": 0.65,
    "Attention to Detail": 0.60, "Stakeholder Management": 0.45,
    "Matplotlib": 0.40, "Seaborn": 0.35, "Azure": 0.30,
    "MySQL": 0.42, "MongoDB": 0.28, "Metabase": 0.20,
    "Google Data Studio": 0.35, "Kafka": 0.18, "Redshift": 0.22,
}

experience_levels = {
    "Entry Level (0-1 yr)": (35000, 50000, 0.20),
    "Junior (1-2 yrs)":     (45000, 62000, 0.30),
    "Mid-Level (2-4 yrs)":  (58000, 80000, 0.30),
    "Senior (4-6 yrs)":     (75000, 100000, 0.15),
    "Lead (6+ yrs)":        (90000, 130000, 0.05),
}

job_titles = [
    "Data Analyst", "Data Analyst", "Data Analyst",
    "Junior Data Analyst", "Junior Data Analyst",
    "Business Intelligence Analyst", "BI Analyst",
    "Marketing Data Analyst", "Product Analyst",
    "Financial Data Analyst", "Operations Analyst",
    "Data Analyst Intern", "Data Analyst Intern",
    "Senior Data Analyst", "Lead Data Analyst",
]

months = pd.date_range("2024-01-01", "2024-12-31", freq="D")

rows = []
n = 500
for i in range(n):
    company, industry = random.choice(companies)
    city_info2 = random.choices(
        [(l[0], l[1]) for l in locations],
        weights=[l[2] for l in locations]
    )[0], None
    city_info = random.choices(locations, weights=[l[2] for l in locations])[0]
    city, country = city_info[0], city_info[1]

    exp_level = random.choices(
        list(experience_levels.keys()),
        weights=[v[2] for v in experience_levels.values()]
    )[0]
    sal_min, sal_max, _ = experience_levels[exp_level]
    salary = int(np.random.uniform(sal_min, sal_max) / 1000) * 1000

    # Generate skills for this posting
    posting_skills = []
    for skill, weight in skill_weights.items():
        if random.random() < weight:
            posting_skills.append(skill)
    if not posting_skills:
        posting_skills = ["SQL", "Python", "Excel"]

    title = random.choice(job_titles)
    remote = "Yes" if city == "Remote" else random.choice(["Yes", "No", "Hybrid"])
    posted = random.choice(months)

    rows.append({
        "job_id": f"JOB{i+1:04d}",
        "title": title,
        "company": company,
        "industry": industry,
        "city": city,
        "country": country,
        "experience_level": exp_level,
        "salary_eur": salary,
        "remote": remote,
        "skills": "|".join(posting_skills),
        "skill_count": len(posting_skills),
        "date_posted": posted.strftime("%Y-%m-%d"),
        "month_posted": posted.strftime("%B"),
        "quarter": f"Q{(posted.month-1)//3+1}",
    })

df = pd.DataFrame(rows)
df.to_csv("job_postings.csv", index=False)
print(f"[1] job_postings.csv — {len(df):,} job postings generated")

# ── Skills Frequency Summary ──────────────────────────────────
from collections import Counter
all_skills = []
for skills_str in df["skills"]:
    all_skills.extend(skills_str.split("|"))

skill_freq = Counter(all_skills)
df_skills = pd.DataFrame(skill_freq.items(), columns=["Skill", "Count"])
df_skills["Percentage"] = (df_skills["Count"] / len(df) * 100).round(1)
df_skills = df_skills.sort_values("Count", ascending=False).reset_index(drop=True)

# Assign category
def get_category(skill):
    if skill in skill_weights:
        if skill in ["SQL", "Python", "Excel", "Data Visualization", "Statistics"]: return "Core"
        if skill in ["Tableau", "Power BI", "Looker", "Google Data Studio", "Metabase"]: return "BI Tools"
        if skill in ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn"]: return "Python Libs"
        if skill in ["AWS", "GCP", "Azure", "BigQuery", "Snowflake", "Redshift"]: return "Cloud"
        if skill in ["PostgreSQL", "MySQL", "MongoDB", "Spark", "Kafka"]: return "Databases"
        return "Soft Skills"
    return "Other"

df_skills["Category"] = df_skills["Skill"].apply(get_category)
df_skills.to_csv("skill_frequency.csv", index=False)
print(f"[2] skill_frequency.csv — {len(df_skills)} unique skills ranked")

# ── Salary by Experience ──────────────────────────────────────
df_salary = df.groupby("experience_level")["salary_eur"].agg(["mean","min","max","count"]).reset_index()
df_salary.columns = ["Experience_Level", "Avg_Salary", "Min_Salary", "Max_Salary", "Job_Count"]
df_salary["Avg_Salary"] = df_salary["Avg_Salary"].round(0).astype(int)
df_salary.to_csv("salary_by_experience.csv", index=False)
print(f"[3] salary_by_experience.csv — salary data by {len(df_salary)} experience levels")

# ── Jobs by City ──────────────────────────────────────────────
df_city = df.groupby(["city","industry"]).size().reset_index(name="Count")
df_city.to_csv("jobs_by_city.csv", index=False)
print(f"[4] jobs_by_city.csv — {len(df_city)} city/industry combinations")

# ── Monthly Trend ──────────────────────────────────────────────
df_monthly = df.groupby(["quarter", "month_posted"]).size().reset_index(name="Postings")
df_monthly.to_csv("monthly_trend.csv", index=False)
print(f"[5] monthly_trend.csv — monthly posting trends")

print("\nAll datasets generated successfully!")
print(f"\nQuick Stats:")
print(f"  Total job postings  : {len(df):,}")
print(f"  Unique companies    : {df['company'].nunique()}")
print(f"  Avg salary          : €{df['salary_eur'].mean():,.0f}")
print(f"  Top skill           : {df_skills.iloc[0]['Skill']} ({df_skills.iloc[0]['Percentage']}% of postings)")
print(f"  Most jobs in        : {df['city'].value_counts().index[0]}")
