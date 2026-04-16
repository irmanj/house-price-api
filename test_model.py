import pickle
import numpy as np

model = pickle.load(open("model/model.pkl", "rb"))

# contoh input
input_data = np.array([[100, 2]]) # luas, kamar

pred = model.predict(input_data)

print(pred)