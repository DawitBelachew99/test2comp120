# analyze sales data from csv file and calculate total sales, category-wise sales, top product and region-wise distribution
import pandas as pd
# read csv data into dataframe
data = pd.read_csv('sales_data.csv')
print(data.head())
# calculate total sales
data['TotalSales'] = data['Quantity'] * data['Price']

# total sales by category
category_sales = data.groupby('Category')['TotalSales'].sum()

print("\nTotal Sales by Category:")
print(category_sales)