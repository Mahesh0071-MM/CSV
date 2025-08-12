import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = "C:\Czekanowsky\Czekanowsky\czekanowsky\Datasets.csv"  # <-- change this to your filename
OUT_DIR = Path("analysis_output")
OUT_DIR.mkdir(parents=True, exist_ok=True)
try:
    df = pd.read_csv(DATA_PATH)
except FileNotFoundError:
    raise FileNotFoundError(f"Could not find '{DATA_PATH}'. Upload your CSV or update DATA_PATH variable.")

print("Data loaded successfully!\n")
print("Shape:", df.shape)
print("Columns:\n", df.columns.tolist())
print('\n--- head() ---')
print(df.head())
print('\n--- info() ---')
print(df.info())

print('\n--- isnull().sum() ---')
print(df.isnull().sum())

print('\n--- describe() ---')
print(df.describe(include='all'))

if 'OrderDate' in df.columns:
    df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
if set(['Quantity', 'UnitPrice']).issubset(df.columns):
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    print('\nCreated TotalPrice column.')
if 'TotalPrice' in df.columns:
    missing_tp = df['TotalPrice'].isnull().sum()
    print(f"Missing TotalPrice: {missing_tp}")
essential_cols = []
if 'CustomerID' in df.columns:
    essential_cols.append('CustomerID')
if 'OrderID' in df.columns:
    essential_cols.append('OrderID')
if essential_cols:
    before = len(df)
    df = df.dropna(subset=essential_cols)
    after = len(df)
    print(f"Dropped {before-after} rows with missing essential columns: {essential_cols}")
if 'Product' in df.columns and 'TotalPrice' in df.columns:
    sales_by_product = df.groupby('Product', dropna=False)['TotalPrice'].sum().sort_values(ascending=False)
    print('\nTop products by total sales:\n', sales_by_product.head())
    sales_by_product.to_csv(OUT_DIR / 'sales_by_product.csv')
if 'Region' in df.columns and 'TotalPrice' in df.columns:
    sales_by_region = df.groupby('Region', dropna=False)['TotalPrice'].sum().sort_values(ascending=False)
    print('\nSales by region:\n', sales_by_region)
    sales_by_region.to_csv(OUT_DIR / 'sales_by_region.csv')
if 'OrderDate' in df.columns and 'TotalPrice' in df.columns:
    df['Month'] = df['OrderDate'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['TotalPrice'].sum().sort_index()
    print('\nMonthly sales:\n', monthly_sales.head())
    monthly_sales.to_csv(OUT_DIR / 'monthly_sales.csv')
if 'TotalPrice' in df.columns:
    high_value = df.loc[df['TotalPrice'] > df['TotalPrice'].quantile(0.90)]
    print(f"\nHigh-value orders (top 10%): {len(high_value)} rows")

print('\nloc example (by label): rows 0:5 and columns by name')
print(df.loc[df.index[0:5], df.columns[0:5]].head())

print('\niloc example (by integer positions): first 3 rows, first 3 cols')
print(df.iloc[0:3, 0:3])
plt.rcParams.update({'figure.max_open_warning': 0})

if 'sales_by_product' in locals():
    plt.figure(figsize=(10,6))
    sales_by_product.head(10).plot(kind='bar')
    plt.title('Top 10 Products by Total Sales')
    plt.ylabel('Total Sales')
    plt.tight_layout()
    plt.savefig(OUT_DIR / 'top10_products.png')
    plt.show()

if 'sales_by_region' in locals():
    plt.figure(figsize=(7,7))
    sales_by_region.plot(kind='pie', autopct='%1.1f%%', startangle=140)
    plt.ylabel('')
    plt.title('Sales Distribution by Region')
    plt.tight_layout()
    plt.savefig(OUT_DIR / 'sales_by_region.png')
    plt.show()
if 'monthly_sales' in locals():
    plt.figure(figsize=(10,5))
    monthly_sales.index = monthly_sales.index.to_timestamp()
    monthly_sales.plot(marker='o')
    plt.title('Monthly Sales')
    plt.ylabel('Total Sales')
    plt.tight_layout()
    plt.savefig(OUT_DIR / 'monthly_sales.png')
    plt.show()
if 'TotalPrice' in df.columns:
    plt.figure(figsize=(8,4))
    df['TotalPrice'].dropna().plot(kind='hist', bins=30)
    plt.title('Distribution of Order Values')
    plt.xlabel('TotalPrice')
    plt.tight_layout()
    plt.savefig(OUT_DIR / 'order_value_hist.png')
    plt.show()
clean_path = OUT_DIR / 'cleaned_data.csv'
df.to_csv(clean_path, index=False)
print(f"Cleaned dataset saved to: {clean_path}")
readme = " "
print(readme)

with open(OUT_DIR / 'README_snippet.txt', 'w') as f:
    f.write(readme)

