import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load raw sales data
df = pd.read_csv("sales_data.csv")

# Set style for better look
sns.set(style="whitegrid")

# -------------------------------
# 1. Line Chart – Monthly Sales Trend
# -------------------------------
plt.figure(figsize=(8,5))
sns.lineplot(x="Month", y="Sales", data=df, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.show()

# -------------------------------
# 2. Bar Chart – Sales by Category
# -------------------------------
plt.figure(figsize=(7,5))
sns.barplot(x="Category", y="Sales", data=df)
plt.title("Sales Comparison by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# 3. Pie Chart – Sales Distribution by Region
# -------------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(6,6))
plt.pie(region_sales, labels=region_sales.index, autopct='%1.1f%%', startangle=90)
plt.title("Sales Distribution by Region")
plt.show()

# -------------------------------
# 4. Box Plot – Sales Variability
# -------------------------------
plt.figure(figsize=(7,5))
sns.boxplot(x="Category", y="Sales", data=df)
plt.title("Sales Distribution Across Categories")
plt.show()

# -------------------------------
# 5. Scatter Plot – Category vs Sales
# -------------------------------
plt.figure(figsize=(7,5))
sns.scatterplot(x="Category", y="Sales", data=df, s=120)
plt.title("Sales Spread by Product Category")
plt.show()