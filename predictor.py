import pandas as pd
import numpy as np
from scipy.interpolate import interp1d
from datetime import datetime

# ---------------------------------------------------
# PRICE PREDICTOR
# ---------------------------------------------------

class GasPricePredictor:

    def __init__(self, df):

        self.df = df.copy()

        self.df["Ordinal"] = self.df["Dates"].map(
            pd.Timestamp.toordinal
        )

        self.model = interp1d(
            self.df["Ordinal"],
            self.df["Prices"],
            kind="linear",
            fill_value="extrapolate"
        )

        # Monthly seasonal averages
        self.monthly_avg = (
            self.df
            .groupby("Month_Number")["Prices"]
            .mean()
        )

        self.global_avg = self.df["Prices"].mean()

    # ---------------------------------------------------

    def estimate_price(self, date):

        """
        Estimate price for ANY date.
        """

        if isinstance(date, str):
            date = pd.to_datetime(date)

        ordinal = date.toordinal()

        estimated = float(self.model(ordinal))

        return round(estimated, 2)

    # ---------------------------------------------------

    def seasonal_estimate(self, date):

        """
        Seasonality-adjusted estimate.
        """

        if isinstance(date, str):
            date = pd.to_datetime(date)

        month = date.month

        base_price = self.estimate_price(date)

        seasonal_factor = (
            self.monthly_avg[month]
            / self.global_avg
        )

        adjusted = base_price * seasonal_factor

        return round(adjusted, 2)

    # ---------------------------------------------------

    def forecast_one_year(self):

        """
        Forecast prices for 12 months
        beyond the dataset.
        """

        last_date = self.df["Dates"].max()

        future_dates = pd.date_range(
            start=last_date + pd.offsets.MonthEnd(1),
            periods=12,
            freq="M"
        )

        forecast = []

        for date in future_dates:

            price = self.seasonal_estimate(date)

            forecast.append(
                {
                    "Dates": date,
                    "Prices": price,
                    "Forecast": True
                }
            )

        forecast_df = pd.DataFrame(forecast)

        return forecast_df

    # ---------------------------------------------------

    def historical_data(self):

        historical = self.df.copy()

        historical["Forecast"] = False

        return historical

    # ---------------------------------------------------

    def combined_data(self):

        historical = self.historical_data()

        forecast = self.forecast_one_year()

        combined = pd.concat(
            [historical, forecast],
            ignore_index=True
        )

        return combined