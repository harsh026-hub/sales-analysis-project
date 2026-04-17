import pandas as pd

def analyze_data(df):

    # Total Sales
    total_sales = df['Sales'].sum()

    # Profit
    total_profit = df['Profit'].sum()

    # Sales by Category
    category_sales = df.groupby('Category')['Sales'].sum()

    # Top 5 Products
    top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5)

    # Region Performance
    region_sales = df.groupby('Region')['Sales'].sum()

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "category_sales": category_sales,
        "top_products": top_products,
        "region_sales": region_sales
    }


if __name__ == "__main__":
    df = pd.read_csv("output/cleaned_data.csv")

    results = analyze_data(df)

    print("\n--- Analysis ---")
    print("Total Sales:", results["total_sales"])
    print("Total Profit:", results["total_profit"])
    print("\nCategory Sales:\n", results["category_sales"])
    print("\nTop Products:\n", results["top_products"])
    print("\nRegion Sales:\n", results["region_sales"])