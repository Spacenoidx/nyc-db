#get neceessary libraries to create a database on postgres and load data into it
import os
from sqlalchemy import create_engine, inspect
import pandas as pd
import urllib.parse
from dotenv import load_dotenv

load_dotenv()
# 1. Get the raw password from .env
default_db = os.getenv("default_db")
raw_password = os.getenv("PASSWORD")
username = os.getenv("DB_USERNAME")
host = os.getenv("HOST")
# 2. "Escape" the special characters (converts @ to %40)
safe_password = urllib.parse.quote_plus(raw_password)
# 3. Inject the SAFE password into the string
engine = create_engine(f'postgresql://{username}:{safe_password}@{host}/{default_db}',
                    connect_args={'connect_timeout': 10}
                    )



try:
    with engine.connect() as conn:
        print(f"Connected to {default_db}")
        inspector = inspect(engine)
        print("Tables in the database named: ", default_db)
        tables = (inspector.get_table_names())
        print(f"Number of tables: {len(tables)}")
        print("_" * 30, "\n")
        print(*tables, sep='\n')

except Exception as e:
    print(f"Connection failed due to {e}")