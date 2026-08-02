import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
df = pd.read_csv("dataset.csv")

# Convert transport to numbers
le = LabelEncoder()
df["Transport"] = le.fit_transform(df["Transport"])

# Features and Target
X = df[["Transport", "Electricity", "Plastic"]]
y = df["EcoScore"]

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model and encoder
joblib.dump(model, "eco_model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("✅ Model trained and saved successfully!")