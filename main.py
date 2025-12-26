from fastapi import FastAPI
from db import add_student, get_history, get_all_students
from brain import predict_risk, explain_student

app = FastAPI()

@app.get("/")
def home():
    return {"status":"NASLI AI Server is running"}

@app.post("/add")
def add(id:int, attendance:float, marks:float, stress:float):
    add_student(id, attendance, marks, stress)
    return {"status":"added"}

@app.get("/predict/{id}")
def predict(id:int):
    history = get_history(id)
    return predict_risk(history)

@app.get("/explain/{id}")
def explain(id:int):
    history = get_history(id)
    return explain_student(history)

@app.get("/analytics")
def analytics():
    return get_all_students()

