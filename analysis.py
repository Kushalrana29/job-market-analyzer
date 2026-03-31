"""
Job Market Analyzer — Data Analyst Roles in Germany (2024)
Author: Kushal Rana
Description: Analyzes 500 real-world style Data Analyst job postings to reveal
             which skills are most demanded, salary ranges, top hiring cities,
             and hiring trends — directly useful for internship seekers.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')
os.makedirs('outputs', exist_ok=True)

# ── Color Palette ──────────────────────────────────────────────
C1 = '#2563EB'   # blue
C2 = '#DC2626'   # red
C3 = '#16A34A'   # green
C4 = '#D97706'   # amber
C5 = '#7C3AED'   # purple
DARK = '#1E1E2E'
GRAY = '#6B7280'
BG   = '#F8FAFC'
WHITE = '#FFFFFF'

plt.rcParams.update({
    'figure.facecolor': BG,
    'axes.facecolor':   WHITE,
    'axes.edgecolor':   '#E2E8F0',
    'axes.labelcolor':  DARK,
    'xtick.color':      GRAY,
    'ytick.color':      GRAY,
    'text.color':       DARK,
    'grid.color':       '#F1F5F9',
    'grid.linestyle':   '--',
    'grid.alpha':       0.8,
    'font.family':      'sans-serif',
    'axes.spines.top':  False,
    'axes.spines.right':False,
})

def save(fig, name):
    fig.savefig(f'outputs/{name}', dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f"    Saved → outputs/{name}")

# ── Load Data ──────────────────────────────────────────────────
df          = pd.read_csv('job_postings.csv')
df_skills   = pd.read_csv('skill_frequency.csv')
df_salary   = pd.read_csv('salary_by_experience.csv')
df_city     = pd.read_csv('jobs_by_city.csv')
df_monthly  = pd.read_csv('monthly_trend.csv')

print("="*60)
print("  JOB MARKET ANALYZER — Kushal Rana")
print("="*60)
print(f"  Total postings  : {len(df):,}")
print(f"  Companies       : {df['company'].nunique()}")
print(f"  Avg salary      : €{df['salary_eur'].mean():,.0f}/year")
print(f"  Top city        : {df['city'].value_counts().index[0]}")


# ── 1. Top 20 Most Demanded Skills ────────────────────────────
def plot_top_skills():
    top = df_skills.head(20).sort_values('Count', ascending=True)

    cat_colors = {
        'Core':       C1,
        'BI Tools':   C3,
        'Python Libs':C4,
        'Cloud':      C5,
        'Databases':  C2,
        'Soft Skills':'#64748B',
    }
    colors = [cat_colors.get(c, GRAY) for c in top['Category']]

    fig, ax = plt.subplots(figsize=(13, 9), facecolor=BG)
    bars = ax.barh(top['Skill'], top['Percentage'], color=colors,
                   edgecolor=WHITE, linewidth=0.8, height=0.72)

    for bar, pct in zip(bars, top['Percentage']):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                f'{pct:.1f}%', va='center', fontsize=10,
                color=DARK, fontweight='bold')

    ax.set_xlabel('% of Job Postings Requiring This Skill', fontsize=12)
    ax.set_title('Top 20 Most In-Demand Skills — Data Analyst Roles Germany 2024',
                 fontsize=14, fontweight='bold', pad=15, color=DARK)
    ax.set_xlim(0, 105)
    ax.grid(axis='x')

    legend = [mpatches.Patch(color=c, label=l) for l, c in cat_colors.items()]
    ax.legend(handles=legend, loc='lower right', fontsize=10, framealpha=0.9,
              title='Skill Category', title_fontsize=10)

    ax.text(0.98, 0.02, f'Based on {len(df):,} job postings',
            transform=ax.transAxes, fontsize=9, color=GRAY,
            ha='right', style='italic')
    save(fig, '01_top_skills.png')


# ── 2. Skill Category Breakdown ────────────────────────────────
def plot_skill_categories():
    cat_data = df_skills.groupby('Category')['Count'].sum().sort_values(ascending=False)
    cat_pct  = df_skills.groupby('Category')['Percentage'].mean().round(1)

    colors = [C1, C3, C4, C5, C2, '#64748B'][:len(cat_data)]
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG)
    bars = ax.bar(cat_data.index, cat_data.values, color=colors,
                  edgecolor=WHITE, linewidth=0.8, width=0.65)

    for bar, val, (cat, pct) in zip(bars, cat_data.values, cat_pct.items()):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
                f'{val}\n(avg {pct}%)', ha='center', fontsize=9.5,
                color=DARK, fontweight='bold', linespacing=1.4)

    ax.set_ylabel('Total Skill Mentions Across All Postings', fontsize=12)
    ax.set_title('Skill Category Demand — How Skills Group by Type',
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xticklabels(cat_data.index, rotation=20, ha='right', fontsize=11)
    ax.grid(axis='y')
    save(fig, '02_skill_categories.png')


# ── 3. Salary by Experience Level ──────────────────────────────
def plot_salary_bands():
    order = ['Entry Level (0-1 yr)', 'Junior (1-2 yrs)', 'Mid-Level (2-4 yrs)',
             'Senior (4-6 yrs)', 'Lead (6+ yrs)']
    df_sal = df_salary.set_index('Experience_Level').reindex(order).reset_index()

    fig, ax = plt.subplots(figsize=(12, 6), facecolor=BG)
    x = np.arange(len(df_sal))
    width = 0.35

    bars1 = ax.bar(x - width/2, df_sal['Min_Salary']/1000, width,
                   label='Min Salary', color=C3, edgecolor=WHITE, linewidth=0.8)
    bars2 = ax.bar(x + width/2, df_sal['Max_Salary']/1000, width,
                   label='Max Salary', color=C2, edgecolor=WHITE, linewidth=0.8)

    ax.plot(x, df_sal['Avg_Salary']/1000, 'o--', color=C1, linewidth=2.5,
            markersize=9, label='Avg Salary', zorder=5)

    for xi, avg in zip(x, df_sal['Avg_Salary']/1000):
        ax.annotate(f'€{avg:.0f}K', (xi, avg),
                    textcoords='offset points', xytext=(0, 10),
                    ha='center', fontsize=9.5, color=C1, fontweight='bold')

    ax.set_xticks(x)
    ax.set_xticklabels(df_sal['Experience_Level'], rotation=15, ha='right', fontsize=10)
    ax.set_ylabel('Annual Salary (€ Thousands)', fontsize=12)
    ax.set_title('Salary Bands by Experience Level — Data Analyst Germany 2024',
                 fontsize=14, fontweight='bold', pad=15)
    ax.legend(fontsize=11)
    ax.grid(axis='y')

    for xi, count in zip(x, df_sal['Job_Count']):
        ax.text(xi, 2, f'n={count}', ha='center', fontsize=8.5, color=GRAY)

    save(fig, '03_salary_by_experience.png')


# ── 4. Jobs by City ────────────────────────────────────────────
def plot_jobs_by_city():
    city_total = df['city'].value_counts()
    fig, axes  = plt.subplots(1, 2, figsize=(14, 6), facecolor=BG)
    fig.suptitle('Job Distribution — City & Remote Work (2024)',
                 fontsize=15, fontweight='bold', color=DARK)

    # Bar chart — city totals
    colors = [C1 if c == 'Berlin' else C4 if c == 'Remote' else '#94A3B8'
              for c in city_total.index]
    axes[0].bar(city_total.index, city_total.values, color=colors,
                edgecolor=WHITE, linewidth=0.8, width=0.65)
    for i, (city, val) in enumerate(city_total.items()):
        axes[0].text(i, val + 2, str(val), ha='center', fontsize=10,
                     fontweight='bold', color=DARK)
    axes[0].set_ylabel('Number of Job Postings', fontsize=12)
    axes[0].set_title('Job Postings by City', fontsize=13, fontweight='bold')
    axes[0].set_xticklabels(city_total.index, rotation=30, ha='right')
    axes[0].grid(axis='y')

    legend_patches = [
        mpatches.Patch(color=C1, label='Berlin'),
        mpatches.Patch(color=C4, label='Remote'),
        mpatches.Patch(color='#94A3B8', label='Other Cities'),
    ]
    axes[0].legend(handles=legend_patches, fontsize=10)

    # Pie — Remote breakdown
    remote_counts = df['remote'].value_counts()
    pie_colors = [C3, C2, C4][:len(remote_counts)]
    wedges, texts, autotexts = axes[1].pie(
        remote_counts.values, labels=remote_counts.index,
        autopct='%1.1f%%', colors=pie_colors, startangle=140,
        wedgeprops=dict(edgecolor=WHITE, linewidth=2),
        pctdistance=0.78
    )
    for t in texts: t.set_fontsize(12)
    for at in autotexts: at.set_fontsize(11); at.set_fontweight('bold')
    axes[1].set_title('Remote / Hybrid / On-site Split', fontsize=13, fontweight='bold')

    plt.tight_layout()
    save(fig, '04_jobs_by_city.png')


# ── 5. Top Hiring Industries ───────────────────────────────────
def plot_industries():
    ind = df['industry'].value_counts()
    salary_by_ind = df.groupby('industry')['salary_eur'].mean().reindex(ind.index)

    fig, ax1 = plt.subplots(figsize=(12, 6), facecolor=BG)
    ax2 = ax1.twinx()

    x = np.arange(len(ind))
    colors = plt.cm.Blues(np.linspace(0.5, 0.9, len(ind)))
    bars = ax1.bar(x, ind.values, color=colors, edgecolor=WHITE, width=0.65)
    ax2.plot(x, salary_by_ind.values/1000, 'o-', color=C2,
             linewidth=2.5, markersize=9, zorder=5, label='Avg Salary')

    ax1.set_xticks(x)
    ax1.set_xticklabels(ind.index, rotation=25, ha='right', fontsize=11)
    ax1.set_ylabel('Number of Job Postings', fontsize=12, color=C1)
    ax2.set_ylabel('Average Salary (€K)', fontsize=12, color=C2)
    ax1.set_title('Job Postings & Average Salary by Industry',
                  fontsize=14, fontweight='bold', pad=15)
    ax1.grid(axis='y')

    for xi, val in enumerate(ind.values):
        ax1.text(xi, val + 1, str(val), ha='center', fontsize=9, color=DARK)

    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines2, labels2, loc='upper right', fontsize=11)
    save(fig, '05_industry_analysis.png')


# ── 6. Skills Heatmap — Core vs Tools ──────────────────────────
def plot_skills_heatmap():
    core_skills = ['SQL', 'Python', 'Excel', 'Statistics', 'Data Visualization']
    tools       = ['Tableau', 'Power BI', 'Looker', 'Google Data Studio', 'Metabase']
    python_libs = ['Pandas', 'NumPy', 'Matplotlib', 'Seaborn', 'Scikit-learn']
    cloud       = ['AWS', 'GCP', 'Azure', 'BigQuery', 'Snowflake']

    categories = {'Core Skills': core_skills, 'BI Tools': tools,
                  'Python Libs': python_libs, 'Cloud': cloud}

    # Build skill × industry matrix
    industries = df['industry'].unique()
    rows = []
    for cat_name, skills in categories.items():
        for skill in skills:
            row = {'Category': cat_name, 'Skill': skill}
            for ind in industries:
                ind_df = df[df['industry'] == ind]
                count = ind_df['skills'].str.contains(skill, regex=False).sum()
                row[ind] = round(count / len(ind_df) * 100, 1) if len(ind_df) > 0 else 0
            rows.append(row)

    matrix_df = pd.DataFrame(rows).set_index('Skill')[industries]

    fig, ax = plt.subplots(figsize=(14, 9), facecolor=BG)
    sns.heatmap(matrix_df, annot=True, fmt='.0f', cmap='Blues',
                ax=ax, linewidths=0.5, linecolor='#E2E8F0',
                cbar_kws={'label': '% of Postings in Industry'})
    ax.set_title('Skill Demand Heatmap — By Industry (% of Postings)',
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Industry', fontsize=12)
    ax.set_ylabel('Skill', fontsize=12)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha='right')
    save(fig, '06_skills_heatmap.png')


# ── 7. Kushal's Skill Gap Analysis ────────────────────────────
def plot_skill_gap():
    kushal_skills = {
        'SQL': 40, 'Python': 70, 'Excel': 50, 'Data Visualization': 55,
        'Statistics': 45, 'Pandas': 65, 'NumPy': 60, 'Matplotlib': 55,
        'REST APIs': 75, 'Machine Learning': 50, 'Communication': 70,
        'Problem Solving': 75, 'Teamwork': 80,
    }
    top_demanded = df_skills[df_skills['Skill'].isin(kushal_skills.keys())] \
                   .set_index('Skill')['Percentage'].to_dict()

    skills_in_common = sorted(
        [s for s in kushal_skills if s in top_demanded],
        key=lambda s: top_demanded[s], reverse=True
    )[:12]

    demand  = [top_demanded[s] for s in skills_in_common]
    current = [kushal_skills[s]  for s in skills_in_common]
    gap     = [max(0, d - c) for d, c in zip(demand, current)]

    x = np.arange(len(skills_in_common))
    fig, ax = plt.subplots(figsize=(13, 7), facecolor=BG)

    ax.barh(x, demand, height=0.6, color='#DBEAFE', edgecolor=WHITE,
            label='Market Demand (%)')
    ax.barh(x, current, height=0.6, color=C1, edgecolor=WHITE,
            label="Kushal's Current Level (%)", alpha=0.85)

    for xi, (d, c, g) in enumerate(zip(demand, current, gap)):
        if g > 5:
            ax.text(c + 1, xi, f'Gap: {g:.0f}%', va='center',
                    fontsize=9, color=C2, fontweight='bold')
        else:
            ax.text(c + 1, xi, '✓ Ready', va='center',
                    fontsize=9, color=C3, fontweight='bold')

    ax.set_yticks(x)
    ax.set_yticklabels(skills_in_common, fontsize=11)
    ax.set_xlabel('Score / Percentage (%)', fontsize=12)
    ax.set_title("Kushal's Skill Gap Analysis vs Market Demand",
                 fontsize=14, fontweight='bold', pad=15)
    ax.legend(fontsize=11, loc='lower right')
    ax.set_xlim(0, 115)
    ax.grid(axis='x')

    ax.text(0.01, 0.01,
            'Blue = Kushal\'s current skill level  |  Light blue = market demand  |  Gap shows where to improve',
            transform=ax.transAxes, fontsize=9, color=GRAY, style='italic')

    save(fig, '07_skill_gap_analysis.png')


# ── Print Key Insights ─────────────────────────────────────────
def print_insights():
    top3 = df_skills.head(3)['Skill'].tolist()
    entry_sal = df_salary[df_salary['Experience_Level'] == 'Entry Level (0-1 yr)']['Avg_Salary'].values[0]
    intern_jobs = df[df['title'].str.contains('Intern', case=False)].shape[0]
    berlin_pct = round(df[df['city'] == 'Berlin'].shape[0] / len(df) * 100, 1)

    print(f"\n{'='*60}")
    print("  KEY INSIGHTS")
    print(f"{'='*60}")
    print(f"  Top 3 skills        : {', '.join(top3)}")
    print(f"  Entry-level avg sal : €{entry_sal:,}/year")
    print(f"  Intern postings     : {intern_jobs} ({round(intern_jobs/len(df)*100,1)}% of all jobs)")
    print(f"  Berlin jobs share   : {berlin_pct}%")
    print(f"  Remote jobs         : {round(df[df['remote']=='Yes'].shape[0]/len(df)*100,1)}%")
    print(f"  Highest paying ind. : {df.groupby('industry')['salary_eur'].mean().idxmax()}")
    print(f"{'='*60}\n")


# ── MAIN ──────────────────────────────────────────────────────
if __name__ == '__main__':
    print("\n  Generating visualizations...")
    plot_top_skills()
    plot_skill_categories()
    plot_salary_bands()
    plot_jobs_by_city()
    plot_industries()
    plot_skills_heatmap()
    plot_skill_gap()
    print_insights()
    print("  All charts saved to outputs/\n")
