# analyze sales data from csv file and calculate total sales, category-wise sales, top product and region-wise distribution
import pandas as pd
# read csv data into dataframe
data = pd.read_csv('sales_data.csv')
print(data.head())