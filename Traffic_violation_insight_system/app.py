import streamlit as st

# ==============================
# Import Custom Modules
# ==============================

from utils.load_data import load_data
from utils.filters import apply_filters
from utils.metrics import show_metrics

from utils.charts import (
    monthly_trend,
    hourly_trend,
    weekday_trend,
    violation_chart,
    vehicle_category,
    vehicle_make,
    vehicle_model,
    gender_chart,
    race_chart,
    accident_chart
)

from utils.map import (
    location_map,
    top_locations,
    district_chart
)

# ==============================
# Page Configuration
# ==============================

st.set_page_config(
    page_title="Traffic Violation Insight Dashboard",
    page_icon="🚔",
    layout="wide"
)

st.title("🚔 Traffic Violation Insight Dashboard")
st.markdown(
    "Interactive dashboard for analyzing traffic violations."
)

# ==============================
# Load Data
# ==============================

df = load_data()

# ==============================
# Apply Filters
# ==============================

filtered_df = apply_filters(df)

# ==============================
# KPI Cards
# ==============================

show_metrics(filtered_df)

# ==============================
# Tabs
# ==============================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Trends",
    "🚔 Violations",
    "🚗 Vehicles",
    "👥 Demographics",
    "🌍 Geography"
])

# =====================================
# Trends
# =====================================

with tab1:

    col1, col2 = st.columns(2)

    with col1:
        monthly_trend(filtered_df)

    with col2:
        hourly_trend(filtered_df)

    weekday_trend(filtered_df)

# =====================================
# Violations
# =====================================

with tab2:

    violation_chart(filtered_df)

    accident_chart(filtered_df)

# =====================================
# Vehicles
# =====================================

with tab3:

    col1, col2 = st.columns(2)

    with col1:
        vehicle_category(filtered_df)

    with col2:
        vehicle_make(filtered_df)

    vehicle_model(filtered_df)

# =====================================
# Demographics
# =====================================

with tab4:

    col1, col2 = st.columns(2)

    with col1:
        gender_chart(filtered_df)

    with col2:
        race_chart(filtered_df)

# =====================================
# Geography
# =====================================

with tab5:

    col1, col2 = st.columns(2)

    with col1:
        top_locations(filtered_df)

    with col2:
        district_chart(filtered_df)

    location_map(filtered_df)

# ==============================
# Dataset
# ==============================

st.markdown("---")

st.header("📋 Filtered Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=500
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Dataset",
    data=csv,
    file_name="filtered_data.csv",
    mime="text/csv"
)