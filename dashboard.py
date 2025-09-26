import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Bug Trends Dashboard", page_icon="🐞", layout="wide")
sns.set(style="whitegrid")

# -------------------------------
# Load Dataset
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("processed_bugs.csv")  # use your cleaned dataset
    df["creation_ts"] = pd.to_datetime(df["creation_ts"], errors="coerce")
    df["delta_ts"] = pd.to_datetime(df["delta_ts"], errors="coerce")
    df["resolution_time_days"] = (df["delta_ts"] - df["creation_ts"]).dt.days
    return df

df = load_data()

st.title("🐞 Bug Trends Dashboard")
st.write("Analyze bug patterns over time, severity, and components.")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("🔍 Filters")

severity_filter = st.sidebar.multiselect(
    "Select Bug Severity:",
    options=df["bug_severity"].unique(),
    default=df["bug_severity"].unique()
)

date_range = st.sidebar.date_input(
    "Select Date Range:",
    [df["creation_ts"].min(), df["creation_ts"].max()]
)

# Apply Filters
filtered_df = df[
    (df["bug_severity"].isin(severity_filter)) &
    (df["creation_ts"].between(pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])))
]

# -------------------------------
# KPIs
# -------------------------------
total_bugs = len(filtered_df)
avg_resolution = round(filtered_df["resolution_time_days"].mean(), 2)

st.subheader("📊 Key Metrics")
col1, col2 = st.columns(2)
col1.metric("Total Bugs", total_bugs)
col2.metric("Avg Resolution Time (days)", avg_resolution)

# -------------------------------
# Charts
# -------------------------------
# Bug Count by Severity
st.subheader("Bug Count by Severity")
fig1, ax1 = plt.subplots(figsize=(6,4))
sns.countplot(x="bug_severity", data=filtered_df, order=filtered_df["bug_severity"].value_counts().index, ax=ax1)
plt.xticks(rotation=45)
st.pyplot(fig1)

# Bugs Over Time
st.subheader("Bugs Reported Over Time")
bugs_per_month = filtered_df.groupby(filtered_df["creation_ts"].dt.to_period("M")).size()
fig2, ax2 = plt.subplots(figsize=(8,4))
bugs_per_month.plot(kind="line", marker="o", ax=ax2)
ax2.set_ylabel("Number of Bugs")
st.pyplot(fig2)

# Resolution Time by Severity
st.subheader("Median Resolution Time by Severity")
fig3, ax3 = plt.subplots(figsize=(6,4))
sns.barplot(x="bug_severity", y="resolution_time_days", data=filtered_df, estimator="median", ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)

# Bugs by Component (Top 10)
if "component" in filtered_df.columns:
    st.subheader("Top 10 Components with Most Bugs")
    top_components = filtered_df["component"].value_counts().nlargest(10)
    fig4, ax4 = plt.subplots(figsize=(8,4))
    sns.barplot(x=top_components.index, y=top_components.values, ax=ax4)
    plt.xticks(rotation=45)
    st.pyplot(fig4)
