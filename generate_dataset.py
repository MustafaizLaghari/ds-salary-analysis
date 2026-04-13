"""
Data Science Salary Dataset Generator & Analyzer

Generates a realistic dataset of 2,000 data science job records based on
real-world salary ranges, then performs exploratory data analysis and
exports clean CSVs ready for Tableau visualization.
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

np.random.seed(42)
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(OUTPUT_DIR, exist_ok=True)

N_RECORDS = 2000

# ── Reference Data ───────────────────────────────────────────────────────────
JOB_TITLES = {
    "Data Analyst": {"base": 65000, "std": 15000, "weight": 0.20},
    "Data Scientist": {"base": 95000, "std": 20000, "weight": 0.22},
    "Data Engineer": {"base": 105000, "std": 22000, "weight": 0.15},
    "ML Engineer": {"base": 120000, "std": 25000, "weight": 0.12},
    "Business Analyst": {"base": 60000, "std": 12000, "weight": 0.10},
    "Analytics Engineer": {"base": 100000, "std": 18000, "weight": 0.06},
    "AI Research Scientist": {"base": 140000, "std": 30000, "weight": 0.05},
    "BI Developer": {"base": 75000, "std": 14000, "weight": 0.05},
    "MLOps Engineer": {"base": 115000, "std": 22000, "weight": 0.03},
    "NLP Engineer": {"base": 125000, "std": 25000, "weight": 0.02},
}

EXPERIENCE_LEVELS = {
    "Entry": {"multiplier": 0.70, "weight": 0.25},
    "Mid": {"multiplier": 1.00, "weight": 0.35},
    "Senior": {"multiplier": 1.35, "weight": 0.25},
    "Lead": {"multiplier": 1.60, "weight": 0.10},
    "Executive": {"multiplier": 2.00, "weight": 0.05},
}

COMPANY_SIZES = {
    "Startup (1-50)": {"multiplier": 0.85, "weight": 0.15},
    "Small (51-200)": {"multiplier": 0.92, "weight": 0.20},
    "Medium (201-1000)": {"multiplier": 1.00, "weight": 0.25},
    "Large (1001-5000)": {"multiplier": 1.08, "weight": 0.22},
    "Enterprise (5000+)": {"multiplier": 1.15, "weight": 0.18},
}

INDUSTRIES = {
    "Technology": {"multiplier": 1.15, "weight": 0.30},
    "Finance": {"multiplier": 1.20, "weight": 0.18},
    "Healthcare": {"multiplier": 1.00, "weight": 0.12},
    "E-Commerce": {"multiplier": 1.05, "weight": 0.10},
    "Consulting": {"multiplier": 0.95, "weight": 0.08},
    "Education": {"multiplier": 0.80, "weight": 0.05},
    "Government": {"multiplier": 0.85, "weight": 0.05},
    "Manufacturing": {"multiplier": 0.90, "weight": 0.04},
    "Media": {"multiplier": 0.95, "weight": 0.04},
    "Telecom": {"multiplier": 1.02, "weight": 0.04},
}

LOCATIONS = {
    "San Francisco, CA": {"multiplier": 1.40, "weight": 0.12},
    "New York, NY": {"multiplier": 1.30, "weight": 0.12},
    "Seattle, WA": {"multiplier": 1.25, "weight": 0.08},
    "Austin, TX": {"multiplier": 1.05, "weight": 0.07},
    "Boston, MA": {"multiplier": 1.20, "weight": 0.06},
    "Los Angeles, CA": {"multiplier": 1.15, "weight": 0.06},
    "Chicago, IL": {"multiplier": 1.05, "weight": 0.05},
    "Denver, CO": {"multiplier": 1.05, "weight": 0.05},
    "Washington, DC": {"multiplier": 1.15, "weight": 0.05},
    "Atlanta, GA": {"multiplier": 1.00, "weight": 0.04},
    "Dallas, TX": {"multiplier": 1.00, "weight": 0.04},
    "Miami, FL": {"multiplier": 0.95, "weight": 0.03},
    "Portland, OR": {"multiplier": 1.05, "weight": 0.03},
    "Minneapolis, MN": {"multiplier": 0.95, "weight": 0.03},
    "Remote": {"multiplier": 1.10, "weight": 0.17},
}

WORK_SETTINGS = ["On-site", "Hybrid", "Remote"]
WORK_SETTING_WEIGHTS = [0.30, 0.40, 0.30]

EDUCATION_LEVELS = {
    "Bachelor's": {"multiplier": 1.00, "weight": 0.35},
    "Master's": {"multiplier": 1.12, "weight": 0.40},
    "PhD": {"multiplier": 1.25, "weight": 0.15},
    "Associate's": {"multiplier": 0.85, "weight": 0.05},
    "Bootcamp": {"multiplier": 0.90, "weight": 0.05},
}

SKILLS = [
    "Python", "R", "SQL", "Tableau", "Power BI", "Excel", "Spark",
    "TensorFlow", "PyTorch", "Scikit-learn", "AWS", "Azure", "GCP",
    "Docker", "Kubernetes", "Git", "Hadoop", "Airflow", "dbt",
    "Snowflake", "Databricks", "Looker", "SAS", "MATLAB", "Julia",
]


# ── Data Generation ──────────────────────────────────────────────────────────
def weighted_choice(options_dict):
    """Select from a dict where each value has a 'weight' key."""
    names = list(options_dict.keys())
    weights = [options_dict[n]["weight"] for n in names]
    return np.random.choice(names, p=weights)


def generate_salary(job_title, exp_level, company_size, industry, location, education):
    """Calculate a realistic salary based on multiple factors."""
    base = JOB_TITLES[job_title]["base"]
    std = JOB_TITLES[job_title]["std"]

    salary = np.random.normal(base, std)
    salary *= EXPERIENCE_LEVELS[exp_level]["multiplier"]
    salary *= COMPANY_SIZES[company_size]["multiplier"]
    salary *= INDUSTRIES[industry]["multiplier"]
    salary *= LOCATIONS[location]["multiplier"]
    salary *= EDUCATION_LEVELS[education]["multiplier"]

    # Add some noise
    salary *= np.random.uniform(0.95, 1.05)

    return max(35000, round(salary / 1000) * 1000)


def generate_dataset():
    """Generate the full synthetic dataset."""
    print(f"Generating {N_RECORDS} job records...")

    records = []
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2026, 3, 31)
    date_range = (end_date - start_date).days

    for i in range(N_RECORDS):
        job_title = weighted_choice(JOB_TITLES)
        exp_level = weighted_choice(EXPERIENCE_LEVELS)
        company_size = weighted_choice(COMPANY_SIZES)
        industry = weighted_choice(INDUSTRIES)
        location = weighted_choice(LOCATIONS)
        education = weighted_choice(EDUCATION_LEVELS)
        work_setting = np.random.choice(WORK_SETTINGS, p=WORK_SETTING_WEIGHTS)

        salary = generate_salary(
            job_title, exp_level, company_size, industry, location, education
        )

        # Random posting date
        posting_date = start_date + timedelta(days=np.random.randint(0, date_range))
        year = posting_date.year

        # Number of skills (correlated with experience)
        exp_skill_map = {"Entry": 3, "Mid": 5, "Senior": 7, "Lead": 8, "Executive": 6}
        n_skills = min(
            len(SKILLS),
            max(2, int(np.random.normal(exp_skill_map[exp_level], 1.5)))
        )
        selected_skills = list(np.random.choice(SKILLS, size=n_skills, replace=False))

        # Years of experience
        exp_years_map = {"Entry": (0, 2), "Mid": (3, 5), "Senior": (6, 10), "Lead": (8, 15), "Executive": (12, 25)}
        yoe_range = exp_years_map[exp_level]
        years_of_exp = np.random.randint(yoe_range[0], yoe_range[1] + 1)

        # Satisfaction score (slightly correlated with salary)
        base_satisfaction = 3.0 + (salary - 60000) / 200000
        satisfaction = round(min(5.0, max(1.0, np.random.normal(base_satisfaction, 0.6))), 1)

        records.append({
            "job_id": f"JOB-{i+1:04d}",
            "job_title": job_title,
            "experience_level": exp_level,
            "years_of_experience": years_of_exp,
            "education": education,
            "salary_usd": salary,
            "company_size": company_size,
            "industry": industry,
            "location": location,
            "work_setting": work_setting,
            "posting_date": posting_date.strftime("%Y-%m-%d"),
            "posting_year": year,
            "skills": ", ".join(selected_skills),
            "num_skills": n_skills,
            "satisfaction_score": satisfaction,
        })

    df = pd.DataFrame(records)
    print(f"Generated {len(df)} records with {len(df.columns)} columns.")
    return df


# ── Analysis & Export ────────────────────────────────────────────────────────
def analyze_and_export(df: pd.DataFrame):
    """Perform analysis and export multiple CSVs for Tableau."""

    # 1. Main dataset
    main_path = os.path.join(OUTPUT_DIR, "ds_salaries_main.csv")
    df.to_csv(main_path, index=False)
    print(f"Exported: {main_path}")

    # 2. Salary by job title and experience
    salary_by_role = (
        df.groupby(["job_title", "experience_level"])
        .agg(
            avg_salary=("salary_usd", "mean"),
            median_salary=("salary_usd", "median"),
            min_salary=("salary_usd", "min"),
            max_salary=("salary_usd", "max"),
            count=("salary_usd", "count"),
        )
        .round(0)
        .reset_index()
    )
    path = os.path.join(OUTPUT_DIR, "salary_by_role_experience.csv")
    salary_by_role.to_csv(path, index=False)
    print(f"Exported: {path}")

    # 3. Salary by location
    salary_by_location = (
        df.groupby("location")
        .agg(
            avg_salary=("salary_usd", "mean"),
            median_salary=("salary_usd", "median"),
            job_count=("salary_usd", "count"),
            avg_satisfaction=("satisfaction_score", "mean"),
        )
        .round(0)
        .reset_index()
        .sort_values("avg_salary", ascending=False)
    )
    path = os.path.join(OUTPUT_DIR, "salary_by_location.csv")
    salary_by_location.to_csv(path, index=False)
    print(f"Exported: {path}")

    # 4. Industry analysis
    industry_analysis = (
        df.groupby("industry")
        .agg(
            avg_salary=("salary_usd", "mean"),
            median_salary=("salary_usd", "median"),
            job_count=("salary_usd", "count"),
            avg_experience=("years_of_experience", "mean"),
        )
        .round(1)
        .reset_index()
        .sort_values("avg_salary", ascending=False)
    )
    path = os.path.join(OUTPUT_DIR, "industry_analysis.csv")
    industry_analysis.to_csv(path, index=False)
    print(f"Exported: {path}")

    # 5. Year-over-year trends
    yearly_trends = (
        df.groupby("posting_year")
        .agg(
            avg_salary=("salary_usd", "mean"),
            median_salary=("salary_usd", "median"),
            total_jobs=("salary_usd", "count"),
            pct_remote=("work_setting", lambda x: round((x == "Remote").mean() * 100, 1)),
        )
        .round(0)
        .reset_index()
    )
    path = os.path.join(OUTPUT_DIR, "yearly_trends.csv")
    yearly_trends.to_csv(path, index=False)
    print(f"Exported: {path}")

    # 6. Skills frequency analysis
    all_skills = []
    for _, row in df.iterrows():
        for skill in row["skills"].split(", "):
            all_skills.append({
                "skill": skill,
                "job_title": row["job_title"],
                "salary_usd": row["salary_usd"],
                "experience_level": row["experience_level"],
            })

    skills_df = pd.DataFrame(all_skills)
    skill_summary = (
        skills_df.groupby("skill")
        .agg(
            frequency=("skill", "count"),
            avg_salary=("salary_usd", "mean"),
        )
        .round(0)
        .reset_index()
        .sort_values("frequency", ascending=False)
    )
    path = os.path.join(OUTPUT_DIR, "skills_analysis.csv")
    skill_summary.to_csv(path, index=False)
    print(f"Exported: {path}")

    # 7. Work setting analysis
    work_analysis = (
        df.groupby(["work_setting", "posting_year"])
        .agg(
            avg_salary=("salary_usd", "mean"),
            count=("salary_usd", "count"),
        )
        .round(0)
        .reset_index()
    )
    path = os.path.join(OUTPUT_DIR, "work_setting_trends.csv")
    work_analysis.to_csv(path, index=False)
    print(f"Exported: {path}")

    # Print summary statistics
    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)
    print(f"Total Records: {len(df)}")
    print(f"Salary Range: ${df['salary_usd'].min():,} - ${df['salary_usd'].max():,}")
    print(f"Average Salary: ${df['salary_usd'].mean():,.0f}")
    print(f"Median Salary: ${df['salary_usd'].median():,.0f}")
    print(f"Job Titles: {df['job_title'].nunique()}")
    print(f"Locations: {df['location'].nunique()}")
    print(f"Industries: {df['industry'].nunique()}")
    print(f"Date Range: {df['posting_date'].min()} to {df['posting_date'].max()}")
    print(f"\nExported 7 CSV files to: {OUTPUT_DIR}")


if __name__ == "__main__":
    df = generate_dataset()
    analyze_and_export(df)
