
import pandas as pd
import numpy as np


# 1. Load dataset
def load_data(file_path="data/sales_data.csv"):

    try:
        df = pd.read_csv(file_path)

        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        print("Dataset loaded successfully!")

        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )


# 2. Clean dataset
def clean_data(df):

    df = df.copy()

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["Order_ID"])

    # Remove records missing essential information
    required_columns = [
        "Order_ID",
        "Date",
        "Customer_ID",
        "Region",
        "Category",
        "Product",
        "Quantity",
        "Unit_Price",
        "Discount_Percent",
        "Sales",
        "Cost",
        "Profit"
    ]

    df = df.dropna(subset=required_columns)

    # Validate numerical values
    df = df[
        (df["Quantity"] > 0) &
        (df["Unit_Price"] >= 0) &
        (df["Discount_Percent"].between(0, 100)) &
        (df["Sales"] >= 0) &
        (df["Cost"] >= 0)
    ]

    # Recalculate profit for consistency
    df["Profit"] = df["Sales"] - df["Cost"]

    df = df.reset_index(drop=True)

    print("Data cleaning completed!")

    return df


# 3. Validate dataset
def validate_data(df):

    validation_results = {
        "Total Records": len(df),
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Orders": int(
            df["Order_ID"].duplicated().sum()
        ),
        "Invalid Quantity": int(
            (df["Quantity"] <= 0).sum()
        ),
        "Invalid Sales": int(
            (df["Sales"] < 0).sum()
        ),
        "Invalid Cost": int(
            (df["Cost"] < 0).sum()
        )
    }

    return validation_results


# 4. Calculate business KPIs
def calculate_kpis(df):

    total_revenue = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()
    total_customers = df["Customer_ID"].nunique()

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    profit_margin = (
        (total_profit / total_revenue) * 100
        if total_revenue > 0 else 0
    )

    return {
        "Total Revenue": round(total_revenue, 2),
        "Total Profit": round(total_profit, 2),
        "Total Orders": int(total_orders),
        "Total Customers": int(total_customers),
        "Average Order Value": round(
            average_order_value, 2
        ),
        "Profit Margin (%)": round(profit_margin, 2)
    }


# 5. Monthly sales analysis
def monthly_sales(df):

    monthly = df.copy()

    monthly["Month"] = (
        monthly["Date"].dt.to_period("M").astype(str)
    )

    result = monthly.groupby("Month").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique")
    ).reset_index()

    return result


# 6. Category-wise sales analysis
def category_sales(df):

    result = df.groupby("Category").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity_Sold=("Quantity", "sum")
    ).reset_index()

    return result.sort_values(
        by="Revenue",
        ascending=False
    )


# 7. Region-wise sales analysis
def region_sales(df):

    result = df.groupby("Region").agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique")
    ).reset_index()

    return result.sort_values(
        by="Revenue",
        ascending=False
    )


# Main execution
if __name__ == "__main__":

    data = load_data()

    cleaned_data = clean_data(data)

    print("\nDATA VALIDATION")
    print(pd.Series(validate_data(cleaned_data)))

    print("\nBUSINESS KPIs")
    print(pd.Series(calculate_kpis(cleaned_data)))

    print("\nMONTHLY SALES")
    print(monthly_sales(cleaned_data))

    print("\nCATEGORY SALES")
    print(category_sales(cleaned_data))

    print("\nREGIONAL SALES")
    print(region_sales(cleaned_data))
