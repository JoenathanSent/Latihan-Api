from fastapi import FastAPI
import pandas as pd
# create object

app = FastAPI()

@app.get("/")
def handleGetAll():
    return {"msg": "hello world"}

@app.get("/data")
def handleGetData():
    df = pd.read_csv("bikeshare_trips.csv").dropna()

    return {
        "data": df.to_dict(orient="records")
    }

@app.get("/data/{trip_id}")
def handleGetTrip(trip_id: int):
    df = pd.read_csv("bikeshare_trips.csv").dropna().query(f"trip_id == {trip_id}")

    return {
        "data": df.to_dict(orient="records")
    }