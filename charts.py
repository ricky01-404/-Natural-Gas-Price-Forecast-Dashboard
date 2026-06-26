import plotly.express as px
import plotly.graph_objects as go


# -----------------------------------------------------
# 1. Historical Price Trend
# -----------------------------------------------------

def historical_chart(df):

    fig = px.line(
        df,
        x="Dates",
        y="Prices",
        markers=True,
        title="Historical Natural Gas Prices"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    return fig


# -----------------------------------------------------
# 2. Historical + Forecast
# -----------------------------------------------------

def forecast_chart(df):

    fig = px.line(
        df,
        x="Dates",
        y="Prices",
        color="Forecast",
        markers=True,
        title="Historical vs Forecast"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    return fig


# -----------------------------------------------------
# 3. Monthly Average
# -----------------------------------------------------

def monthly_average_chart(monthly_df):

    fig = px.bar(
        monthly_df,
        x="Month",
        y="Prices",
        title="Monthly Average Price"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    return fig


# -----------------------------------------------------
# 4. Yearly Average
# -----------------------------------------------------

def yearly_average_chart(year_df):

    fig = px.bar(
        year_df,
        x="Year",
        y="Prices",
        title="Yearly Average Price"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    return fig


# -----------------------------------------------------
# 5. Histogram
# -----------------------------------------------------

def histogram_chart(df):

    fig = px.histogram(
        df,
        x="Prices",
        nbins=15,
        title="Price Distribution"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    return fig


# -----------------------------------------------------
# 6. Box Plot
# -----------------------------------------------------

def box_chart(df):

    fig = px.box(
        df,
        y="Prices",
        title="Price Spread"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    return fig


# -----------------------------------------------------
# 7. Rolling Average
# -----------------------------------------------------

def rolling_chart(rolling_df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=rolling_df["Dates"],

            y=rolling_df["Prices"],

            name="Actual"

        )

    )

    fig.add_trace(

        go.Scatter(

            x=rolling_df["Dates"],

            y=rolling_df["Rolling Average"],

            name="Rolling Avg"

        )

    )

    fig.update_layout(

        template="plotly_dark",

        title="3 Month Rolling Average"

    )

    return fig


# -----------------------------------------------------
# 8. Seasonality
# -----------------------------------------------------

def seasonality_chart(df):

    month_avg = (

        df.groupby("Month")["Prices"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        month_avg,

        x="Month",

        y="Prices",

        markers=True,

        title="Monthly Seasonality"

    )

    fig.update_layout(

        template="plotly_dark"

    )

    return fig


# -----------------------------------------------------
# 9. Quarterly Prices
# -----------------------------------------------------

def quarter_chart(df):

    quarter = (

        df.groupby("Quarter")["Prices"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        quarter,

        x="Quarter",

        y="Prices",

        title="Quarterly Average"

    )

    fig.update_layout(

        template="plotly_dark"

    )

    return fig


# -----------------------------------------------------
# 10. Scatter Plot
# -----------------------------------------------------

def scatter_chart(df):

    fig = px.scatter(

        df,

        x="Ordinal",

        y="Prices",

        color="Year",

        title="Price Scatter"

    )

    fig.update_layout(

        template="plotly_dark"

    )

    return fig


# -----------------------------------------------------
# 11. Area Chart
# -----------------------------------------------------

def area_chart(df):

    fig = px.area(

        df,

        x="Dates",

        y="Prices",

        title="Area Trend"

    )

    fig.update_layout(

        template="plotly_dark"

    )

    return fig


# -----------------------------------------------------
# 12. Line + Markers
# -----------------------------------------------------

def marker_chart(df):

    fig = px.line(

        df,

        x="Dates",

        y="Prices",

        markers=True,

        title="Price Trend"

    )

    fig.update_layout(

        template="plotly_dark"

    )

    return fig