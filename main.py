
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sample_dataset.csv")

print("Original Shape:", df.shape)

# Missing values
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Sales"].fillna(df["Sales"].median(), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Outlier handling (Sales)
Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5*IQR
upper = Q3 + 1.5*IQR

df_clean = df[(df["Sales"] >= lower) & (df["Sales"] <= upper)]

print("Cleaned Shape:", df_clean.shape)

df_clean.to_csv("cleaned_dataset.csv", index=False)

# Visualization
sales_by_cat = df_clean.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,4))
sales_by_cat.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.close()

print("Project completed.")
