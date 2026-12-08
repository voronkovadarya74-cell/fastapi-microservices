
# FastAPI Microservices

Учебный проект: два независимых микросервиса на FastAPI с использованием SQLite и Docker.

## Структура проекта

- `todo_app/` — REST API для управления списком задач.
- `shorturl_app/` — сервис сокращения URL.

## ToDo Service

API для создания, просмотра, обновления и удаления задач.

Endpoints:

| Метод | Endpoint | Описание |
|---|---|---|
| POST | `/items` | Создать задачу |
| GET | `/items` | Получить список задач |
| GET | `/items/{item_id}` | Получить задачу |
| PUT | `/items/{item_id}` | Обновить задачу |
| DELETE | `/items/{item_id}` | Удалить задачу |

Swagger: `http://localhost:8000/docs`

## Short URL Service

API для сокращения ссылок и получения статистики переходов.

Endpoints:

| Метод | Endpoint | Описание |
|---|---|---|
| POST | `/shorten` | Создать короткую ссылку |
| GET | `/{short_id}` | Перенаправить на исходный URL |
| GET | `/stats/{short_id}` | Получить статистику ссылки |

Swagger: `http://localhost:8001/docs`

## Запуск через Docker

Сборка образов из корневой папки проекта:

```bash
docker build -f todo_app/Dockerfile -t todo-app .
docker build -f shorturl_app/Dockerfile -t shorturl-app .
```

Создание томов:

```bash
docker volume create todo_data
docker volume create shorturl_data
```

Запуск контейнеров:

```bash
docker run -d --name todo-container -p 8000:80 -v todo_data:/app/data todo-app
docker run -d --name shorturl-container -p 8001:80 -v shorturl_data:/app/data shorturl-app
```

## Технологии

- Python 3.12
- FastAPI
- SQLite
- Docker
