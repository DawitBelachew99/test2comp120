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

# top selling product
product_sales = data.groupby('Product')['TotalSales'].sum()
top_product = product_sales.idxmax()

# region-wise sales
region_sales = data.groupby('Region')['TotalSales'].sum()

# filter orders where sales > 200
high_sales = data[data['TotalSales'] > 200]

print("\nTop Selling Product:")
print(top_product)

print("\nRegion-wise Sales:")
print(region_sales)

print("\nOrders with Sales > 200:")
print(high_sales)