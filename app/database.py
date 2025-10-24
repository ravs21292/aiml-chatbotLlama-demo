import psycopg2
import pandas as pd
from config import DB_CONFIG

# Connect to PostgreSQL
def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

# Fetch unclassified leads
def fetch_unclassified_leads():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, description FROM leads WHERE category IS NULL")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return pd.DataFrame(rows, columns=["id", "description"])

# Update leads with classification
def update_lead_classifications(leads_df):
    conn = get_db_connection()
    cur = conn.cursor()
    for _, row in leads_df.iterrows():
        cur.execute("UPDATE leads SET category=%s WHERE id=%s", (row["category"], row["id"]))
    conn.commit()
    cur.close()
    conn.close()
