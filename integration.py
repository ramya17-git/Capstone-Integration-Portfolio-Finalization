import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("crowd_data.csv")

# Data Cleaning
df = df.drop_duplicates()
df = df.dropna()
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year

# Basic Statistics
print(df.describe())

# Average Crowd Size by City
city_avg = df.groupby('city')['crowd_size'].mean().sort_values(ascending=False)
plt.figure(figsize=(8,5))
sns.barplot(x=city_avg.index, y=city_avg.values)
plt.title("Average Crowd Size by City")
plt.xlabel("City")
plt.ylabel("Average Crowd Size")
plt.show()

# Monthly Trend
monthly_avg = df.groupby('month')['crowd_size'].mean()
plt.figure(figsize=(8,5))
sns.lineplot(x=monthly_avg.index, y=monthly_avg.values, marker='o')
plt.title("Average Crowd Size by Month")
plt.xlabel("Month")
plt.ylabel("Average Crowd Size")
plt.show()

# Event Type Analysis
event_avg = df.groupby('event_type')['crowd_size'].mean().sort_values(ascending=False)
plt.figure(figsize=(8,5))
sns.barplot(x=event_avg.index, y=event_avg.values)
plt.title("Average Crowd Size by Event Type")
plt.xlabel("Event Type")
plt.ylabel("Average Crowd Size")
plt.show()

# Severity Distribution
df['severity'] = pd.cut(df['crowd_size'], bins=[0,500,1000,1500,2000,5000], labels=["Low","Medium","High","Very High","Extreme"])
severity_count = df['severity'].value_counts().sort_index()
plt.figure(figsize=(8,5))
sns.barplot(x=severity_count.index, y=severity_count.values)
plt.title("Severity Distribution")
plt.xlabel("Severity")
plt.ylabel("Count")
plt.show()

# Key Insights
print("\n===== KEY INSIGHTS =====")
print(f"City with highest average crowd: {city_avg.idxmax()}")
print(f"Month with highest crowd: {monthly_avg.idxmax()}")
print(f"Event type with highest crowd: {event_avg.idxmax()}")
print("\nSeverity Distribution:\n", severity_count)

# Recommendations
print("\n===== RECOMMENDATIONS =====")
print("1. Deploy additional staff in high-density cities during peak months.")
print("2. Monitor large-scale festivals and political rallies closely.")
print("3. Use insights to improve public safety and resource planning.")