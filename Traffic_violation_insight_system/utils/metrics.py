import streamlit as st


def show_metrics(df):
    """
    Display KPI cards for the filtered dataframe.
    """

    st.subheader("📊 Dashboard Summary")

    # ==========================
    # Calculate Metrics
    # ==========================

    total_violations = len(df)

    accident_cases = (
        df["Accident"].eq(True).sum()
        if "Accident" in df.columns
        else 0
    )

    injury_cases = (
        df["Personal Injury"].eq(True).sum()
        if "Personal Injury" in df.columns
        else 0
    )

    property_damage = (
        df["Property Damage"].eq(True).sum()
        if "Property Damage" in df.columns
        else 0
    )

    fatal_cases = (
        df["Fatal"].eq(True).sum()
        if "Fatal" in df.columns
        else 0
    )

    alcohol_cases = (
        df["Alcohol"].eq(True).sum()
        if "Alcohol" in df.columns
        else 0
    )

    search_cases = (
        df["Search Conducted"].eq(True).sum()
        if "Search Conducted" in df.columns
        else 0
    )

    commercial_vehicle = (
        df["Commercial Vehicle"].eq(True).sum()
        if "Commercial Vehicle" in df.columns
        else 0
    )

    top_vehicle = (
        df["Make"].mode()[0]
        if "Make" in df.columns and not df.empty
        else "N/A"
    )

    top_location = (
        df["Location"].mode()[0]
        if "Location" in df.columns and not df.empty
        else "N/A"
    )

    top_violation = (
        df["Violation_Category"].mode()[0]
        if "Violation_Category" in df.columns and not df.empty
        else "N/A"
    )

    # ==========================
    # Row 1
    # ==========================

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "🚔 Total Violations",
        f"{total_violations:,}"
    )

    c2.metric(
        "🚗 Accidents",
        f"{accident_cases:,}"
    )

    c3.metric(
        "🤕 Personal Injury",
        f"{injury_cases:,}"
    )

    c4.metric(
        "💥 Property Damage",
        f"{property_damage:,}"
    )

    c5.metric(
        "☠️ Fatal Cases",
        f"{fatal_cases:,}"
    )

    # ==========================
    # Row 2
    # ==========================

    c6, c7, c8, c9, c10 = st.columns(5)

    c6.metric(
        "🍺 Alcohol Stops",
        f"{alcohol_cases:,}"
    )

    c7.metric(
        "🔍 Searches",
        f"{search_cases:,}"
    )

    c8.metric(
        "🚛 Commercial Vehicles",
        f"{commercial_vehicle:,}"
    )

    c9.metric(
        "🚘 Top Vehicle",
        top_vehicle
    )

    c10.metric(
        "📍 High Risk Area",
        top_location
    )

    # ==========================
    # Highlight
    # ==========================

    st.info(
        f"**Most Common Violation:** {top_violation}"
    )

    st.markdown("---")