import pandas as pd


def calculate_kpis(df):
    """
    Calculate all dashboard KPIs.
    """

    latest_price = df["Prices"].iloc[-1]

    previous_price = df["Prices"].iloc[-2]

    price_change = latest_price - previous_price

    percent_change = (price_change / previous_price) * 100

    kpis = {

        "Total Records": len(df),

        "Average Price": round(df["Prices"].mean(), 2),

        "Maximum Price": round(df["Prices"].max(), 2),

        "Minimum Price": round(df["Prices"].min(), 2),

        "Median Price": round(df["Prices"].median(), 2),

        "Latest Price": round(latest_price, 2),

        "Price Change": round(price_change, 2),

        "Percent Change": round(percent_change, 2),

        "Volatility": round(df["Prices"].std(), 2),

        "Variance": round(df["Prices"].var(), 2)

    }

    return kpis


def monthly_average(df):
    """
    Monthly average prices.
    """
    return (
        df.groupby("Month", sort=False)["Prices"]
        .mean()
        .reset_index()
    )


def yearly_average(df):
    """
    Yearly average prices.
    """
    return (
        df.groupby("Year")["Prices"]
        .mean()
        .reset_index()
    )


def rolling_average(df, window=3):
    """
    Rolling average.
    """

    rolling_df = df.copy()

    rolling_df["Rolling Average"] = (
        rolling_df["Prices"]
        .rolling(window)
        .mean()
    )

    return rolling_df


def summary_statistics(df):
    """
    Detailed summary statistics.
    """

    stats = {

        "Mean": df["Prices"].mean(),

        "Median": df["Prices"].median(),

        "Standard Deviation": df["Prices"].std(),

        "Variance": df["Prices"].var(),

        "Minimum": df["Prices"].min(),

        "Maximum": df["Prices"].max(),

        "Range": df["Prices"].max() - df["Prices"].min(),

        "Skewness": df["Prices"].skew(),

        "Kurtosis": df["Prices"].kurt()

    }

    return pd.DataFrame(
        stats.items(),
        columns=["Metric", "Value"]
    )