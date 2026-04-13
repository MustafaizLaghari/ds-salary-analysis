# Data Science Job Market Analysis

End-to-end data analysis project exploring salary trends, skills demand, and geographic patterns across 2,000 data science job records (2020-2026). Data is generated and analyzed with Python, then visualized in an interactive Tableau dashboard.

## Dashboard

[View on Tableau Public](YOUR_TABLEAU_PUBLIC_LINK)

## Key Findings

- **Highest paying roles**: AI Research Scientist ($140K avg), NLP Engineer ($125K avg), ML Engineer ($120K avg)
- **Top paying locations**: San Francisco (+40% premium), New York (+30%), Seattle (+25%)
- **Most in-demand skills**: Python, SQL, AWS lead in frequency; Kubernetes, PyTorch, TensorFlow correlate with highest salaries
- **Remote work**: Steady increase from 2020-2026, with remote roles paying 10% premium
- **Education premium**: PhD holders earn ~25% more than Bachelor's on average

## Project Structure

```
ds-salary-analysis/
├── generate_dataset.py    # Dataset generation with realistic salary modeling
├── analysis.py            # Exploratory data analysis (EDA) script
├── data/                  # Generated CSV files (7 datasets)
│   ├── ds_salaries_main.csv
│   ├── salary_by_role_experience.csv
│   ├── salary_by_location.csv
│   ├── industry_analysis.csv
│   ├── yearly_trends.csv
│   ├── skills_analysis.csv
│   └── work_setting_trends.csv
├── requirements.txt
└── README.md
```

## Tech Stack

- **Python** — data generation, cleaning, and EDA
- **pandas & NumPy** — data manipulation and statistical analysis
- **Tableau Public** — interactive dashboard and visualizations

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/ds-salary-analysis.git
cd ds-salary-analysis
pip install -r requirements.txt

# Generate dataset
python generate_dataset.py

# Run analysis
python analysis.py
```

## Tableau Dashboard Features

1. **Salary Overview** — KPIs, distribution histogram, box plots by role
2. **Geographic Map** — Salary heatmap across US cities
3. **Skills Analysis** — Demand vs salary scatter, top skills bar chart
4. **Trends** — Year-over-year salary and remote work trends
5. **Filters** — Interactive filters for role, experience, industry, location

## License

MIT
