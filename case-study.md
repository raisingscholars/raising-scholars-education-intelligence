# Zambia Education Intelligence Dashboard
## Analysing Historical Gender Disparities in Primary Education Access

### 1. Project Overview

This project examines historical gender disparities in access to primary education in Zambia using education indicators from the UNESCO Institute for Statistics (UIS).

It combines data preparation, exploratory analysis, Python programming and interactive visualisation to examine differences between female and male out-of-school rates.

An interactive dashboard was developed using Streamlit and Plotly to make the findings accessible and translate statistical observations into practical considerations for education planning and policy discussions.

### 2. The Education Challenge

Access to education is fundamental to inclusive and equitable development. Differences in educational participation between girls and boys can reveal challenges in access, retention and educational opportunity.

This project investigates historical differences between female and male primary education out-of-school rates in Zambia.

**Central research question:**

How have gender disparities in primary education access evolved across the available historical observations, and what considerations emerge for education planning?

### 3. Data and Methodology

The analysis uses 29 historical observations covering the period 1972–2017.

The dataset contains five principal variables:

- Year
- Female out-of-school rate
- Male out-of-school rate
- Gender gap
- Disparity status

The gender gap is calculated as:

**Female out-of-school rate minus Male out-of-school rate.**

A positive value indicates a higher female out-of-school rate, while a negative value indicates a higher male out-of-school rate.

For this project, a classification threshold of ±0.5 percentage points was adopted as an analytical convention:

- Above +0.5: Female disadvantage
- Between -0.5 and +0.5: Approximate gender parity
- Below -0.5: Male disadvantage

This is a project-defined classification rule, not an official UNESCO classification standard.

### 4. Key Findings

Across the 29 historical observations:

- Average female out-of-school rate: 21.21%.
- Average male out-of-school rate: 17.42%.
- Average gender gap: 3.80 percentage points.

The classification of observations showed:

- 22 observations of female disadvantage.
- 4 observations of approximate gender parity.
- 3 observations of male disadvantage.

These findings indicate that female out-of-school rates were higher than male rates across most observations included in the dataset.

### 5. Interactive Dashboard

The dashboard provides:

- An interactive year-range filter.
- Key performance indicators.
- A historical gender disparity trend chart.
- A gender disparity classification chart.
- An interactive data table.
- A filtered dataset download feature.
- Dynamic education policy insights.

**Live dashboard:** https://zambia-education-intelligence.streamlit.app/

### 6. Technology and Tools

- Python
- Pandas
- Streamlit
- Plotly
- GitHub
- UNESCO Institute for Statistics data

### 7. Policy and Planning Relevance

The findings provide a starting point for examining gender-related differences in primary education access.

They highlight the importance of investigating barriers that may affect girls' participation and considering targeted interventions where gender disparities are evident.

The analysis is intended to support evidence-informed discussion, rather than establish the causes of gender disparities.

### 8. Limitations

The dataset contains 29 historical observations spanning 1972–2017, with gaps between reporting years.

The findings should therefore not be interpreted as a measure of current education access in Zambia.

The analysis identifies patterns in the available observations but does not establish causal relationships or explain the underlying drivers of disparities.

### 9. Project Purpose

This project demonstrates how education data can be transformed into accessible analytical tools that support education-sector learning, programme planning and policy discussion.

It also reflects the practical application of data analytics within education systems strengthening and development programming.
