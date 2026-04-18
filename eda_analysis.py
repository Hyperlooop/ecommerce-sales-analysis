import pandas as pd

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv', encoding='latin1')

# Step 1: Check the data
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

# Step 2: Remove rows where CustomerID is missing
df.dropna(subset=['CustomerID'], inplace=True)

# Step 3: Remove cancelled orders (Invoice starts with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

# Step 4: Remove negative or zero quantity and price
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

# Step 5: Add Revenue column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Step 6: Fix date column
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Month'] = df['InvoiceDate'].dt.to_period('M')
df['Year'] = df['InvoiceDate'].dt.year

# Step 7: Save cleaned data
df.to_csv('data/ecommerce_cleaned.csv', index=False)
print("\n✅ Cleaned data saved! Shape:", df.shape)



#EDA

import matplotlib.pyplot as plt
import seaborn as sns

# --- CHART 1: Monthly Revenue Trend ---
monthly_revenue = df.groupby('Month')['Revenue'].sum().reset_index()
monthly_revenue['Month'] = monthly_revenue['Month'].astype(str)

plt.figure(figsize=(12, 5))
sns.lineplot(x='Month', y='Revenue', data=monthly_revenue, marker='o', color='steelblue')
plt.title('Monthly Revenue Trend')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('data/monthly_revenue.png')
plt.show()
print("✅ Chart 1 done - Monthly Revenue")

# --- CHART 2: Top 10 Products by Revenue ---
top_products = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
top_products.plot(kind='barh', color='coral')
plt.title('Top 10 Products by Revenue')
plt.xlabel('Revenue (£)')
plt.tight_layout()
plt.savefig('data/top_products.png')
plt.show()
print("✅ Chart 2 done - Top Products")

# --- CHART 3: Top 10 Countries by Revenue ---
top_countries = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
top_countries.plot(kind='bar', color='mediumseagreen')
plt.title('Top 10 Countries by Revenue')
plt.ylabel('Revenue (£)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('data/top_countries.png')
plt.show()
print("✅ Chart 3 done - Top Countries")

# --- CHART 4: Top 10 Customers by Revenue ---
top_customers = df.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 5))
top_customers.plot(kind='bar', color='mediumpurple')
plt.title('Top 10 Customers by Revenue')
plt.ylabel('Revenue (£)')
plt.tight_layout()
plt.savefig('data/top_customers.png')
plt.show()
print("✅ Chart 4 done - Top Customers")

# --- KEY STATS ---
print("\n📊 KEY STATS:")
print("Total Revenue: £", round(df['Revenue'].sum(), 2))
print("Total Orders :", df['InvoiceNo'].nunique())
print("Total Customers:", df['CustomerID'].nunique())
print("Total Products :", df['Description'].nunique())
print("Top Country    :", df.groupby('Country')['Revenue'].sum().idxmax())