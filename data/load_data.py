import pandas as pd
import sqlite3

def load_data():

    conn = sqlite3.connect("fraud_monitoring.db")

    transactions = pd.read_sql("SELECT * FROM transactions", conn)
    risk_scores = pd.read_sql("SELECT * FROM risk_scores", conn)
    devices = pd.read_sql("SELECT * FROM device_fingerprints", conn)

    transactions["transaction_timestamp"] = pd.to_datetime(
        transactions["transaction_timestamp"]
    )

    transactions["date"] = transactions["transaction_timestamp"].dt.date

    merged = transactions.merge(
        risk_scores,
        on="transaction_id",
        how="left"
    )

    merged = merged.rename(columns={"user_id_x":"user_id"})

    return transactions, risk_scores, devices, merged