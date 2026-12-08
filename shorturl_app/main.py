import secrets

from fastapi import FastAPI, HTTPException
from shorturl_app.database import create_tables, get_connection
from shorturl_app.models import URLCreate, URLResponse, URLStats
from fastapi.responses import RedirectResponse

app = FastAPI(
    title="Short URL Service",
    description="Сервис сокращения ссылок",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    create_tables()


@app.post("/shorten", response_model=URLResponse)
def shorten_url(url_data: URLCreate):
    original_url = str(url_data.url)

    connection = get_connection()

    while True:
        short_id = secrets.token_urlsafe(6)

        existing_url = connection.execute(
            "SELECT id FROM urls WHERE short_id = ?",
            (short_id,)
        ).fetchone()

        if existing_url is None:
            break

    connection.execute(
        """
        INSERT INTO urls (short_id, original_url)
        VALUES (?, ?)
        """,
        (short_id, original_url)
    )

    connection.commit()
    connection.close()

    return {
        "short_id": short_id,
        "original_url": original_url
    }

@app.get("/stats/{short_id}", response_model=URLStats)
def get_url_stats(short_id: str):
    connection = get_connection()

    url = connection.execute(
        "SELECT * FROM urls WHERE short_id = ?",
        (short_id,)
    ).fetchone()

    connection.close()

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return dict(url)
