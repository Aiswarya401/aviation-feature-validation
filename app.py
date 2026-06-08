from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import pandas as pd

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def validate(request: Request):

    data = pd.read_csv("dataset.csv")

    errors = []

    for index, row in data.iterrows():

        if row["EngineTemp"] > 120:
            errors.append(f"Row {index+1}: Engine temperature too high")

        if row["FuelLevel"] > 100:
            errors.append(f"Row {index+1}: Fuel level exceeds 100%")

        if row["Altitude"] < 0:
            errors.append(f"Row {index+1}: Negative altitude detected")

    total_records = len(data)
    invalid_records = len(errors)
    valid_records = total_records - invalid_records

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "errors": errors,
            "total_records": total_records,
            "valid_records": valid_records,
            "invalid_records": invalid_records
        }
    )