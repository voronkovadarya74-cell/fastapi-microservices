# FastAPI Microservices

Проект состоит из двух независимых микросервисов на FastAPI:

- **ToDo** — API для работы со списком задач: создание, просмотр, редактирование и удаление.
- **Short URL** — сервис для сокращения ссылок, перенаправления на исходные адреса и просмотра статистики переходов.

Оба сервиса используют SQLite для хранения данных и упакованы в Docker-контейнеры. Для сохранения данных между перезапусками контейнеров используются Docker volumes.

## Запуск

Сборка образов (из корневой папки проекта):

```bash
docker build -f todo_app/Dockerfile -t todo-app .
docker build -f shorturl_app/Dockerfile -t shorturl-app .
```

Создание томов и запуск контейнеров:

```bash
docker volume create todo_data
docker volume create shorturl_data

docker run -d --name todo-container -p 8000:80 -v todo_data:/app/data todo-app
docker run -d --name shorturl-container -p 8001:80 -v shorturl_data:/app/data shorturl-app
```

После запуска документация API доступна по адресам:

- ToDo: http://localhost:8000/docs
- Short URL: http://localhost:8001/docs

## Структура проекта

```text
todo_app/       — ToDo API
shorturl_app/   — URL Shortener
```

## Используемые технологии

Python 3.12, FastAPI, SQLite, Docker.
