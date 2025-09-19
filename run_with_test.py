import subprocess
import time
import requests
import socket

def find_free_port(start_port=8000, max_tries=10):
    port = start_port
    for _ in range(max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
        port += 1
    raise RuntimeError("Не удалось найти свободный порт")

if __name__ == "__main__":
    port = find_free_port(8000)
    print(f"🚀 Запуск приложения на http://127.0.0.1:{port}")

    proc = subprocess.Popen(
        ["uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", str(port)]
    )

    try:
        time.sleep(2)
        url = f"http://127.0.0.1:{port}/predict_path/"
        response = requests.post(url, json={"path": "datasets/heart_test.csv"})

        print("Status:", response.status_code)
        print("Response sample:", response.json()[:10])

    finally:
        proc.terminate()
        proc.wait()