import pandas as pd

data = pd.read_csv("dataset.csv")

for index, row in data.iterrows():

    if row["EngineTemp"] > 120:
        print(f"Row {index+1}: Engine temperature too high")

    if row["FuelLevel"] > 100:
        print(f"Row {index+1}: Fuel level exceeds 100%")

    if row["Altitude"] < 0:
        print(f"Row {index+1}: Negative altitude detected")