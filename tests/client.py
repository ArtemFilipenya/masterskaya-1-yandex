import requests

URL_FILE = "http://127.0.0.1:8000/predict/"
URL_PATH = "http://127.0.0.1:8000/predict_path/"

# Тест 1: загрузка файла
files = {"file": open("../datasets/heart_test.csv", "rb")}
response_file = requests.post(URL_FILE, files=files)
print("Status (file):", response_file.status_code)
print("Response (file):", response_file.json())

print("*"*60)
# Тест 2: путь к файлу
json_body = {"path": "datasets/heart_test.csv"}
response_path = requests.post(URL_PATH, json=json_body)
print("Status (path):", response_path.status_code)
print("Response (path):", response_path.json())