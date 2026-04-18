import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv('data/ecommerce_cleaned.csv')

# Connect to SQLite (creates the .db file automatically)
conn = sqlite3.connect('data/ecommerce.db')

# Save dataframe as SQL table
df.to_sql('ecommerce', conn, if_exists='replace', index=False)

print("✅ Data loaded into SQLite database!")
print("Total rows inserted:", len(df))

conn.close()