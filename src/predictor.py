import pandas as pd
import json
from joblib import load
from pathlib import Path

class Predictor:
    def __init__(self, model_path: str = "models/model.joblib",
                 meta_path: str = "models/meta.json"):
        self.model_path = Path(model_path)
        self.meta_path = Path(meta_path)

        if not self.model_path.exists():
            raise FileNotFoundError(f"Модель не найдена: {self.model_path}")
        if not self.meta_path.exists():
            raise FileNotFoundError(f"Метаданные не найдены: {self.meta_path}")

        self.model = load(self.model_path)
        self.meta = json.loads(self.meta_path.read_text())

        self.id_col = self.meta["id_col"]
        self.features = self.meta["feature_schema"]
        self.threshold = self.meta.get("threshold", 0.5)

    def predict(self, df: pd.DataFrame) -> pd.DataFrame:
        # Проверка наличия нужных фичей
        missing = set(self.features) - set(df.columns)
        if missing:
            raise ValueError(f"Нет нужных колонок: {missing}")

        X = df[self.features].copy()
        proba = self.model.predict_proba(X)[:, 1]

        return pd.DataFrame({
            self.id_col: df[self.id_col].values,
            "prediction": proba
        })