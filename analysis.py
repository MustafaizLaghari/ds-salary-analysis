"""
Exploratory Data Analysis (EDA) Script

Performs statistical analysis on the generated salary dataset and produces
summary insights. This script demonstrates pandas proficiency for the
GitHub portfolio while the Tableau dashboard handles visualization.
"""

import pandas as pd
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def load_data() -> pd.DataFrame:
    """Load the main dataset."""
    path = os.path.join(DATA_DIR, "ds_salaries_main.csv")
    df = pd.read_csv(path)
    df["posting_date"] = pd.to_datetime(df["posting_date"])
    return df


def salary_analysis(df: pd.DataFrame):
    """Detailed salary distribution analysis."""
    print("=" * 60)
    print("SALARY DISTRIBUTION ANALYSIS")
    print("=" * 60)

    print(f"\nOverall Statistics:")
    print(f"  Mean:   ${df['salary_usd'].mean():>10,.0f}")
    print(f"  Median: ${df['salary_usd'].median():>10,.0f}")
    print(f"  Std:    ${df['salary_usd'].std():>10,.0f}")
    print(f"  Min:    ${df['salary_usd'].min():>10,.0f}")
    print(f"  Max:    ${df['salary_usd'].max():>10,.0f}")

    print(f"\nPercentiles:")
    for p in [10, 25, 50, 75, 90]:
        val = df["salary_usd"].quantile(p / 100)
        print(f"  P{p}:{'':>{3-len(str(p))}} ${val:>10,.0f}")

    print(f"\nTop 5 Highest Paying Roles (Avg):")
    top_roles = (
        df.groupby("job_title")["salary_usd"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )
    for role, salary in top_roles.items():
        print(f"  {role:<25} ${salary:>10,.0f}")

    print(f"\nSalary by Experience Level:")
    exp_order = ["Entry", "Mid", "Senior", "Lead", "Executive"]
    for level in exp_order:
        subset = df[df["experience_level"] == level]
        if not subset.empty:
            print(
                f"  {level:<12} Avg: ${subset['salary_usd'].mean():>10,.0f}  "
                f"Median: ${subset['salary_usd'].median():>10,.0f}  "
                f"Count: {len(subset)}"
            )


def location_analysis(df: pd.DataFrame):
    """Geographic salary insights."""
    print("\n" + "=" * 60)
    print("LOCATION ANALYSIS")
    print("=" * 60)

    loc_stats = (
        df.groupby("location")
        .agg(
            avg_salary=("salary_usd", "mean"),
            count=("salary_usd", "count"),
            pct_remote=("work_setting", lambda x: (x == "Remote").mean() * 100),
        )
        .sort_values("avg_salary", ascending=False)
    )

    print(f"\n{'Location':<25} {'Avg Salary':>12} {'Jobs':>6} {'% Remote':>10}")
    print("-" * 55)
    for loc, row in loc_stats.iterrows():
        print(
            f"  {loc:<23} ${row['avg_salary']:>10,.0f} {int(row['count']):>6} "
            f"{row['pct_remote']:>9.1f}%"
        )


def skills_analysis(df: pd.DataFrame):
    """Skills demand and salary correlation."""
    print("\n" + "=" * 60)
    print("SKILLS ANALYSIS")
    print("=" * 60)

    # Explode skills
    skill_rows = []
    for _, row in df.iterrows():
        for skill in row["skills"].split(", "):
            skill_rows.append({"skill": skill, "salary_usd": row["salary_usd"]})

    skills_df = pd.DataFrame(skill_rows)
    skill_stats = (
        skills_df.groupby("skill")
        .agg(demand=("skill", "count"), avg_salary=("salary_usd", "mean"))
        .sort_values("demand", ascending=False)
    )

    print(f"\nTop 15 Most In-Demand Skills:")
    print(f"  {'Skill':<20} {'Demand':>8} {'Avg Salary':>12}")
    print("  " + "-" * 42)
    for skill, row in skill_stats.head(15).iterrows():
        print(f"  {skill:<20} {int(row['demand']):>8} ${row['avg_salary']:>10,.0f}")

    print(f"\nTop 10 Highest Paying Skills:")
    top_paying = skill_stats.sort_values("avg_salary", ascending=False).head(10)
    print(f"  {'Skill':<20} {'Avg Salary':>12} {'Demand':>8}")
    print("  " + "-" * 42)
    for skill, row in top_paying.iterrows():
        print(f"  {skill:<20} ${row['avg_salary']:>10,.0f} {int(row['demand']):>8}")


def trend_analysis(df: pd.DataFrame):
    """Year-over-year trend analysis."""
    print("\n" + "=" * 60)
    print("YEAR-OVER-YEAR TRENDS")
    print("=" * 60)

    yearly = df.groupby("posting_year").agg(
        avg_salary=("salary_usd", "mean"),
        total_jobs=("salary_usd", "count"),
        pct_remote=("work_setting", lambda x: (x == "Remote").mean() * 100),
        avg_skills=("num_skills", "mean"),
    )

    print(f"\n{'Year':>6} {'Avg Salary':>12} {'Jobs':>6} {'% Remote':>10} {'Avg Skills':>12}")
    print("-" * 50)
    for year, row in yearly.iterrows():
        print(
            f"  {year:>4} ${row['avg_salary']:>10,.0f} {int(row['total_jobs']):>6} "
            f"{row['pct_remote']:>9.1f}% {row['avg_skills']:>10.1f}"
        )


def correlation_analysis(df: pd.DataFrame):
    """Key correlations in the dataset."""
    print("\n" + "=" * 60)
    print("CORRELATION ANALYSIS")
    print("=" * 60)

    numeric_cols = ["salary_usd", "years_of_experience", "num_skills", "satisfaction_score"]
    corr = df[numeric_cols].corr()

    print("\nCorrelation with Salary:")
    for col in numeric_cols:
        if col != "salary_usd":
            print(f"  {col:<25} {corr.loc['salary_usd', col]:>8.3f}")

    # Education impact
    print("\nSalary by Education:")
    for edu in ["Associate's", "Bootcamp", "Bachelor's", "Master's", "PhD"]:
        subset = df[df["education"] == edu]
        if not subset.empty:
            print(f"  {edu:<15} ${subset['salary_usd'].mean():>10,.0f}  (n={len(subset)})")


def main():
    df = load_data()
    print(f"Loaded {len(df)} records\n")

    salary_analysis(df)
    location_analysis(df)
    skills_analysis(df)
    trend_analysis(df)
    correlation_analysis(df)

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
