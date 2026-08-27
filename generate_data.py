import pandas as pd
import random

random.seed(42)

failure_reasons = [
    "NETWORK_ERROR",
    "INSUFFICIENT_FUNDS",
    "CARD_DECLINED",
    "TIMEOUT",
    "AUTHENTICATION_FAILED"
]

payment_methods = ["UPI", "CARD", "NET_BANKING", "WALLET"]
device_types = ["Android", "iOS", "Web"]

data = []

for i in range(5000):

    amount = random.randint(100, 10000)
    payment_method = random.choice(payment_methods)
    failure_reason = random.choice(failure_reasons)

    previous_success_rate = round(random.uniform(0.3, 1.0), 2)
    attempt_number = random.randint(1, 3)
    customer_age = random.randint(18, 60)
    time_of_day = random.randint(0, 23)
    device_type = random.choice(device_types)

    # Simple rules to create realistic recovery outcomes
    recovery_score = previous_success_rate

    if failure_reason == "NETWORK_ERROR":
        recovery_score += 0.15

    elif failure_reason == "TIMEOUT":
        recovery_score += 0.10

    elif failure_reason == "INSUFFICIENT_FUNDS":
        recovery_score -= 0.20

    elif failure_reason == "CARD_DECLINED":
        recovery_score -= 0.15

    if attempt_number > 1:
        recovery_score -= 0.10

    recovered = 1 if recovery_score > 0.65 else 0

    data.append([
        f"TXN{i+1:05d}",
        f"CUST{random.randint(1, 1000):04d}",
        amount,
        payment_method,
        failure_reason,
        attempt_number,
        customer_age,
        previous_success_rate,
        time_of_day,
        device_type,
        recovered
    ])

columns = [
    "transaction_id",
    "customer_id",
    "amount",
    "payment_method",
    "failure_reason",
    "attempt_number",
    "customer_age",
    "previous_success_rate",
    "time_of_day",
    "device_type",
    "recovered"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("data/transactions.csv", index=False)

print("Dataset created successfully!")
print(f"Total transactions: {len(df)}")
print("\nFirst 5 rows:")
print(df.head())