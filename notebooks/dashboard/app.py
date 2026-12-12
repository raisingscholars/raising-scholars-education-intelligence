
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zambia Education Intelligence",
    page_icon="📚",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

st.title("Zambia Education Intelligence Dashboard")

st.markdown("""
### Primary Education Access and Gender Disparity Analysis

Exploring historical UNESCO education indicators for Zambia.
""")

DATA_PATH = Path(__file__).resolve().parent.parent / "zambia_gender_disparity_dashboard.csv"

try:
    df = pd.read_csv(DATA_PATH)
except FileNotFoundError:
    st.error("Dataset not found. Please check the data file location.")
    st.stop()

# --------------------------------------------------
# DATA PREPARATION
# --------------------------------------------------

df.columns = df.columns.str.strip()

required_columns = [
    "YEAR",
    "Female_Rate",
    "Male_Rate",
    "Gender_Gap",
    "Disparity_Status"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

df["YEAR"] = pd.to_numeric(df["YEAR"], errors="coerce")
df = df.dropna(subset=["YEAR"])
df["YEAR"] = df["YEAR"].astype(int)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

years = sorted(df["YEAR"].unique())

selected_years = st.sidebar.slider(
    "Select year range",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

filtered_df = df[
    df["YEAR"].between(selected_years[0], selected_years[1])
].copy()

if filtered_df.empty:
    st.warning("No observations available for this period.")
    st.stop()

col1.metric(
    "Observations",
    len(filtered_df)
)

col2.metric(
    "Average Female Out-of-School Rate",
    f"{filtered_df['Female_Rate'].mean():.2f}%"
)

col3.metric(
    "Average Male Out-of-School Rate",
    f"{filtered_df['Male_Rate'].mean():.2f}%"
)

col4.metric(
    "Average Gender Gap (Percentage Points)",
    f"{filtered_df['Gender_Gap'].mean():.2f}"
)

)

col3.metric(
    "Average Male Out-of-School Rate",
    f"{filtered_df['Male_Rate'].mean():.2f}%"
)

col4.metric(
    "Average Gender Gap (Percentage Points)",
    f"{filtered_df['Gender_Gap'].mean():.2f}"
)

)

col3.metric(
    "Average Male Rate",
    f"{filtered_df['Male_Rate'].mean():.2f}%"
)

col4.metric(
    "Average Gender Gap",
    f"{filtered_df['Gender_Gap'].mean():.2f}"
)

st.divider()

# --------------------------------------------------
# GENDER COMPARISON
# --------------------------------------------------

st.subheader("Female vs Male Out-of-School Rates")

fig1 = px.line(
    filtered_df.sort_values("YEAR"),
    x="YEAR",
    y=["Female_Rate", "Male_Rate"],
    markers=True,
    labels={
        "YEAR": "Year",
        "value": "Out-of-School Rate (%)",
        "variable": "Gender"
    },
    title="Historical Out-of-School Rates"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# GENDER DISPARITY TREND
# --------------------------------------------------

st.subheader("Historical Gender Disparity Trend")

fig2 = px.line(
    filtered_df.sort_values("YEAR"),
    x="YEAR",
    y="Gender_Gap",
    markers=True,
    title="Female-Male Gender Gap Over Time",
    labels={
        "YEAR": "Year",
        "Gender_Gap": "Gender Gap (Percentage Points)"
    }
)

fig2.add_hline(
    y=0,
    line_dash="dash",
    line_color="red"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# DISPARITY CLASSIFICATION
# --------------------------------------------------

st.subheader("Gender Disparity Classification")

classification = (
    filtered_df["Disparity_Status"]
    .value_counts()
    .reset_index()
)

classification.columns = ["Category", "Observations"]

fig3 = px.bar(
    classification,
    x="Category",
    y="Observations",
    color="Category",
    text="Observations",
    title="Distribution of Gender Disparity Categories"
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

st.subheader("Explore Education Data")

st.dataframe(
    filtered_df.sort_values("YEAR"),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# DOWNLOAD DATA
# --------------------------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv,
    file_name="zambia_education_gender_data.csv",
    mime="text/csv"
)

st.caption(
    "Data source: UNESCO Institute for Statistics (UIS). "
    "Historical observations; not a measure of current conditions."
)
