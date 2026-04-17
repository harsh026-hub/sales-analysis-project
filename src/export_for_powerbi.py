import pandas as pd

df = pd.read_csv("output/cleaned_data.csv")

# KPI Table
summary = pd.DataFrame({
    "Metric": ["Total Sales", "Total Profit"],
    "Value": [df['Sales'].sum(), df['Profit'].sum()]
})

summary.to_csv("output/summary_metrics.csv", index=False)

print("Data exported for Power BI.")