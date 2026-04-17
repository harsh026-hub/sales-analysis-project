import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("output/cleaned_data.csv")

# Sales by Category
sns.barplot(x='Category', y='Sales', data=df)
plt.show()

# Monthly Sales Trend
df.groupby('Month')['Sales'].sum().plot()
plt.show()

# Profit by Region
sns.barplot(x='Region', y='Profit', data=df)
plt.show()