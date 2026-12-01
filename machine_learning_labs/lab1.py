from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression
DATA = Path(__file__).parent          # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")

print(sklearn.__version__)
print(pd.__version__)

print(df.head())
print(df.shape)
print(df.describe())

print(
    df.groupby("district")["price_kr"]
    .mean()
    .sort_values(ascending=False)
)

# price_kr is y, features could be area_m2, rooms and monthly_fee_kr, this is regression

'''
a) Supervised — regression
b) Supervised — classification
c) Unsupervised — clustering
d) Supervised — regression
e) Supervised — classification
f) Unsupervised — anomaly detection

'''

plt.scatter(df["area_m2"], df["price_kr"], alpha=0.5)
plt.xlabel("Area (m2)")
plt.ylabel("Price (kr)")
plt.title("Apartment Prices vs. Area")
plt.show()

X = df[["area_m2"]]
y = df["price_kr"]

model = LinearRegression()
model.fit(X, y)

print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)

apartment_70m2 = pd.DataFrame({"area_m2": [70]})
predicted_price = model.predict(apartment_70m2)[0]
print(f"Predicted price for a 70 m2 apartment: {predicted_price:.2f} kr")

apartments = pd.DataFrame({"area_m2": [30, 70, 120]})
predicted_prices = model.predict(apartments)

results = apartments.assign(predicted_price_kr=predicted_prices)
print(results)

X_two_features = df[["area_m2", "distance_center_km"]]
y = df["price_kr"]

model_two_features = LinearRegression()
model_two_features.fit(X_two_features, y)

print("Coefficients:", model_two_features.coef_)
print("Intercept:", model_two_features.intercept_)

apartments_two_features = pd.DataFrame({
    "area_m2": [70, 70],
    "distance_center_km": [1, 8],
})

predicted_prices = model_two_features.predict(apartments_two_features)
print(apartments_two_features.assign(predicted_price_kr=predicted_prices))