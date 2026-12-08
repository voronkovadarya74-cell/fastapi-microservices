
FROM python:3.12-slim

WORKDIR /app

COPY shorturl_app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY shorturl_app ./shorturl_app

ENV DATABASE_PATH=/app/data/shorturl.db

VOLUME ["/app/data"]

EXPOSE 80

CMD ["uvicorn", "shorturl_app.main:app", "--host", "0.0.0.0", "--port", "80"]
