import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("data/transactions.csv")

# Convert text columns into numbers
encoders = {}

categorical_columns = [
    "payment_method",
    "failure_reason",
    "device_type"
]

for column in categorical_columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])
    encoders[column] = encoder

# Features
X = df.drop(columns=["transaction_id", "customer_id", "recovered"])

# Target
y = df["recovered"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Test
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model trained successfully!")
print(f"Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "model/recovery_model.pkl")

# Save encoders
joblib.dump(encoders, "model/encoders.pkl")

print("Model saved successfully!")