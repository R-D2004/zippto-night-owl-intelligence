# Zippto | Night Owl Intelligence

> Beyond Midnight. Driven by Data.

An end-to-end business intelligence and decision-support
project developed for India AI Open - Round 2, Data Analyst.

## Business Objective

Evaluate the commercial viability of Zippto's overnight
delivery service and recommend a sustainable growth strategy
using customer, operational, financial and experimental data.

## Key Findings

| Metric | Result |
|---|---:|
| Raw records analyzed | 340,249 |
| Cleaned delivered orders | 316,981 |
| Duplicate records removed | 3,702 |
| Night orders since launch | 29,343 |
| Night demand share | 16.89% |
| Night repeat purchase rate | 85.72% |
| Night on-time delivery | 80.31% |
| Night contribution margin/order | -INR 21.52 |
| Free-delivery order frequency lift | +14.85% |
| Free-delivery contribution/user change | -30.96% |

## Interactive Dashboard

The Streamlit application contains eight analytical modules:

1. Executive Overview
2. Demand & City Performance
3. Customer Behaviour
4. Delivery Efficiency
5. Profitability & Break-Even
6. Retention & Refunds
7. Free-Delivery Experiment
8. Business Recommendations

## Analytical Capabilities

- Data cleaning and reconciliation
- UTC-to-IST timestamp standardization
- Customer behaviour and retention analysis
- City-level demand and profitability analysis
- Store-level break-even modeling
- Interactive profitability simulation
- A/B experiment statistical testing
- Confidence interval estimation
- Baseline balance and allocation checks
- Promotional novelty-effect analysis
- Financial treatment-effect analysis

## Technology Stack

Python, Pandas, NumPy, SciPy, Plotly, Matplotlib,
Seaborn, Streamlit and Jupyter Notebook.

## Project Structure

```text
zippto-night-owl/
|-- .streamlit/
|   |-- config.toml
|-- data/
|   |-- raw/
|   |-- cleaned/
|-- notebooks/
|   |-- 01_data_cleaning.ipynb
|   |-- 02_business_analysis.ipynb
|   |-- 03_exploratory_analysis.ipynb
|-- outputs/
|   |-- charts/
|   |-- summaries/
|   |-- business_answers.csv
|   |-- data_cleaning_audit.csv
|-- reports/
|   |-- business_report.md
|   |-- cfo_memo.md
|-- app.py
|-- requirements.txt
|-- README.md
```

## Run Locally

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run app.py
```

## Reproduce the Analysis

With the supplied competition dataset available under
data/raw/, execute the notebooks in numerical order:

1. Data cleaning
2. Business analysis
3. Exploratory and statistical analysis

## Business Deliverables

- [12 Business Questions and Queries](outputs/business_answers.csv)
- [Data Cleaning Audit](outputs/data_cleaning_audit.csv)
- [Business Analysis Report](reports/business_report.md)
- [CFO Decision Memo](reports/cfo_memo.md)

## Strategic Recommendation

- Bengaluru: Optimize and continue.
- Mumbai: Continue conditionally.
- Hyderabad: Reassess operating viability.
- Gurugram: Reassess operating viability.

Avoid permanent blanket free delivery. Prioritize
targeted incentives, sustainable unit economics and
city-specific operational improvements.

## Methodological Notes

Night delivery is defined as 00:00-04:00 IST.

Post-launch analysis begins on 28 September 2026.

Financial calculations follow the supplied cost sheet
and include fixed costs for zero-order store-nights.

Experimental financial comparisons exclude shared
fixed store operating costs.

## Dataset

Zippto Night Owl Dataset v1.1, supplied for India AI Open.

Dataset redistribution remains subject to the competition
organizers' applicable permissions.

## Author

Rohit Dandge

India AI Open - Round 2 | Data Analyst
