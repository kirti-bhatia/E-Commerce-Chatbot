import pandas as pd
import sqlite3
from pathlib import Path

# Database and CSV file paths

csv_path = 'C:\\Users\\Kirti Bhatia\\PycharmProjects\\ecommerce chatbot\\app\\resources\\flipkart_data.csv'


db_path = Path(__file__).parent / "flipkart_data.db"

# Connect to SQLite database (creates one if not exists)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create the product table if it does not exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS product (
    product_link TEXT,
    title TEXT,
    brand TEXT,
    price INTEGER,
    discount FLOAT,
    avg_rating FLOAT,
    total_ratings INTEGER
);
''')

# Commit the table creation
conn.commit()

# Read CSV file using pandas
df = pd.read_csv(csv_path)

print(df.shape)
print(df.head())

# Insert data into the product table
df.to_sql('product', conn, if_exists='replace', index=False)

print("DB PATH:", db_path.resolve())

# Close the connection
conn.close()

print("Data inserted successfully!")
