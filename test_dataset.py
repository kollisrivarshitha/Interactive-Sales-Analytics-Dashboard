import pandas as pd

df = pd.read_csv("data/sales_data.csv")

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Orders:")
print(df["Order_ID"].duplicated().sum())

print("\nSales Summary:")
print(df[["Sales", "Cost", "Profit"]].describe())

print("\nCategories:")
print(df["Category"].unique())

print("\nRegions:")
print(df["Region"].unique())