from fastapi import FastAPI
import pandas as pd
from models.reuse_engine import suggest_reuse

app = FastAPI()

@app.get("/data")
def get_data():
    df = pd.read_csv("data/factory_data.csv")

    machines = []

    for m in df["machine"].unique():
        mdf = df[df["machine"] == m]
        energy = float(mdf["energy"].mean())
        heat = float(mdf["heat"].mean())

        machines.append({
            "name": m,
            "energy": energy,
            "heat": heat,
            "overload": energy > 120
        })

    reuse = suggest_reuse(df)

    return {
        "machines": machines,
        "reuse": reuse
    }