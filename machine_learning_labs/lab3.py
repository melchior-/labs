from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
DATA = Path(__file__).parent
digits = load_digits()             # built into scikit-learn, no file needed
churn = pd.read_csv(DATA / "churn.csv")
apartments = pd.read_csv(DATA / "apartments.csv")

print("Data shape:", digits.data.shape)
print("First 10 targets:", digits.target[:10])

plt.imshow(digits.images[0], cmap="Greys")
plt.show()

###

from sklearn.linear_model import LogisticRegression

X_train, X_test, y_train, y_test = train_test_split(
    digits.data,
    digits.target,
    test_size=0.2,
    random_state=42,
    stratify=digits.target,
)

model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)

print("Test accuracy:", model.score(X_test, y_test))

###

from sklearn.neural_network import MLPClassifier

X_train_scaled = X_train / 16
X_test_scaled = X_test / 16

mlp = MLPClassifier(
    hidden_layer_sizes=(50,),
    max_iter=1000,
    random_state=42,
)
mlp.fit(X_train_scaled, y_train)

print("MLP test accuracy:", mlp.score(X_test_scaled, y_test))

###

from sklearn.metrics import confusion_matrix

y_pred = mlp.predict(X_test_scaled)
cm = confusion_matrix(y_test, y_pred)
print(cm)

###

plt.plot(mlp.loss_curve_)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.show()

print("Epochs trained:", mlp.n_iter_)

###

wrong_indices = (y_pred != y_test).nonzero()[0]
first_wrong = wrong_indices[0]

plt.imshow(X_test[first_wrong].reshape(8, 8), cmap="Greys")
plt.title(f"True: {y_test[first_wrong]}, predicted: {y_pred[first_wrong]}")
plt.show()

print("Real digit:", y_test[first_wrong])
print("Network's guess:", y_pred[first_wrong])

###

from sklearn.metrics import accuracy_score, recall_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

y_churn = churn["churned"]
X_churn = churn.drop(columns=["customer_id", "churned"])

X_train_churn, X_test_churn, y_train_churn, y_test_churn = train_test_split(
    X_churn,
    y_churn,
    test_size=0.2,
    random_state=42,
    stratify=y_churn,
)

mlp_unscaled = MLPClassifier(
    hidden_layer_sizes=(20,), max_iter=1000, random_state=42
)
mlp_unscaled.fit(X_train_churn, y_train_churn)
pred_unscaled = mlp_unscaled.predict(X_test_churn)

mlp_scaled = make_pipeline(
    StandardScaler(),
    MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42),
)
mlp_scaled.fit(X_train_churn, y_train_churn)
pred_scaled = mlp_scaled.predict(X_test_churn)

print("Unscaled — accuracy:", accuracy_score(y_test_churn, pred_unscaled))
print("Unscaled — churn=1 recall:", recall_score(y_test_churn, pred_unscaled, pos_label=1))
print("Scaled — accuracy:", accuracy_score(y_test_churn, pred_scaled))
print("Scaled — churn=1 recall:", recall_score(y_test_churn, pred_scaled, pos_label=1))

###

from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.compose import TransformedTargetRegressor

y = apartments["price_kr"]
X = pd.get_dummies(
    apartments.drop(columns="price_kr"),
    columns=["district"],
    dtype=int,
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

linear_model = LinearRegression()
linear_model.fit(X_train, y_train)
print("Linear Regression R²:", linear_model.score(X_test, y_test))

mlp_model = make_pipeline(
    StandardScaler(),
    MLPRegressor(
        hidden_layer_sizes=(50, 50),
        max_iter=5000,
        random_state=42,
    ),
)
mlp_model.fit(X_train, y_train)
print("MLP with scaled features R²:", mlp_model.score(X_test, y_test))

mlp_scaled_y = TransformedTargetRegressor(
    regressor=make_pipeline(
        StandardScaler(),
        MLPRegressor(
            hidden_layer_sizes=(50, 50),
            max_iter=5000,
            random_state=42,
        ),
    ),
    transformer=StandardScaler(),
)
mlp_scaled_y.fit(X_train, y_train)
print("MLP with scaled features and target R²:", mlp_scaled_y.score(X_test, y_test))