import uvicorn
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
    uvicorn.run("app.main:app", host="127.0.0.1", port=port, reload=True)