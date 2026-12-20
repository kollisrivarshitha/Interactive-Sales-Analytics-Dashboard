
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

from utils.data_processing import load_data, clean_data


# Create folder to store EDA charts
OUTPUT_DIR = Path("reports/eda_charts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 1. Monthly Sales Analysis
def analyze_monthly_sales(df):

    monthly = df.copy()

    monthly["Month"] = (
        monthly["Date"].dt.to_period("M").astype(str)
    )

    result = monthly.groupby("Month").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique")
    ).reset_index()

    print("\nMONTHLY SALES ANALYSIS")
    print(result)

    fig = px.line(
        result,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "Month": "Month",
            "Revenue": "Revenue (INR)"
        }
    )

    fig.write_html(
        OUTPUT_DIR / "monthly_sales.html"
    )

    return result


# 2. Product Performance Analysis
def analyze_products(df):

    result = df.groupby("Product").agg(
        Revenue=("Sales", "sum"),
        Quantity_Sold=("Quantity", "sum"),
        Profit=("Profit", "sum")
    ).reset_index()

    result = result.sort_values(
        "Quantity_Sold",
        ascending=False
    )

    print("\nTOP 10 SELLING PRODUCTS")
    print(result.head(10))

    fig = px.bar(
        result.head(10),
        x="Product",
        y="Quantity_Sold",
        color="Quantity_Sold",
        title="Top 10 Best-Selling Products"
    )

    fig.write_html(
        OUTPUT_DIR / "top_products.html"
    )

    return result


# 3. Category Analysis
def analyze_categories(df):

    result = df.groupby("Category").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    ).reset_index()

    print("\nCATEGORY-WISE PERFORMANCE")
    print(result)

    fig = px.bar(
        result,
        x="Category",
        y="Revenue",
        color="Category",
        title="Revenue by Product Category"
    )

    fig.write_html(
        OUTPUT_DIR / "category_sales.html"
    )

    return result


# 4. Regional Analysis
def analyze_regions(df):

    result = df.groupby("Region").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique")
    ).reset_index()

    result = result.sort_values(
        "Revenue",
        ascending=False
    )

    print("\nREGIONAL SALES PERFORMANCE")
    print(result)

    fig = px.bar(
        result,
        x="Region",
        y="Revenue",
        color="Region",
        title="Revenue by Region"
    )

    fig.write_html(
        OUTPUT_DIR / "regional_sales.html"
    )

    return result


# 5. Customer Analysis
def analyze_customers(df):

    result = df.groupby("Customer_ID").agg(
        Total_Spending=("Sales", "sum"),
        Total_Orders=("Order_ID", "nunique"),
        Total_Quantity=("Quantity", "sum")
    ).reset_index()

    result = result.sort_values(
        "Total_Spending",
        ascending=False
    )

    print("\nTOP 10 CUSTOMERS")
    print(result.head(10))

    fig = px.bar(
        result.head(10),
        x="Customer_ID",
        y="Total_Spending",
        title="Top 10 Customers by Spending"
    )

    fig.write_html(
        OUTPUT_DIR / "top_customers.html"
    )

    return result


# 6. Correlation Analysis
def analyze_correlations(df):

    numeric_data = df[
        [
            "Quantity",
            "Unit_Price",
            "Sales",
            "Cost",
            "Profit"
        ]
    ]

    correlation = numeric_data.corr()

    print("\nCORRELATION ANALYSIS")
    print(correlation.round(2))

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Sales Correlation Heatmap"
    )

    fig.write_html(
        OUTPUT_DIR / "correlation_heatmap.html"
    )

    return correlation


# 7. Generate Business Insights
def generate_insights(
    monthly,
    products,
    categories,
    regions,
    customers
):

    print("\n" + "=" * 50)
    print("KEY BUSINESS INSIGHTS")
    print("=" * 50)

    best_month = monthly.loc[
        monthly["Revenue"].idxmax()
    ]

    best_product = products.iloc[0]

    best_category = categories.loc[
        categories["Revenue"].idxmax()
    ]

    best_region = regions.iloc[0]

    best_customer = customers.iloc[0]

    print(
        f"\nHighest Revenue Month: {best_month['Month']}"
    )

    print(
        f"Monthly Revenue: ₹{best_month['Revenue']:,.2f}"
    )

    print(
        f"\nBest-Selling Product: {best_product['Product']}"
    )

    print(
        f"Quantity Sold: {best_product['Quantity_Sold']}"
    )

    print(
        f"\nHighest Revenue Category: {best_category['Category']}"
    )

    print(
        f"Category Revenue: ₹{best_category['Revenue']:,.2f}"
    )

    print(
        f"\nBest Performing Region: {best_region['Region']}"
    )

    print(
        f"Regional Revenue: ₹{best_region['Revenue']:,.2f}"
    )

    print(
        f"\nHighest Spending Customer: {best_customer['Customer_ID']}"
    )

    print(
        f"Customer Spending: ₹{best_customer['Total_Spending']:,.2f}"
    )


# MAIN EXECUTION
# Keep this block at the bottom of the file

if __name__ == "__main__":

    print("\nStarting Exploratory Data Analysis...")

    # Load dataset
    df = load_data()

    # Clean dataset
    df = clean_data(df)

    # Perform analysis
    monthly = analyze_monthly_sales(df)

    products = analyze_products(df)

    categories = analyze_categories(df)

    regions = analyze_regions(df)

    customers = analyze_customers(df)

    # Correlation analysis
    analyze_correlations(df)

    # Generate business insights
    generate_insights(
        monthly,
        products,
        categories,
        regions,
        customers
    )

    print("\n" + "=" * 50)
    print("EDA COMPLETED SUCCESSFULLY!")
    print(f"Charts saved in: {OUTPUT_DIR}")
    print("=" * 50)
