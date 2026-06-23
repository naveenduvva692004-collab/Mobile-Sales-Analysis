import pandas as pd

data = pd.read_csv("data/mobile_sales.csv")

print("Total Sales:", data["Sales"].sum())
print("Average Sales:", data["Sales"].mean())

brand_sales = data.groupby("Brand")["Sales"].sum()
print("\nSales by Brand:")
print(brand_sales)
