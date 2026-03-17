import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)
    data = []

    for t in range(100):
        for machine in ["A", "B", "C"]:
            energy = np.random.randint(80, 150)
            heat = energy * np.random.uniform(0.1, 0.4)
            vibration = np.random.uniform(0, 10)

            data.append([t, machine, energy, heat, vibration])

    df = pd.DataFrame(data, columns=[
        "time", "machine", "energy", "heat", "vibration"
    ])
    
    df.to_csv("data/factory_data.csv", index=False)

if __name__ == "__main__":
    generate_data()