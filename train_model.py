import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

#loading dataset
print("⏳ Loading dataset...")
df = pd.read_csv("fraud_dataset.csv")

# preparing features and dropping unnecessary columns
X = df[["amount", "avg_spend"]]
y = df["is_fraud"]

print(f"📊 Training on {len(df)} records with features: {list(X.columns)}")

# split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# training the model
# XGBoost builds a "Forest" of decision trees to find patterns.
print(" Training Model...")
model = XGBClassifier(eval_metric='logloss')
model.fit(X_train, y_train)

# evaluating Performance
print("🔍 Evaluating...")
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"✅ Model Accuracy: {accuracy:.2%}")
print("\nDetailed Report:")
print(classification_report(y_test, predictions))

# saving the model
# saving so that api can load it faster later
joblib.dump(model, "fraud_model.pkl")
print("💾 Model saved to 'fraud_model.pkl'")