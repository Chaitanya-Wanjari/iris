from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# Load model
model = pickle.load(open("iris_model.pkl", "rb"))

class_names = ['setosa', 'versicolor', 'virginica']

# Define input schema
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

app = FastAPI(title="Iris Classifier API")

@app.post("/predict")
def predict_species(data: IrisInput):
    features = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
    prediction = model.predict(features)[0]
    return {"predicted_species": prediction}
