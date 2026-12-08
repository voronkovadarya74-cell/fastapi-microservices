
FROM python:3.12-slim

WORKDIR /app

COPY todo_app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY todo_app ./todo_app

ENV DATABASE_PATH=/app/data/todo.db

VOLUME ["/app/data"]

EXPOSE 80

CMD ["uvicorn", "todo_app.main:app", "--host", "0.0.0.0", "--port", "80"]
