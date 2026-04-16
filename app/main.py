from fastapi import FastAPI
import numpy as np
import joblib
from app.schema import HouseRequest
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "..", "model", "model.pkl")

model = joblib.load(model_path)

@app.get("/")
def home():
    return {"message" : "API is running"}

@app.post("/predict")
def predict(data: HouseRequest):
    try:
        input_data = [[data.luas, data.kamar]]
        pred = model.predict(input_data)
        return {"harga": pred[0]}
    
    except Exception as e:
        return {"error": str(e)}