from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Tea(BaseModel):
    id: int
    name: str
    origin: str

teas: List[Tea] = []

@app.get("/")
def welcome_msg():
    return {"message": "Hello this is Tea house"}

@app.get("/teas")
def getTeas():
    return teas

@app.post("/add")
def add_tea(tea: Tea):
    teas.append(tea)
    return {"message": "Tea added."}

@app.put("/update/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return updated_tea
    return {"message": "Data not found"}

@app.delete("/delete/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted = teas.pop(index)
            return deleted
    return {"message": "Data not found"}
