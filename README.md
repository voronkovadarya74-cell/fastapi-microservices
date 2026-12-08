# FastAPI Microservices

Два микросервиса на FastAPI: ToDo для управления задачами и Short URL для сокращения ссылок.

Оба сервиса используют SQLite для хранения данных.

## Структура проекта

```text
fastapi-microservices/
├── todo_app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
├── shorturl_app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Локальный запуск

Требуется Python 3.12 или выше.

Создать виртуальное окружение и установить зависимости:

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Установить зависимости:

```bash
pip install -r todo_app/requirements.txt
```

Запустить ToDo:

```bash
python -m uvicorn todo_app.main:app --reload
```

Запустить Short URL в отдельном терминале:

```bash
python -m uvicorn shorturl_app.main:app --reload --port 8001
```

Документация API:

- ToDo — http://localhost:8000/docs
- Short URL — http://localhost:8001/docs

## Запуск через Docker

Команды выполняются из корневой папки проекта.

Сборка образов:

```bash
docker build -f todo_app/Dockerfile -t todo-app .
docker build -f shorturl_app/Dockerfile -t shorturl-app .
```

Создание томов для хранения данных:

```bash
docker volume create todo_data
docker volume create shorturl_data
```

Запуск контейнеров:

```bash
docker run -d --name todo-container -p 8000:80 -v todo_data:/app/data todo-app
docker run -d --name shorturl-container -p 8001:80 -v shorturl_data:/app/data shorturl-app
```

Документация API после запуска:

- ToDo — http://localhost:8000/docs
- Short URL — http://localhost:8001/docs

## Используемые технологии

- Python 3.12
- FastAPI
- SQLite
- Docker
