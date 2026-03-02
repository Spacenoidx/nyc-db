import os
from sqlalchemy import create_engine
import pandas as pd
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("HOST")
port = os.getenv("PORT")

print(f"Testing connection to {host}:{port}...")