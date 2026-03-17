import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/factory_data.csv")

model = IsolationForest(contamination=0.1)
model.fit(df[["energy", "heat", "vibration"]])

joblib.dump(model, "models/anomaly.pkl")