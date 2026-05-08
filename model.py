import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load dataset
try:
    data = pd.read_csv("data.csv")
except:
    print("❌ data.csv not found or empty")
    exit()

# Check columns
required_columns = ["volume", "rpm", "aeration", "kLa"]
if not all(col in data.columns for col in required_columns):
    print("❌ data.csv must contain columns: volume, rpm, aeration, kLa")
    exit()

# Features and target
X = data[["volume", "rpm", "aeration"]]
y = data["kLa"]

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model.pkl")