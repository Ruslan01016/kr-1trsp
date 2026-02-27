# models.py
from pydantic import BaseModel, Field, field_validator
import re

# Модель для задания 1.4 (простой пользователь)
class User(BaseModel):
    name: str
    id: int

# Модель для задания 1.5 (пользователь с возрастом)
class UserAge(BaseModel):
    name: str
    age: int

# Модель для заданий 2.1 и 2.2 (отзыв с валидацией)
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение от 10 до 500 символов")

    # Кастомная валидация для проверки запрещенных слов (задание 2.2)
    @field_validator('message')
    @classmethod
    def check_bad_words(cls, v: str):
        bad_words = ['крингк', 'рофл', 'вайб']  # Слова из задания
        # Приводим к нижнему регистру для проверки
        lower_message = v.lower()
        for word in bad_words:
            # Используем границы слова \b для точного совпадения
            if re.search(rf'\b{word}\b', lower_message):
                raise ValueError('Использование недопустимых слов')
        return v