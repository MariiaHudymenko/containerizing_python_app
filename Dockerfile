# Образ Python 3.11
FROM python:3.11-slim

# Створення робочої директорії
WORKDIR /Hudymenko

# Встановлення залежностей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіювання коду програми в контейнер
COPY main.py .

# Команда для запуску при старті контейнера
CMD ["python", "main.py"]