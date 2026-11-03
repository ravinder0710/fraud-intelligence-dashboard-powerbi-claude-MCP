"""
HighBridge Fraud Detection Telemetry Validation & Uplift Analysis Script
Validates 37,901 transactions and calculates behavioral risk uplifts.
"""

import pandas as pd
import numpy as np

def validate_and_compute_metrics(csv_path="highbridge_fraud_detection_dataset_2026.csv"):
    df = pd.read_csv(csv_path)
    total_txns = len(df)
    total_vol = df["transaction_amount"].sum()
    fraud_df = df[df["is_fraud"] == 1]
    fraud_cases = len(fraud_df)
    fraud_rate = (fraud_cases / total_txns) * 100
    exposed_vol = fraud_df["transaction_amount"].sum()
    
    # Foreign IP Analysis
    foreign_ip = df[df["is_foreign_ip"] == 1]
    foreign_fraud_rate = (foreign_ip["is_fraud"].sum() / len(foreign_ip)) * 100
    uplift_foreign = foreign_fraud_rate / fraud_rate
    
    print(f"Total Transactions: {total_txns:,}")
    print(f"Total Volume: ₦{total_vol:,.2f}")
    print(f"Confirmed Fraud Rate: {fraud_rate:.2f}% ({fraud_cases:,} cases)")
    print(f"Exposed Capital: ₦{exposed_vol:,.2f}")
    print(f"Foreign IP Fraud Rate: {foreign_fraud_rate:.2f}% ({uplift_foreign:.1f}x uplift)")

if __name__ == "__main__":
    validate_and_compute_metrics()
