# -------------------------------
# 1. Import Libraries
# -------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")

# -------------------------------
# 2. Load Dataset
# -------------------------------
# Example: Bugzilla bug reports (from Kaggle)
df = pd.read_csv("bugzilla.csv")

print("Shape:", df.shape)
print(df.head())

# -------------------------------
# 3. Data Cleaning
# -------------------------------
# Convert date fields to datetime
df["creation_ts"] = pd.to_datetime(df["creation_ts"], errors="coerce")
df["delta_ts"] = pd.to_datetime(df["delta_ts"], errors="coerce")

# Handle missing values
df = df.dropna(subset=["creation_ts", "delta_ts", "bug_severity"])

# Create new columns
df["resolution_time_days"] = (df["delta_ts"] - df["creation_ts"]).dt.days

# -------------------------------
# 4. Bug Severity Distribution
# -------------------------------
plt.figure(figsize=(8,5))
sns.countplot(x="bug_severity", data=df, order=df["bug_severity"].value_counts().index)
plt.title("Bug Count by Severity")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 5. Bug Trends Over Time
# -------------------------------
bugs_per_month = df.groupby(df["creation_ts"].dt.to_period("M")).size()

plt.figure(figsize=(10,5))
bugs_per_month.plot(kind="line", marker="o")
plt.title("Bugs Reported Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Bugs")
plt.grid(True)
plt.show()

# -------------------------------
# 6. Average Resolution Time by Severity
# -------------------------------
plt.figure(figsize=(8,5))
sns.barplot(x="bug_severity", y="resolution_time_days", data=df, estimator="median")
plt.title("Median Resolution Time by Severity")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 7. Bugs by Component / Product
# -------------------------------
if "component" in df.columns:
    top_components = df["component"].value_counts().nlargest(10)
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_components.index, y=top_components.values)
    plt.title("Top 10 Components with Most Bugs")
    plt.xticks(rotation=45)
    plt.show()

# -------------------------------
# 8. Save Processed Data for Dashboard
# -------------------------------
df.to_csv("processed_bugs.csv", index=False)
print("Processed data saved → use in Tableau / Power BI / Streamlit")
