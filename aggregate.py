import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

print(df.head())
print(df.columns)
# ==========================================
# Q1: Revenue by Region
# Business Question: Which region generates
# the most total sales revenue?
# ==========================================

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print("\nQ1: Revenue by Region")
print(region_revenue)

plt.figure(figsize=(10, 6))
plt.bar(region_revenue["region"], region_revenue["revenue"],
        color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_revenue.iloc[0]

print(f"The {top_region['region']} region generated the most revenue at ${top_region['revenue']:,.2f}.")
# The South region generated the most revenue at $610,185.68,
# approximately 28.56% above the average regional revenue.
# ==========================================
# Q2: Monthly Revenue Trend
# Business Question: Which month generates
# the highest sales revenue?
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

print("\nQ2: Monthly Revenue Trend")
print(monthly_revenue)

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"],
         marker="o", color="steelblue", linewidth=2)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.ticklabel_format(style="plain", axis="y")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
average_monthly = monthly_revenue["revenue"].mean()

percent_above = ((peak_month["revenue"] - average_monthly)
                 / average_monthly) * 100

print(f"Peak month: {int(peak_month['month'])}")
print(f"Peak revenue: ${peak_month['revenue']:,.2f}")
print(f"Average monthly revenue: ${average_monthly:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")
# December generated the highest monthly revenue at $200,429.03,
# which was 25.88% above the average monthly revenue of $159,227.95.