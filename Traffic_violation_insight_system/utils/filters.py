import streamlit as st


def apply_filters(df):
    """
    Apply sidebar filters and return filtered dataframe.
    """

    filtered_df = df.copy()

    st.sidebar.header("🔍 Dashboard Filters")

    # -------------------------------
    # Date Filter
    # -------------------------------
    if "Timestamp of Stop" in filtered_df.columns:

        min_date = filtered_df["Timestamp of Stop"].min().date()
        max_date = filtered_df["Timestamp of Stop"].max().date()

        date_range = st.sidebar.date_input(
            "Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
        )

        if len(date_range) == 2:
            start_date, end_date = date_range

            filtered_df = filtered_df[
                (
                    filtered_df["Timestamp of Stop"].dt.date
                    >= start_date
                )
                &
                (
                    filtered_df["Timestamp of Stop"].dt.date
                    <= end_date
                )
            ]

    # -------------------------------
    # District
    # -------------------------------
    if "District" in filtered_df.columns:

        district = st.sidebar.multiselect(
            "District",
            sorted(filtered_df["District"].dropna().unique())
        )

        if district:
            filtered_df = filtered_df[
                filtered_df["District"].isin(district)
            ]

    # -------------------------------
    # Location
    # -------------------------------
    if "Location" in filtered_df.columns:

        location = st.sidebar.multiselect(
            "Location",
            sorted(filtered_df["Location"].dropna().unique())
        )

        if location:
            filtered_df = filtered_df[
                filtered_df["Location"].isin(location)
            ]

    # -------------------------------
    # Violation Category
    # -------------------------------
    if "Violation_Category" in filtered_df.columns:

        violation = st.sidebar.multiselect(
            "Violation Category",
            sorted(filtered_df["Violation_Category"].dropna().unique())
        )

        if violation:
            filtered_df = filtered_df[
                filtered_df["Violation_Category"].isin(violation)
            ]

    # -------------------------------
    # Vehicle Category
    # -------------------------------
    if "Vehicle_Category" in filtered_df.columns:

        vehicle = st.sidebar.multiselect(
            "Vehicle Category",
            sorted(filtered_df["Vehicle_Category"].dropna().unique())
        )

        if vehicle:
            filtered_df = filtered_df[
                filtered_df["Vehicle_Category"].isin(vehicle)
            ]

    # -------------------------------
    # Vehicle Make
    # -------------------------------
    if "Make" in filtered_df.columns:

        make = st.sidebar.multiselect(
            "Vehicle Make",
            sorted(filtered_df["Make"].dropna().unique())
        )

        if make:
            filtered_df = filtered_df[
                filtered_df["Make"].isin(make)
            ]

    # -------------------------------
    # Gender
    # -------------------------------
    if "Gender" in filtered_df.columns:

        gender = st.sidebar.multiselect(
            "Gender",
            sorted(filtered_df["Gender"].dropna().unique())
        )

        if gender:
            filtered_df = filtered_df[
                filtered_df["Gender"].isin(gender)
            ]

    # -------------------------------
    # Race
    # -------------------------------
    if "Race" in filtered_df.columns:

        race = st.sidebar.multiselect(
            "Race",
            sorted(filtered_df["Race"].dropna().unique())
        )

        if race:
            filtered_df = filtered_df[
                filtered_df["Race"].isin(race)
            ]

    # -------------------------------
    # Accident
    # -------------------------------
    if "Accident" in filtered_df.columns:

        accident = st.sidebar.multiselect(
            "Accident",
            sorted(filtered_df["Accident"].dropna().unique())
        )

        if accident:
            filtered_df = filtered_df[
                filtered_df["Accident"].isin(accident)
            ]

    # -------------------------------
    # Search Conducted
    # -------------------------------
    if "Search Conducted" in filtered_df.columns:

        search = st.sidebar.multiselect(
            "Search Conducted",
            sorted(filtered_df["Search Conducted"].dropna().unique())
        )

        if search:
            filtered_df = filtered_df[
                filtered_df["Search Conducted"].isin(search)
            ]

    # -------------------------------
    # Display Records
    # -------------------------------
    st.sidebar.markdown("---")
    st.sidebar.success(
        f"Showing {len(filtered_df):,} records"
    )

    return filtered_df