from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")

y = apartments["price_kr"]
X = apartments.drop(columns="price_kr")
X = pd.get_dummies(X, columns=["district"], dtype=int)

print(X.columns)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training rows:", len(X_train))
print("Test rows:", len(X_test))

from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)

print("Test R²:", model.score(X_test, y_test))

coefficients = pd.Series(model.coef_, index=X.columns)
print(coefficients)

print("Estimated balcony effect (kr):", coefficients["balcony"])
print("Estimated price change per extra km (kr):", coefficients["distance_center_km"])

fee_col = next(col for col in X.columns if "fee" in col.casefold())

new_apartment = pd.DataFrame([{
    "area_m2": 65,
    "rooms": 3,
    "floor": 2,
    "year_built": 1995,
    "district": "Luthagen",
    "distance_center_km": 1.8,
    "balcony": True,
    fee_col: 3500,
}])

new_apartment = pd.get_dummies(new_apartment, columns=["district"], dtype=int)
new_apartment = new_apartment.reindex(columns=X.columns, fill_value=0)

predicted_price = model.predict(new_apartment)[0]
print(f"Predicted price: {predicted_price:.0f} kr")

print(churn["churned"].value_counts())

from sklearn.linear_model import LogisticRegression

y_churn = churn["churned"]
X_churn = churn.drop(columns=["customer_id", "churned"])

X_train_churn, X_test_churn, y_train_churn, y_test_churn = train_test_split(
    X_churn,
    y_churn,
    test_size=0.2,
    random_state=42,
    stratify=y_churn,
)

churn_model = LogisticRegression(max_iter=1000)
churn_model.fit(X_train_churn, y_train_churn)

print("Test accuracy:", churn_model.score(X_test_churn, y_test_churn))

first5 = X_test_churn.head(5)
probabilities = churn_model.predict_proba(first5)

results = pd.DataFrame({
    "prediction": churn_model.predict(first5),
    f"probability_class_{churn_model.classes_[0]}": probabilities[:, 0],
    f"probability_class_{churn_model.classes_[1]}": probabilities[:, 1],
}, index=first5.index)

print(results)

from sklearn.tree import DecisionTreeClassifier

logistic_accuracy = churn_model.score(X_test_churn, y_test_churn)

tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train_churn, y_train_churn)
tree_accuracy = tree_model.score(X_test_churn, y_test_churn)

print("Logistic regression accuracy:", logistic_accuracy)
print("Decision tree accuracy:", tree_accuracy)

from sklearn.tree import export_text

tree_text = export_text(tree_model, feature_names=list(X_churn.columns))
print(tree_text)

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

cluster_features = ["orders_last_year", "avg_order_value"]

scaler = StandardScaler()
scaled_features = scaler.fit_transform(churn[cluster_features])

kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
churn["customer_group"] = kmeans.fit_predict(scaled_features)

group_averages = churn.groupby("customer_group")[cluster_features].mean()
print(group_averages)

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

knn_accuracies = {}

for k in [1, 5, 15]:
    knn_model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=k),
    )
    knn_model.fit(X_train_churn, y_train_churn)
    accuracy = knn_model.score(X_test_churn, y_test_churn)
    knn_accuracies[k] = accuracy
    print(f"k={k}: accuracy={accuracy:.3f}")

best_k = max(knn_accuracies, key=knn_accuracies.get)
print(f"Best k: {best_k}")