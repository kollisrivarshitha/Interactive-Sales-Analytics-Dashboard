
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible random data
np.random.seed(42)

# Number of sales transactions
n = 1000

# Product information
products = {
    "Electronics": ["Laptop", "Mobile", "Headphones", "Tablet"],
    "Clothing": ["Shirt", "Jeans", "Jacket", "Shoes"],
    "Furniture": ["Chair", "Table", "Sofa", "Desk"],
    "Accessories": ["Watch", "Bag", "Wallet", "Sunglasses"]
}

regions = ["North", "South", "East", "West", "Central"]

# Generate transaction data
dates = pd.date_range(
    start="2025-01-01",
    end="2025-12-31",
    freq="D"
)

categories = np.random.choice(
    list(products.keys()),
    size=n
)

product_names = [
    np.random.choice(products[category])
    for category in categories
]

quantity = np.random.randint(1, 11, size=n)

unit_prices = {
    "Laptop": 55000,
    "Mobile": 25000,
    "Headphones": 2500,
    "Tablet": 18000,
    "Shirt": 1200,
    "Jeans": 2000,
    "Jacket": 3500,
    "Shoes": 2800,
    "Chair": 4500,
    "Table": 8000,
    "Sofa": 25000,
    "Desk": 7000,
    "Watch": 3000,
    "Bag": 1800,
    "Wallet": 900,
    "Sunglasses": 1500
}

unit_price = np.array([
    unit_prices[product] for product in product_names
])

discount_pct = np.random.choice(
    [0, 5, 10, 15, 20],
    size=n
)

unit_cost = unit_price * np.random.uniform(
    0.50, 0.80, size=n
)

# Calculate sales and profit
gross_sales = quantity * unit_price

discount_amount = gross_sales * discount_pct / 100

sales_amount = gross_sales - discount_amount

profit = sales_amount - (quantity * unit_cost)

# Create DataFrame
df = pd.DataFrame({
    "Order_ID": [f"ORD{i:04d}" for i in range(1, n + 1)],
    "Date": np.random.choice(dates, size=n),
    "Customer_ID": [
        f"CUST{i:04d}"
        for i in np.random.randint(1, 301, size=n)
    ],
    "Region": np.random.choice(regions, size=n),
    "Category": categories,
    "Product": product_names,
    "Quantity": quantity,
    "Unit_Price": unit_price,
    "Discount_Percent": discount_pct,
    "Sales": sales_amount.round(2),
    "Cost": (quantity * unit_cost).round(2),
    "Profit": profit.round(2)
})

# Sort by date
df = df.sort_values("Date").reset_index(drop=True)

# Save CSV
output_path = Path("data/sales_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Sales dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Dataset saved at: {output_path}")

print("\nDataset Preview:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nTotal Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
