from fastapi import FastAPI
import numpy as np
import joblib

app = FastAPI()

model = joblib.load("model/model.pkl")

@app.get("/")
def home():
    return {"message" : "API is running"}

@app.post("/predict")
def predict(data: dict):
    try:
        luas = data["luas"]
        kamar = data["kamar"]

        input_data = np.array([[luas, kamar]])

        pred = model.predict(input_data)[0]

        return {
            "harga_prediksi": int(pred)
        }
    
    except Exception as e:
        return {"error": str(e)}