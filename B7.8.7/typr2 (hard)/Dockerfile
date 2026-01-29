# 1. легкий Python
FROM python:3.9-slim

# 2. Отключение кэша питона
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. Создание пользователя
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# 4. Устанавка библиотеки requests
RUN pip install --no-cache-dir requests

# 5. Копирование скрипта
COPY app.py .

# 6. Папку для сохранения картинок и права пользователю
RUN mkdir /output && chown appuser:appuser /output

# 7. Переключаемся на пользователя
USER appuser

# 8. Команда запуска
ENTRYPOINT ["python", "app.py"]
