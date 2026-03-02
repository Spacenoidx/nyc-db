import os
import pandas as pd
import urllib.parse
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

raw_password = os.getenv("PASSWORD")
safe_password = urllib.parse.quote_plus(raw_password)
print(f"Password found: {raw_password is not None}")
engine = create_engine(f'postgresql://postgres:{safe_password}@localhost:5432/nyc_db')

# Create a tiny 2-row table locally
test_df = pd.DataFrame({'id': [1, 2], 'name': ['test_a', 'test_b']})

try:
    print("Attempting to upload tiny test table...")
    test_df.to_sql('test_table', engine, if_exists='replace', index=False)
    print("✅ SUCCESS! The connection is perfect. Check DBeaver for 'test_table'.")
except Exception as e:
    print(f"❌ Still failing. Error: {e}")