import os
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from xgboost import XGBRegressor, plot_importance
from math import sqrt

# ==============================
# 1. Load Data
# ==============================
BASE_DIR = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE_DIR, "data", "daily_demand.csv")
MODEL_PATH = os.path.join(BASE_DIR, "xgboost_model.pkl")

print("📂 Loading dataset from:", DATA_PATH)
df = pd.read_csv(DATA_PATH)
print("✅ Dataset loaded, shape:", df.shape)

# Clean column names
# Clean column names: lowercase, replace spaces/parentheses/hyphens
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
    .str.replace(r"[()]", "", regex=True)
)
print("✅ Cleaned columns:", df.columns.tolist())

# ==============================
# 2. Features & Target
# ==============================
target_col = "target_total_orders" # adjust if name differs
if target_col not in df.columns:
    raise ValueError(f"❌ Column '{target_col}' not found in dataset. Available: {df.columns}")

X = df.drop(columns=[target_col])
y = df[target_col]

print("✅ Features shape:", X.shape)
print("✅ Target shape:", y.shape)

# ==============================
# 3. Train/Test Split
# ==============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("✅ Training set size:", X_train.shape)
print("✅ Testing set size:", X_test.shape)

# ==============================
# 4. Train XGBoost
# ==============================
model = XGBRegressor(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

model.fit(X_train, y_train)

# ==============================
# 5. Evaluate Model
# ==============================
y_pred = model.predict(X_test)

rmse = sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("✅ Model Evaluation")
print(f"RMSE: {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# ==============================
# 6. Feature Importance
# ==============================
plt.figure(figsize=(10, 6))
plot_importance(model, importance_type="weight", height=0.5)
plt.title("Feature Importance (XGBoost)")
plt.show()

# ==============================
# 7. Save Model
# ==============================
joblib.dump(model, MODEL_PATH)
print(f"✅ Model saved at: {MODEL_PATH}")
