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

# 5. Push to your local SQLite
df.to_sql(
    'nyc_collisions', 
    engine, 
    if_exists='replace', 
    index=False, 
    chunksize=500,   # Sends 500 rows at a time
    method='multi'   # Groups them into a single INSERT for speed
)

print("Success! Table 'nyc_collisions' created in your SQLite DB.")