import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data
from analytics import (
    calculate_kpis,
    monthly_average,
    yearly_average,
    rolling_average,
    summary_statistics
)

from predictor import GasPricePredictor

from charts import (
    historical_chart,
    forecast_chart,
    monthly_average_chart,
    yearly_average_chart,
    histogram_chart,
    box_chart,
    rolling_chart,
    seasonality_chart,
    quarter_chart,
    scatter_chart,
    area_chart,
    marker_chart
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Natural Gas Price Forecast Dashboard",
    page_icon="⛽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main{
    background:#0E1117;
}

.block-container{
    padding-top:1rem;
}

h1,h2,h3{
    color:white;
}

div[data-testid="metric-container"]{
    background:#1b263b;
    border-radius:12px;
    padding:15px;
    border:1px solid #334155;
}

.sidebar .sidebar-content{
    background:#111827;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = load_data()

predictor = GasPricePredictor(df)

combined_df = predictor.combined_data()

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("⛽ Natural Gas Price Forecast Dashboard")

st.caption(
    "Quantitative Research Dashboard | JPMorgan Forage Project"
)

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("⚙ Dashboard Controls")

# Date Filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["Dates"].min(),
        df["Dates"].max()
    )
)

# Year Filter
years = sorted(df["Year"].unique())

selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)

# Month Filter
months = [
    "January","February","March","April",
    "May","June","July","August",
    "September","October","November","December"
]

selected_months = st.sidebar.multiselect(
    "Select Month",
    months,
    default=months
)

show_forecast = st.sidebar.toggle(
    "Show Forecast",
    value=True
)

prediction_date = st.sidebar.date_input(
    "Prediction Date"
)

st.sidebar.markdown("---")

st.sidebar.success("Dashboard Loaded Successfully")

st.sidebar.info("""
### Dashboard Modules

• KPI Analytics

• Forecasting

• Interactive Charts

• Seasonality

• Historical Trends

• Data Export

""")

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df.copy()

filtered_df = filtered_df[
    filtered_df["Year"].isin(selected_years)
]

filtered_df = filtered_df[
    filtered_df["Month"].isin(selected_months)
]

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["Dates"] >= pd.to_datetime(start_date))
        &
        (filtered_df["Dates"] <= pd.to_datetime(end_date))
    ]
    # --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

kpis = calculate_kpis(filtered_df)

st.subheader("📊 Key Performance Indicators")

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

with kpi1:
    st.metric(
        "Average Price",
        f"${kpis['Average Price']}",
    )

with kpi2:
    st.metric(
        "Maximum Price",
        f"${kpis['Maximum Price']}"
    )

with kpi3:
    st.metric(
        "Minimum Price",
        f"${kpis['Minimum Price']}"
    )

with kpi4:
    st.metric(
        "Latest Price",
        f"${kpis['Latest Price']}",
        delta=f"{kpis['Price Change']}"
    )

with kpi5:
    st.metric(
        "Volatility",
        kpis["Volatility"]
    )

st.write("")

kpi6, kpi7, kpi8, kpi9, kpi10 = st.columns(5)

with kpi6:
    st.metric(
        "Median Price",
        kpis["Median Price"]
    )

with kpi7:
    st.metric(
        "Variance",
        round(kpis["Variance"],2)
    )

with kpi8:
    st.metric(
        "Price Change %",
        f"{kpis['Percent Change']}%"
    )

with kpi9:
    st.metric(
        "Total Records",
        kpis["Total Records"]
    )

with kpi10:
    st.metric(
        "Forecast Months",
        "12"
    )

st.divider()

# --------------------------------------------------
# QUICK SUMMARY
# --------------------------------------------------

summary_col1, summary_col2 = st.columns([2,1])

with summary_col1:

    st.subheader("📈 Dataset Summary")

    st.markdown(f"""
**Dataset Start:** {filtered_df['Dates'].min().date()}

**Dataset End:** {filtered_df['Dates'].max().date()}

**Total Months:** {len(filtered_df)}

**Average Price:** ${kpis["Average Price"]}

**Highest Price:** ${kpis["Maximum Price"]}

**Lowest Price:** ${kpis["Minimum Price"]}
""")

with summary_col2:

    st.subheader("📌 Forecast")

    estimate = predictor.seasonal_estimate(
        prediction_date
    )

    st.metric(
        "Estimated Price",
        f"${estimate}"
    )

    if pd.Timestamp(prediction_date) <= df["Dates"].max():

        st.success("Historical / Interpolated")

    else:

        st.warning("Forecasted Price")

st.divider()

# --------------------------------------------------
# PREPARE DATASETS
# --------------------------------------------------

monthly_df = monthly_average(filtered_df)

year_df = yearly_average(filtered_df)

rolling_df = rolling_average(filtered_df)

stats_df = summary_statistics(filtered_df)
# --------------------------------------------------
# CHARTS SECTION
# --------------------------------------------------

st.header("📈 Interactive Analytics")

# -----------------------------
# Row 1
# -----------------------------

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        historical_chart(filtered_df),
        use_container_width=True
    )

with col2:

    if show_forecast:

        st.plotly_chart(
            forecast_chart(combined_df),
            use_container_width=True
        )

    else:

        st.plotly_chart(
            marker_chart(filtered_df),
            use_container_width=True
        )

# -----------------------------
# Row 2
# -----------------------------

col3, col4 = st.columns(2)

with col3:

    st.plotly_chart(
        monthly_average_chart(monthly_df),
        use_container_width=True
    )

with col4:

    st.plotly_chart(
        yearly_average_chart(year_df),
        use_container_width=True
    )

# -----------------------------
# Row 3
# -----------------------------

col5, col6 = st.columns(2)

with col5:

    st.plotly_chart(
        rolling_chart(rolling_df),
        use_container_width=True
    )

with col6:

    st.plotly_chart(
        seasonality_chart(filtered_df),
        use_container_width=True
    )

# -----------------------------
# Row 4
# -----------------------------

col7, col8 = st.columns(2)

with col7:

    st.plotly_chart(
        histogram_chart(filtered_df),
        use_container_width=True
    )

with col8:

    st.plotly_chart(
        box_chart(filtered_df),
        use_container_width=True
    )

# -----------------------------
# Row 5
# -----------------------------

col9, col10 = st.columns(2)

with col9:

    st.plotly_chart(
        scatter_chart(filtered_df),
        use_container_width=True
    )

with col10:

    st.plotly_chart(
        quarter_chart(filtered_df),
        use_container_width=True
    )

# -----------------------------
# Row 6
# -----------------------------

st.plotly_chart(

    area_chart(filtered_df),

    use_container_width=True

)

st.divider()
# --------------------------------------------------
# PRICE PREDICTION
# --------------------------------------------------

st.header("🔮 Price Prediction")

pred_col1, pred_col2 = st.columns([1,2])

with pred_col1:

    st.subheader("Prediction")

    estimated_price = predictor.seasonal_estimate(
        prediction_date
    )

    st.metric(
        "Estimated Gas Price",
        f"${estimated_price}"
    )

    if pd.Timestamp(prediction_date) <= df["Dates"].max():

        st.success("Historical Estimate")

    else:

        st.info("Forecast Estimate")

with pred_col2:

    st.subheader("Prediction Details")

    st.write(f"**Selected Date:** {prediction_date}")

    st.write(f"**Estimated Price:** ${estimated_price}")

    st.write(f"**Historical Dataset Ends:** {df['Dates'].max().date()}")

    st.write(f"**Forecast Horizon:** 12 Months")

st.divider()

# --------------------------------------------------
# SUMMARY STATISTICS
# --------------------------------------------------

st.header("📊 Statistical Summary")

st.dataframe(
    stats_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# --------------------------------------------------
# DATA EXPLORER
# --------------------------------------------------

st.header("📋 Dataset Explorer")

search = st.text_input(
    "Search by Year or Month"
)

display_df = filtered_df.copy()

if search:

    search = search.lower()

    display_df = display_df[
        display_df["Month"].str.lower().str.contains(search)
        |
        display_df["Year"].astype(str).str.contains(search)
    ]

st.dataframe(
    display_df,
    use_container_width=True,
    height=400
)

st.download_button(
    "📥 Download Filtered Dataset",
    display_df.to_csv(index=False),
    file_name="filtered_natural_gas_data.csv",
    mime="text/csv"
)

st.divider()

# --------------------------------------------------
# QUICK INSIGHTS
# --------------------------------------------------

st.header("📌 Quick Insights")

insight1, insight2 = st.columns(2)

with insight1:

    st.info(
        f"""
Highest Price:

${filtered_df['Prices'].max()}

Occurred on:

{filtered_df.loc[filtered_df['Prices'].idxmax(),'Dates'].date()}
"""
    )

with insight2:

    st.info(
        f"""
Lowest Price:

${filtered_df['Prices'].min()}

Occurred on:

{filtered_df.loc[filtered_df['Prices'].idxmin(),'Dates'].date()}
"""
    )

st.divider()
# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.header("📌 Dashboard Insights")

insight_col1, insight_col2 = st.columns(2)

with insight_col1:

    st.success(f"""
### Market Overview

• Total Records : {len(filtered_df)}

• Average Price : ${filtered_df['Prices'].mean():.2f}

• Highest Price : ${filtered_df['Prices'].max():.2f}

• Lowest Price : ${filtered_df['Prices'].min():.2f}

• Latest Price : ${filtered_df['Prices'].iloc[-1]:.2f}

• Forecast Horizon : 12 Months
""")

with insight_col2:

    monthly_growth = filtered_df["Prices"].pct_change().mean() * 100

    st.info(f"""
### Statistical Highlights

• Volatility : {filtered_df['Prices'].std():.2f}

• Variance : {filtered_df['Prices'].var():.2f}

• Median : {filtered_df['Prices'].median():.2f}

• Monthly Growth : {monthly_growth:.2f}%

• Records Analysed : {len(filtered_df)}
""")

st.divider()

# --------------------------------------------------
# RAW DATA
# --------------------------------------------------

with st.expander("📂 View Complete Dataset"):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

st.divider()

# --------------------------------------------------
# EXPORT SECTION
# --------------------------------------------------

st.header("📥 Export")

export_col1, export_col2 = st.columns(2)

with export_col1:

    st.download_button(
        label="Download CSV",
        data=filtered_df.to_csv(index=False),
        file_name="Natural_Gas_Filtered.csv",
        mime="text/csv"
    )

with export_col2:

    report = f"""
Natural Gas Dashboard Report

Total Records : {len(filtered_df)}

Average Price : {filtered_df['Prices'].mean():.2f}

Maximum Price : {filtered_df['Prices'].max():.2f}

Minimum Price : {filtered_df['Prices'].min():.2f}

Latest Price : {filtered_df['Prices'].iloc[-1]:.2f}

Volatility : {filtered_df['Prices'].std():.2f}

Prediction Date : {prediction_date}

Estimated Price : {estimated_price}
"""

    st.download_button(
        label="Download Report",
        data=report,
        file_name="Natural_Gas_Report.txt",
        mime="text/plain"
    )

st.divider()

# --------------------------------------------------
# ABOUT
# --------------------------------------------------

with st.expander("ℹ About This Dashboard"):

    st.markdown("""
### Natural Gas Price Forecast Dashboard

This dashboard was developed as part of the **JPMorgan Chase Quantitative Research Virtual Experience Program**.

### Features

- Historical Price Analysis
- Forecasting
- Seasonal Analysis
- KPI Dashboard
- Interactive Charts
- Data Export
- Statistical Summary

### Technologies

- Python
- Streamlit
- Plotly
- Pandas
- NumPy
- SciPy
""")

st.divider()

st.caption(
    "Developed by Rithvikesh | Quantitative Research Dashboard | Streamlit"
)