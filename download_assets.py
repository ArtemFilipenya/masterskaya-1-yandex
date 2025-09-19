import os
import requests
from pathlib import Path

URLS = {
    "models/model.joblib": "16WRKdXS2DEVTvS37LEkEJng4VTrqkrwN",
    "datasets/heart_train.csv": "1QGDwQ9zoDMjAER-AGnIuoDpbRL3-dPXP",
    "datasets/heart_test.csv": "1I2b3gu7bmYW78frjPhpuhKbQ3B429eGy",
}

BASE_URL = "https://drive.google.com/uc?export=download"

def download_from_gdrive(file_id: str, dest_path: Path):
    """Скачать файл с Google Drive по file_id."""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    url = f"{BASE_URL}&id={file_id}"
    print(f"Скачиваю {url} -> {dest_path}")

    session = requests.Session()
    response = session.get(url, stream=True)
    response.raise_for_status()

    if "download_warning" in response.cookies:
        confirm = response.cookies["download_warning"]
        response = session.get(url + f"&confirm={confirm}", stream=True)

    with open(dest_path, "wb") as f:
        for chunk in response.iter_content(32768):
            if chunk:
                f.write(chunk)

    print(f"Готово: {dest_path} ({dest_path.stat().st_size/1e6:.2f} MB)")

if __name__ == "__main__":
    for rel_path, file_id in URLS.items():
        download_from_gdrive(file_id, Path(rel_path))