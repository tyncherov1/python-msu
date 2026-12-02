import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from sklearn import metrics
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv(r"data\winequality-red.csv").dropna()
df = df.drop_duplicates()

X = df.drop("quality", axis=1).astype(float)
y = df["quality"].astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

clf = RandomForestClassifier(n_estimators=300, random_state=42)
clf.fit(X_train, y_train)
y_pred_clf = clf.predict(X_test)

exact_acc = metrics.accuracy_score(y_test, y_pred_clf) * 100
tol1_acc = (np.abs(y_test - y_pred_clf) <= 1).mean() * 100

print(f"Точное совпадение:        {exact_acc:.2f}%")
print(f"С точностью до ±1 балла:  {tol1_acc:.2f}%")
print(metrics.classification_report(y_test, y_pred_clf, zero_division=0))

metrics.ConfusionMatrixDisplay.from_predictions(y_test, y_pred_clf)
plt.show()