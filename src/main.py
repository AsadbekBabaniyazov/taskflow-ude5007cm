import os
from dotenv import load_dotenv

load_dotenv()  # загружает переменные из .env

token = os.getenv("API_TOKEN")
print(f"Проект запущен. Токен загружен: {bool(token)}")