from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import pandas as pd
from src.predictor import Predictor

app = FastAPI(title="Heart Attack Risk Predictor")

predictor = Predictor()

class FilePathRequest(BaseModel):
    path: str

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    """
    Принимает CSV-файл и возвращает предсказания.
    """
    df = pd.read_csv(file.file)
    result = predictor.predict(df)
    return result.to_dict(orient="records")

@app.post("/predict_path/")
async def predict_path(request: FilePathRequest):
    """
    Принимает путь к CSV-файлу, загружает его и возвращает предсказания.
    """
    try:
        df = pd.read_csv(request.path)
        result = predictor.predict(df)
        return result.to_dict(orient="records")
    except Exception as e:
        return {"error": str(e)}