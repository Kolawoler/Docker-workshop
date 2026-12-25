#!/usr/bin/env python
# coding: utf-8

# In[74]:


import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import argparse


# In[75]:

def main(args):
    user = args.user
    password = args.password
    host = args.host
    port = args.port
    db = args.db
    table_name = args.table_name
    url = args.url

    dtype = {
        "VendorID": "Int64",
        "passenger_count": "Int64",
        "trip_distance": "float64",
        "RatecodeID": "Int64",
        "store_and_fwd_flag": "string",
        "PULocationID": "Int64",
        "DOLocationID": "Int64",
        "payment_type": "Int64",
        "fare_amount": "float64",
        "extra": "float64",
        "mta_tax": "float64",
        "tip_amount": "float64",
        "tolls_amount": "float64",
        "improvement_surcharge": "float64",
        "total_amount": "float64",
        "congestion_surcharge": "float64"
    }

    parse_dates = ["tpep_pickup_datetime", "tpep_dropoff_datetime"]

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{db}")

    df_chunks = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        chunksize=100000,
        iterator=True
    )

    first_chunk = next(df_chunks)
    first_chunk.head(0).to_sql(name=table_name, con= engine, if_exists = 'replace')
    first_chunk.to_sql(name=table_name, con=engine, if_exists='append')
    print("first chunk ingested")

    for df in tqdm(df_chunks, desc=f"Ingesting {table_name}"):
        df.to_sql(name=table_name, con=engine, if_exists='append')

    print(f"Done ingesting to {table_name}")

if __name__ =='__main__':
    parser = argparse.ArgumentParser(description='Ingest CSV data to Postgres')
    parser.add_argument('--user', required=True, help='Postgres username')
    parser.add_argument('--password', required=True, help='Postgres password')
    parser.add_argument('--host', required=True, help='Postgres host')
    parser.add_argument('--port', required=True, help='Postgres port')
    parser.add_argument('--db', required=True, help='Database name')
    parser.add_argument('--table_name', required=True, help='Target table')
    parser.add_argument('--url', required=True, help='CSV file URL')

    args = parser.parse_args()
    main(args)
    


