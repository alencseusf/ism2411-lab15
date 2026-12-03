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
# Exercise 5: Seaborn Version
# Seaborn provides a cleaner appearance with automatic category
# handling and allows us to reference DataFrame columns directly.

sns.barplot(data=region_revenue, x="region", y="revenue",
            color="steelblue", errorbar=None)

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
# ==========================================
# Q3: Order Size Distribution
# Business Question: What is the typical
# order value, and how are orders distributed?
# ==========================================

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20,
         color="steelblue", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("\nQ3: Order Size Distribution")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")
print(f"Skewness: {skewness:.2f}")
# The distribution is strongly right-skewed, with a mean of $412.76
# and a median of $145.00, making the median a better measure of
# typical order size because unusually large orders inflate the mean.
# ==========================================
# Q4: Average Order Revenue by Product Category
# Business Question: Which product category
# generates the highest average revenue per order?
# ==========================================

category_revenue = df.groupby("product_category")["revenue"].mean().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)

# A horizontal bar chart makes it easy to compare average
# order revenue across product categories and rank their performance.

plt.figure(figsize=(10, 6))

plt.barh(category_revenue["product_category"],
         category_revenue["revenue"],
         color="seagreen")

plt.gca().invert_yaxis()
plt.title("Average Order Revenue by Product Category")
plt.xlabel("Average Order Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.close()

print("\nQ4: Average Order Revenue by Product Category")
print(category_revenue)

top_category = category_revenue.iloc[0]

print(f"Top product category: {top_category['product_category']}")
print(f"Average order revenue: ${top_category['revenue']:,.2f}")
# Electronics generated the highest average order revenue at
# $1,088.36, making it the highest-value product category per order.
# Management could use this information to guide marketing and
# inventory decisions, although revenue does not indicate profitability.