import os
from sqlalchemy import create_engine
import pandas as pd
import urllib.parse
from dotenv import load_dotenv

# Using an 'r' before the string makes backslashes safe
# db_path = r"C:\local_dbs\mv_data.db"

load_dotenv()


# 1. Get the raw password from .env
raw_password = os.getenv("PASSWORD")

# 2. "Escape" the special characters (converts @ to %40)
safe_password = urllib.parse.quote_plus(raw_password)

# 3. Inject the SAFE password into the string
engine = create_engine(f'postgresql://postgres:{safe_password}@localhost:5432/nyc_db')
# Quick test to see if it connects
with engine.connect() as conn:
    print("Connected successfully to PostgreSQL database!")

# URL for NYC Collision Data
url = "https://data.cityofnewyork.us/api/views/h9gi-nx95/rows.csv?accessType=DOWNLOAD"

print("Fetching data... this may take a minute due to file size.")

# Read CSV directly into a DataFrame
# We'll take the first 10,000 rows just to test the connection
df = pd.read_csv(url, nrows=10000, low_memory=False)

# 4. Clean up column names (SQL doesn't like spaces or special characters)
df.columns = [c.replace(' ', '_').replace('(', '').replace(')', '').lower() for c in df.columns]

#get column named "crash_date" and print the first 5 values
print(df['crash_date'].head())

#if column values in "crash_date" are in the format "MM/DD/YYYY", convert them to "YYYY-MM-DD"
df['crash_date'] = pd.to_datetime(df['crash_date'], format='%m/%d/%Y').dt.strftime('%Y-%m-%d')

# if you want to see the cleaned column names, uncomment this line:
print(df.columns.tolist())