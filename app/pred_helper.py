import pandas as pd
from joblib import load

model_young = load("artifacts/model_young.joblib")
model_rest = load("artifacts/model_rest.joblib")

sacler_young = load("artifacts/scaler_young.joblib")
scaler_rest = load("artifacts/scaler_rest.joblib")

def predict(input_dict):
    print("Hey")
