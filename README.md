
# Zambia Education Intelligence Dashboard
### Analysing Primary Education Access and Gender Disparities in Zambia

An interactive education data analytics project examining historical patterns in primary education access and gender disparities in Zambia, using indicators from the UNESCO Institute for Statistics (UIS).

The project demonstrates how education data can be transformed into accessible visual insights to support evidence-informed education planning, policy discussions and research.

## Live Dashboard

**Explore the interactive dashboard:**  
https://zambia-education-intelligence.streamlit.app/

## Dashboard Preview

![Zambia Education Intelligence Dashboard](dashboard-preview.png)
## Research Article

**Gender Disparities in Primary Education Access in Zambia: What Historical Education Data Tells Us About the Decisions We Must Make Today (1972–2017)**

This independent, practitioner-led research examines historical gender disparities in primary education access in Zambia using publicly available UNESCO Institute for Statistics (UIS) data.

The article presents the research context, methodology, findings, limitations and implications for contemporary education policy, research and investment.

**[Read the full research article](research-article.md)**
## Project Overview

Access to education is central to human development, social equity and sustainable national development. However, understanding disparities in participation requires more than access to raw statistics.

This project explores historical primary education out-of-school rates for girls and boys in Zambia. It uses data analysis and interactive visualisation to examine patterns, identify differences and translate statistical observations into practical education policy considerations.

The dashboard is designed for education professionals, researchers, development practitioners, policymakers and organisations working in education systems strengthening.

## Project Case Study

Explore the full project case study, including the education challenge, research question, data methodology, key findings, analytical approach and policy relevance.

**[Read the Full Project Case Study](case-study.md)**


## Key Analytical Findings

The current analysis covers 29 historical observations between 1972 and 2017.

| Indicator | Finding |
|---|---:|
| Historical observations | 29 |
| Average female out-of-school rate | 21.21% |
| Average male out-of-school rate | 17.42% |
| Average gender gap | 3.80 percentage points |
| Female disadvantage observations | 22 |
| Approximate gender parity observations | 4 |
| Male disadvantage observations | 3 |

The findings indicate a historical pattern of higher female out-of-school rates across most observations in the dataset.

These results provide a basis for further investigation into gender-responsive education planning and interventions.

## Dashboard Features

The interactive dashboard includes:

1. **Education Data Overview** – Summary indicators showing historical education access patterns.
2. **Interactive Year Filters** – Explore observations across different historical periods.
3. **Gender Disparity Trend Analysis** – Visualise changes in the female-male out-of-school rate gap over time.
4. **Disparity Classification** – Examine the distribution of female disadvantage, approximate gender parity and male disadvantage observations.
5. **Education Data Explorer** – Inspect the underlying dataset through an interactive table.
6. **Data Download** – Export filtered observations for further analysis.
7. **Education Policy Insights** – Translate analytical findings into considerations for education planning and policy discussions.

## Data Source

The primary data source is the UNESCO Institute for Statistics (UIS).

The analysis uses historical education indicators relating to primary education out-of-school rates for females and males in Zambia.

**Data source:** https://uis.unesco.org/

## Technology Stack

- Python – Data processing and analysis.
- Pandas – Data cleaning, manipulation and statistical summaries.
- Streamlit – Interactive dashboard development.
- Plotly – Interactive data visualisations.
- Jupyter Notebook – Exploratory data analysis.
- GitHub – Version control and project documentation.

## Methodology

The project follows a practical data analytics workflow:

1. Data sourcing and preparation.
2. Data cleaning and validation.
3. Exploratory data analysis.
4. Calculation of gender disparity indicators.
5. Classification of disparity observations.
6. Interactive dashboard development.
7. Interpretation of findings and policy implications.

## Analytical Considerations and Limitations

This analysis examines historical observations rather than current education conditions.

The findings describe statistical patterns and do not establish the causes of gender disparities.

The analysis is limited to the selected indicators and available observations. Further investigation using additional indicators, such as enrolment, completion, retention, geographical differences and socioeconomic factors, would provide a more comprehensive understanding of education access in Zambia.

## Project Structure

```text
raising-scholars-education-intelligence/
│
├── data/
│
├── notebooks/
│   ├── dashboard/
│   │   ├── app.py
│   │   └── README.md
│   │
│   ├── 01_education_data_exploration.ipynb
│   ├── README.md
│   └── analysis files
│
├── requirements.txt
├── LICENSE
└── README.md
```

## Project Purpose

This project demonstrates the practical application of data analytics in education research and development.

It seeks to bridge the gap between education statistics and actionable understanding by making historical education indicators accessible, interpretable and useful for evidence-informed discussions.

The project is part of the Raising Scholars education intelligence initiative.

---

**Developed by:** Raising Scholars  
**Project focus:** Education Data Analytics | Gender Equity | Education Policy | Data Visualisation  
**Status:** Interactive dashboard deployed; further analytical development ongoing.
