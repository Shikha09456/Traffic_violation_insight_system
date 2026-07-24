import streamlit as st
import plotly.express as px


def location_map(df):
    """
    Interactive map showing traffic violation locations.
    """

    if "Latitude" not in df.columns or "Longitude" not in df.columns:
        st.warning("Latitude/Longitude columns not found.")
        return

    map_df = df.dropna(subset=["Latitude", "Longitude"])

    if map_df.empty:
        st.warning("No location data available.")
        return

    fig = px.scatter_mapbox(
        map_df,
        lat="Latitude",
        lon="Longitude",
        color="Violation_Category",
        hover_name="Location",
        hover_data=[
            "Make",
            "Model",
            "Vehicle_Category"
        ],
        zoom=9,
        height=600
    )

    fig.update_layout(
        mapbox_style="open-street-map",
        margin=dict(l=0, r=0, t=40, b=0),
        title="Traffic Violation Locations"
    )

    st.plotly_chart(fig, use_container_width=True)


def top_locations(df):
    """
    Top 10 locations with highest violations.
    """

    if "Location" not in df.columns:
        return

    data = (
        df["Location"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ["Location", "Violations"]

    fig = px.bar(
        data,
        x="Violations",
        y="Location",
        orientation="h",
        color="Violations",
        title="Top 10 Violation Locations"
    )

    fig.update_layout(
        template="plotly_white",
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(fig, use_container_width=True)    

def district_chart(df):
    """
    Violations by District.
    """

    if "District" not in df.columns:
        return

    data = (
        df["District"]
        .value_counts()
        .reset_index()
    )

    data.columns = ["District", "Violations"]

    fig = px.bar(
        data,
        x="District",
        y="Violations",
        color="Violations",
        title="Violations by District"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)