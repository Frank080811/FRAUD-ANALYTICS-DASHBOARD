import random
import pandas as pd
from datetime import datetime

risk_levels = ["LOW", "MEDIUM", "HIGH"]
payment_methods = ["credit_card", "debit_card", "paypal", "crypto"]
devices = ["mobile", "desktop", "tablet"]
merchants = ["Amazon", "Ebay", "Apple", "Walmart", "Netflix"]


def generate_transaction(transaction_id):

    amount = random.randint(50, 3000)

    risk_score = round(random.uniform(0.1, 0.95), 2)

    risk_level = "HIGH" if risk_score > 0.7 else "MEDIUM" if risk_score > 0.4 else "LOW"

    transaction = {

        "transaction_id": transaction_id,
        "user_id": random.randint(1000, 9999),
        "amount": amount,
        "payment_method": random.choice(payment_methods),
        "device_id": random.choice(devices),
        "merchant": random.choice(merchants),
        "transaction_timestamp": datetime.now(),
        "risk_score": risk_score,
        "risk_level": risk_level
    }

    return pd.DataFrame([transaction])