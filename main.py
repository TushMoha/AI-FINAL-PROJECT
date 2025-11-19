"""
main.py
Trains a Random Forest model for predicting water potability.
"""

import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------------------------------

# 1. LOAD DATA

# -----------------------------------------------------

train_df = pd.read_csv("Water Probability/train_dataset.csv")
test_df = pd.read_csv("Water Probability/test_dataset.csv")

# -----------------------------------------------------

# 2. CLEAN DATA – fill missing values

# -----------------------------------------------------

train_df = train_df.fillna(train_df.median())
test_df = test_df.fillna(test_df.median())

# -----------------------------------------------------

# 3. SPLIT FEATURES AND LABEL

# Potability is our prediction target (0 or 1)

# -----------------------------------------------------

X_train = train_df.drop("Potability", axis=1)
y_train = train_df["Potability"]

X_test = test_df.copy()   # No label in test data

# -----------------------------------------------------

# 4. SCALE FEATURES

# -----------------------------------------------------

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -----------------------------------------------------

# 5. TRAIN RANDOM FOREST MODEL

# -----------------------------------------------------

model = RandomForestClassifier(
n_estimators=300,
random_state=42
)
model.fit(X_train_scaled, y_train)

# -----------------------------------------------------

# 6. EVALUATION (OPTIONAL — ONLY IF TEST LABELS EXIST)

# If your test data does NOT have labels, skip evaluation

# -----------------------------------------------------

print("\nMODEL TRAINING COMPLETE!")

# -----------------------------------------------------

# 7. SAVE MODEL

# -----------------------------------------------------

joblib.dump(model, "random_forest_model.pkl")
print("Model saved as random_forest_model.pkl")
