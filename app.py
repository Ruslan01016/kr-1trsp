# app.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
from models import User, UserAge, Feedback
import uvicorn
from typing import List

# Создаем экземпляр приложения (задание 1.1)
app = FastAPI(title="Контрольная работа №1", description="Решение заданий 1.1 - 2.2")

# --- Задание 1.1 ---
@app.get("/", response_class=JSONResponse)
async def root():
    """
    Возвращает приветственное сообщение.
    Измените текст на {"message": "Авторелоад действительно работает"} для проверки автообновления.
    """
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# --- Задание 1.2 ---
@app.get("/html", response_class=HTMLResponse)  # Используем отдельный маршрут, чтобы не переопределять корневой
async def get_html_page():
    """Возвращает HTML-страницу из файла index.html"""
    return FileResponse("index.html")

# Альтернативно, если нужно, чтобы именно корневой URL отдавал HTML (закомментировано)
# @app.get("/", response_class=HTMLResponse)
# async def root_html():
#     return FileResponse("index.html")

# --- Задание 1.3* (POST /calculate) ---
from pydantic import BaseModel

# Модель для запроса с двумя числами
class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
async def calculate_sum(numbers: Numbers):
    """
    Принимает POST-запрос с JSON {"num1": 5, "num2": 10}
    Возвращает {"result": 15}
    """
    result = numbers.num1 + numbers.num2
    return {"result": result}

# --- Задание 1.4 (GET /users) ---
# Создаем экземпляр пользователя (ваши имя и фамилия)
user_instance = User(name="Руслан Басиев", id=1)  # Подставьте свои данные

@app.get("/users")
async def get_user():
    """Возвращает данные пользователя из user_instance"""
    return user_instance

# --- Задание 1.5* (POST /user) ---
@app.post("/user")
async def check_adult(user: UserAge):
    """
    Принимает JSON {"name": "Имя", "age": 25}
    Возвращает те же данные + поле is_adult
    """
    is_adult = user.age >= 18
    # Возвращаем все поля модели + новое поле
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# --- Задание 2.1 и 2.2 (POST /feedback) ---
# Хранилище отзывов (в памяти)
feedbacks_db: List[Feedback] = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    """
    Принимает JSON с отзывом, валидирует его (автоматически через модель),
    сохраняет в список и возвращает подтверждение.
    """
    # Сохраняем отзыв в базу (список)
    feedbacks_db.append(feedback)
    # Возвращаем подтверждение
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# Дополнительный эндпоинт, чтобы посмотреть все отзывы (не по заданию, но удобно)
@app.get("/feedbacks", response_model=List[Feedback])
async def get_all_feedbacks():
    """Возвращает список всех сохраненных отзывов."""
    return feedbacks_db

# Точка входа для запуска через python app.py (альтернатива uvicorn)
if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)