import streamlit as st
import plotly.express as px
import pandas as pd


# =====================================
# Monthly Trend
# =====================================
def monthly_trend(df):

    if "Month" not in df.columns:
        return

    month_order = [
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ]

    data = (
        df.groupby("Month")
          .size()
          .reindex(month_order)
          .reset_index(name="Violations")
    )

    fig = px.line(
        data,
        x="Month",
        y="Violations",
        markers=True,
        title="Monthly Traffic Violations"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Hourly Trend
# =====================================
def hourly_trend(df):

    if "Hour" not in df.columns:
        return

    data = (
        df.groupby("Hour")
          .size()
          .reset_index(name="Violations")
    )

    fig = px.line(
        data,
        x="Hour",
        y="Violations",
        markers=True,
        title="Violations by Hour"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Weekday Trend
# =====================================
def weekday_trend(df):

    if "Weekday" not in df.columns:
        return

    order = [
        "Monday","Tuesday","Wednesday",
        "Thursday","Friday","Saturday","Sunday"
    ]

    data = (
        df.groupby("Weekday")
          .size()
          .reindex(order)
          .reset_index(name="Violations")
    )

    fig = px.bar(
        data,
        x="Weekday",
        y="Violations",
        color="Violations",
        title="Violations by Weekday"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Top Violation Categories
# =====================================
def violation_chart(df):

    if "Violation_Category" not in df.columns:
        return

    data = (
        df["Violation_Category"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ["Violation","Count"]

    fig = px.bar(
        data,
        x="Violation",
        y="Count",
        color="Count",
        title="Top 10 Violation Categories"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Vehicle Category
# =====================================
def vehicle_category(df):

    if "Vehicle_Category" not in df.columns:
        return

    data = (
        df["Vehicle_Category"]
        .value_counts()
        .reset_index()
    )

    data.columns = ["Vehicle","Count"]

    fig = px.pie(
        data,
        values="Count",
        names="Vehicle",
        title="Vehicle Category Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Vehicle Make
# =====================================
def vehicle_make(df):

    if "Make" not in df.columns:
        return

    data = (
        df["Make"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ["Make","Count"]

    fig = px.bar(
        data,
        x="Make",
        y="Count",
        color="Count",
        title="Top Vehicle Makes"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Vehicle Model
# =====================================
def vehicle_model(df):

    if "Model" not in df.columns:
        return

    data = (
        df["Model"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ["Model","Count"]

    fig = px.bar(
        data,
        x="Model",
        y="Count",
        color="Count",
        title="Top Vehicle Models"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Gender Distribution
# =====================================
def gender_chart(df):

    if "Gender" not in df.columns:
        return

    data = (
        df["Gender"]
        .value_counts()
        .reset_index()
    )

    data.columns = ["Gender","Count"]

    fig = px.pie(
        data,
        values="Count",
        names="Gender",
        title="Gender Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Race Distribution
# =====================================
def race_chart(df):

    if "Race" not in df.columns:
        return

    data = (
        df["Race"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ["Race","Count"]

    fig = px.bar(
        data,
        x="Race",
        y="Count",
        color="Count",
        title="Race Distribution"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# Accident Distribution
# =====================================
def accident_chart(df):

    if "Accident" not in df.columns:
        return

    data = (
        df["Accident"]
        .value_counts()
        .reset_index()
    )

    data.columns = ["Accident","Count"]

    fig = px.pie(
        data,
        values="Count",
        names="Accident",
        title="Accident Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)