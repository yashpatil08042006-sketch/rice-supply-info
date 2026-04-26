import pandas as pd
import sqlite3
import os
import time

# CSV file path
csv_file = "rice_cleaned_final.csv"

# Database file name
db_file = "rice_database.db"

# Table name
table_name = "rice_data"


def csv_to_database():
    try:
        print("Reading CSV file...")

        # Read CSV
        df = pd.read_csv(csv_file)

        print("Connecting to database...")

        # Connect database
        conn = sqlite3.connect(db_file)

        # Insert data into database
        df.to_sql(table_name, conn, if_exists='replace', index=False)

        conn.close()

        print("Data successfully inserted into database ✅")

    except Exception as e:
        print("Error:", e)


# Automation loop (runs every 60 seconds)
while True:
    csv_to_database()
    print("Waiting for next update...\n")
    time.sleep(60)