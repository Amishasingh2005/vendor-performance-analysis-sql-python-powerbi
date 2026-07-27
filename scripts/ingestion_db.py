import pandas as pd
import os
import logging
import time
from urllib.parse import quote_plus
from sqlalchemy import create_engine

# ---------------- Logging Configuration ----------------
logging.basicConfig(
    filename="ingestion_db.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# ---------------- MySQL Connection ----------------
username = "root"
password = quote_plus("Amisha@2005") 
host = "localhost"
database = "vendor_project"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

# ---------------- Function to Ingest Data ----------------
def ingest_db(df, table_name, engine):

    # Large sales table ko chunks me import karo
    if table_name == "sales":

        first_chunk = True

        for chunk in pd.read_csv("Dataset/sales.csv", chunksize=200000):

            chunk.to_sql(
                name=table_name,
                con=engine,
                if_exists="replace" if first_chunk else "append",
                index=False
            )

            first_chunk = False

    # Baaki tables normal import hongi
    else:

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False
        )
# ---------------- Function to Load CSV Files ----------------
def load_raw_data():
    start = time.time()

    for file in os.listdir("Dataset"):

        if file.endswith(".csv"):

            logging.info(f"Reading File : {file}")

            df = pd.read_csv(os.path.join("Dataset", file))

            print(f"Loading {file} --> {df.shape}")

            table_name = file.replace(".csv", "")

            ingest_db(df, table_name, engine)

            logging.info(f"{table_name} imported successfully.")

    end = time.time()
    total_time = (end - start) / 60

    logging.info("--------------- Ingestion Completed ---------------")
    logging.info(f"Total Time Taken : {total_time:.2f} Minutes")

    print("\nAll files imported successfully!")
    print(f"Total Time Taken : {total_time:.2f} Minutes")

# ---------------- Main ----------------
if __name__ == "__main__":
    load_raw_data()