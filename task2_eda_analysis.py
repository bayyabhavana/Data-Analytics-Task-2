# =====================================================
# TASK 2 – Exploratory Data Analysis (EDA)
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("========== TASK 2 STARTED ==========\n")

# Load cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

print("Dataset Preview:\n")
print(df.head())

# -----------------------------------------------------
# 1️⃣ Descriptive Statistics
# -----------------------------------------------------

print("\nDescriptive Statistics:\n")
print(df.describe())

print("\nCategory Distribution:\n")
print(df["Product"].value_counts())

# -----------------------------------------------------
# 2️⃣ Top 5 Products by Revenue
# -----------------------------------------------------

top_products = df.groupby("Product")["Purchase_Amount"].sum().sort_values(ascending=False)

print("\nTop Products by Revenue:\n")
print(top_products)

# -----------------------------------------------------
# 3️⃣ Revenue by Gender
# -----------------------------------------------------

gender_revenue = df.groupby("Gender")["Purchase_Amount"].sum()

print("\nRevenue by Gender:\n")
print(gender_revenue)

# -----------------------------------------------------
# 4️⃣ Visualization Section
# -----------------------------------------------------

# Product Revenue Bar Chart
plt.figure()
top_products.plot(kind="bar")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

# Age Distribution Histogram
plt.figure()
plt.hist(df["Customer_Age"], bins=5)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

print("\n========== TASK 2 COMPLETED SUCCESSFULLY ==========")