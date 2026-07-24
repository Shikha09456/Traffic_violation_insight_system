# 🚔 Traffic Violation Insight Dashboard

An interactive **Traffic Violation Analytics Dashboard** built using **Streamlit**, **Plotly**, and **Pandas** to analyze traffic violation patterns, accident trends, driver demographics, vehicle information, and geographical hotspots.

This project transforms raw traffic violation records into meaningful business insights through data cleaning, exploratory data analysis (EDA), and interactive visualizations.

---

## 📌 Project Overview

Traffic violations generate large volumes of data that can be analyzed to improve road safety, identify high-risk locations, and understand driver behavior.

This dashboard enables users to:

- Analyze traffic violations interactively
- Filter data based on multiple criteria
- Explore trends over time
- Identify accident hotspots
- Study driver demographics
- Analyze vehicle information
- Download filtered datasets

---

# 📂 Project Structure

```
Traffic_violation_insight_system/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── cleaned_final_df.csv
│
├── utils/
│   ├── __init__.py
│   ├── load_data.py
│   ├── filters.py
│   ├── metrics.py
│   ├── charts.py
│   └── map.py
│
└── notebooks/
    ├── Data_Cleaning.ipynb
    └── EDA.ipynb
```

---

# 📊 Dashboard Features

## 📈 Interactive Filters

Users can filter the dashboard using:

- Date Range
- District
- Location
- Vehicle Category
- Vehicle Make
- Gender
- Race
- Violation Category
- Accident
- Search Conducted

All charts and KPI cards update dynamically based on selected filters.

---

# 📌 KPI Cards

The dashboard displays important traffic statistics such as:

- Total Traffic Violations
- Accident Cases
- Personal Injury Cases
- Property Damage Cases
- Fatal Cases
- Alcohol Related Stops
- Search Conducted
- Commercial Vehicles
- Top Vehicle Make
- High Risk Area
- Most Common Violation

---

# 📊 Visualizations

### Traffic Trends

- Monthly Traffic Violations
- Hourly Traffic Violations
- Weekday Analysis

---

### Violation Analysis

- Top 10 Violation Categories
- Violation Distribution

---

### Vehicle Analysis

- Vehicle Category Distribution
- Top Vehicle Makes
- Top Vehicle Models

---

### Driver Demographics

- Gender Distribution
- Race Distribution

---

### Accident Analysis

- Accident Distribution
- Personal Injury Analysis
- Property Damage Analysis
- Fatal Cases

---

### Geographic Analysis

- Interactive Plotly Map
- Top Violation Locations
- District-wise Analysis

---

# 📈 Exploratory Data Analysis (EDA)

The dataset was analyzed to answer key business questions such as:

- What are the most common traffic violations?
- Which locations have the highest number of violations?
- How do violations vary by hour, weekday, and month?
- Which vehicle categories are most frequently involved?
- Do demographics correlate with certain violation types?
- How often do violations involve accidents or injuries?
- Which areas are considered high-risk?

---

# 🧹 Data Cleaning

The following preprocessing steps were performed:

- Removed duplicate records
- Handled missing values
- Converted timestamp columns to datetime
- Extracted:
  - Hour
  - Weekday
  - Month
  - Year
- Cleaned categorical variables
- Standardized column names
- Validated latitude and longitude values
- Created derived features for dashboard analysis

---

# 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Folium
- Streamlit-Folium
- Matplotlib
- Seaborn

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Traffic_violation_insight_system.git
```

Move into the project

```bash
cd Traffic_violation_insight_system
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📷 Dashboard Preview

## Dashboard Overview

(Add dashboard screenshot here)

---

## Geographic Analysis

(Add map screenshot here)

---

## Traffic Trends

(Add trends screenshot here)

---

# 📂 Dataset

The dashboard uses a cleaned traffic violation dataset containing information about:

- Date and Time
- Location
- District
- Driver Demographics
- Vehicle Details
- Violation Category
- Accident Information
- Search Details
- Commercial Vehicle Information

---

# 📌 Future Improvements

- Machine Learning model for accident prediction
- Traffic violation forecasting
- Real-time traffic data integration
- AI-generated dashboard insights
- PDF report generation
- Export charts as images
- Advanced map clustering
- Dark mode theme
- User authentication

---

# 📚 Key Insights

The dashboard helps identify:

- High-risk traffic locations
- Peak violation hours
- Most common traffic violations
- Frequently involved vehicle makes
- Driver demographic patterns
- Accident-prone violations

These insights can support traffic authorities in improving road safety and optimizing enforcement strategies.

---

# 👨‍💻 Author

**Shikha Kumari**

AI/ML & Generative AI Enthusiast

GitHub: https://github.com/Shikha09456

LinkedIn: www.linkedin.com/in/shikha-6b178126a

---

# ⭐ If you found this project useful, consider giving it a star on GitHub!