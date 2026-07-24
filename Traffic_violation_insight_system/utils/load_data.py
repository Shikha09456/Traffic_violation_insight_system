import pandas as pd
import streamlit as st


@st.cache_data
def load_data():

    df = pd.read_csv("data/cleaned_final_df.csv")

    # Convert Timestamp column to datetime
    if "Timestamp of Stop" in df.columns:

        df["Timestamp of Stop"] = pd.to_datetime(
            df["Timestamp of Stop"],
            errors="coerce"
        )

        # -----------------------------
        # Time-based Features
        # -----------------------------
        df["Hour"] = df["Timestamp of Stop"].dt.hour

        df["Day"] = df["Timestamp of Stop"].dt.day

        df["Weekday"] = df["Timestamp of Stop"].dt.day_name()

        df["Month"] = df["Timestamp of Stop"].dt.month_name()

        df["Year"] = df["Timestamp of Stop"].dt.year

        df["Month_Number"] = df["Timestamp of Stop"].dt.month

        # Weekend Indicator
        df["Is_Weekend"] = df["Weekday"].isin(
            ["Saturday", "Sunday"]
        )

    return df