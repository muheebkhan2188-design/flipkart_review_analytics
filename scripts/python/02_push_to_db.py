import pandas as pd
from sqlalchemy import create_engine
import urllib.parse  # <--- Add this import at the top

print("Reading the cleaned CSV file...")
df = pd.read_csv('clean_grooming_market_data.csv')


username = 'postgres'
raw_password = '@Atkn3469' 
host = 'localhost'
port = '5432'
database = 'flipkart_analytics'

print("Encoding credentials...")
safe_password = urllib.parse.quote_plus(raw_password)

print("Connecting to PostgreSQL...")
engine = create_engine(f'postgresql://{username}:{safe_password}@{host}:{port}/{database}')

print("Writing data directly to PostgreSQL (this might take a few seconds)...")
df.to_sql('product_reviews', engine, if_exists='replace', index=False)

print("Database successfully created and populated!")