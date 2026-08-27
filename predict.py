import pandas as pd
import joblib

# Load model and encoders
model = joblib.load("model/recovery_model.pkl")
encoders = joblib.load("model/encoders.pkl")

# Example failed payment
payment = {
    "amount": 2499,
    "payment_method": "CARD",
    "failure_reason": "NETWORK_ERROR",
    "attempt_number": 1,
    "customer_age": 21,
    "previous_success_rate": 0.92,
    "time_of_day": 21,
    "device_type": "Android"
}

# Convert to DataFrame
df = pd.DataFrame([payment])

# Encode text values
for column, encoder in encoders.items():
    df[column] = encoder.transform(df[column])

# Predict probability
probability = model.predict_proba(df)[0][1]

print("\n===== RecoverAI Analysis =====")
print(f"Payment Amount: ₹{payment['amount']}")
print(f"Payment Method: {payment['payment_method']}")
print(f"Failure Reason: {payment['failure_reason']}")

print(f"\nRecovery Probability: {probability * 100:.2f}%")

if probability >= 0.80:
    action = "Immediate retry recommended"
elif probability >= 0.60:
    action = "Recommend alternative payment method"
else:
    action = "Schedule a follow-up"

print(f"Recommended Action: {action}")