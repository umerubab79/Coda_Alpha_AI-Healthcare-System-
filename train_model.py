import joblib

from sklearn.datasets import (
    load_breast_cancer
)

from sklearn.ensemble import (
    RandomForestClassifier
)


print(
    "Training Cancer Model..."
)

data = load_breast_cancer()

X = data.data

y = data.target

model = RandomForestClassifier()

model.fit(X,y)

joblib.dump(
    model,
    "models/cancer.pkl"
)

print(
    "Cancer Model Saved"
)