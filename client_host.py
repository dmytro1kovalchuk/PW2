import requests
import time
import os

URL = "http://localhost:8000/write"

def send_data():
    messages = ["Запит від локального ПК", "Системний лог: OK", "Статус: Працюю на хості"]
    for msg in messages:
        try:
            response = requests.post(URL, params={"content":msg})
            if response.status_code == 200:
                print(f"Успішно відправлено: {msg}")
            else:
                print(f"Помилка: {response.status_code}")
                print(f"Відповідь сервера: {response.text}")
        except Exception as e:
            print(f"Не вдалося з'єднатися з контейнером: {e}")
        time.sleep(5)

if __name__ == "__main__":
    send_data()

    