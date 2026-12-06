
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    precision_score,
    recall_score,
    confusion_matrix
)

# Original three features
FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated"
]

df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)

tn, fp, fn, tp = confusion_matrix(
    y_test,
    predictions
).ravel()

false_alarm_rate = fp / (fp + tn)

print("\nOriginal Three-Feature Model")
print("----------------------------")
print(f"Precision: {precision:.3f}")
print(f"Recall: {recall:.3f}")
print(f"False Alarm Rate: {false_alarm_rate:.3f}")
