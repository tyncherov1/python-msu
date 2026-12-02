import numpy as np
from matplotlib import pyplot as plt
from scipy.ndimage import rotate
from sklearn.datasets import load_digits
from sklearn import metrics
from sklearn.model_selection import cross_val_score, train_test_split, StratifiedKFold
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import accuracy_score, classification_report

X, y = load_digits(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=43
)

def augment_digits(X_flat, y):
    imgs = X_flat.reshape(-1, 8, 8)
    padded = np.pad(imgs, ((0, 0), (1, 1), (1, 1)), mode='constant', constant_values=0)

    augmented = [
        imgs,
        padded[:, 0:8, 1:9],
        padded[:, 2:10, 1:9],
        padded[:, 1:9, 0:8],
        padded[:, 1:9, 2:10],
    ]

    rotated = rotate(
        imgs, angle=5, axes=(1, 2),
        reshape=False, order=1, mode='constant', cval=0.0
    )
    augmented.append(np.clip(rotated, 0.0, 16.0))

    rotated = rotate(
        imgs, angle=-5, axes=(1, 2),
        reshape=False, order=1, mode='constant', cval=0.0
    )
    augmented.append(np.clip(rotated, 0.0, 16.0))

    X_aug = np.concatenate(augmented, axis=0).reshape(-1, 64)
    y_aug = np.tile(y, len(augmented))
    return X_aug, y_aug, len(augmented)

X_train_aug, y_train_aug, n_copies = augment_digits(X_train, y_train)
n = len(X_train)

pipe = Pipeline([
    ('scaler', MinMaxScaler()),
    ('mlpc', MLPClassifier(hidden_layer_sizes=(1024,512), max_iter=700, random_state=43))
])

# cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
# scores = cross_val_score(pipe, X_train_aug, y_train_aug, cv=cv, scoring='accuracy')

pipe.fit(X_train_aug, y_train_aug)

y_pred = pipe.predict(X_test)
print(f"Train accuracy: {pipe.score(X_train_aug, y_train_aug) * 100:.2f}%")
print(f"Test accuracy:       {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(classification_report(y_test, y_pred))

cm = metrics.confusion_matrix(y_test, y_pred)
disp = metrics.ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot()
plt.show()