import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# contoh data
data = pd.read_csv("data/data.csv")

X = data[["luas", "kamar"]]
y = data["harga"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model/model.pkl")
print("Model berhasil disave")