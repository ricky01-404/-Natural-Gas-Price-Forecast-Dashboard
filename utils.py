import pandas as pd
import streamlit as st


@st.cache_data
def load_data(file_path="Nat_Gas.csv"):
    """
    Load and preprocess the Natural Gas dataset.
    """

    df = pd.read_csv(file_path)

    # Convert Dates column to datetime
    df["Dates"] = pd.to_datetime(df["Dates"])

    # Sort by date
    df = df.sort_values("Dates")

    # Reset index
    df.reset_index(drop=True, inplace=True)

    # -------------------------
    # Feature Engineering
    # -------------------------

    df["Year"] = df["Dates"].dt.year

    df["Month"] = df["Dates"].dt.month_name()

    df["Month_Number"] = df["Dates"].dt.month

    df["Quarter"] = df["Dates"].dt.quarter

    df["Day"] = df["Dates"].dt.day

    df["Ordinal"] = df["Dates"].map(pd.Timestamp.toordinal)

    return df