
from fastapi import FastAPI, HTTPException
from todo_app.database import create_tables, get_connection
from todo_app.models import ItemCreate, ItemResponse

app = FastAPI(
    title="ToDo Service",
    description="ToDo-сервис, который реализует CRUD-операции для списка задач с хранением данных в SQLite.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "ToDo Service is running!"}

@app.on_event("startup")
def startup():
    create_tables()


@app.post("/items", response_model=ItemResponse)
def create_item(item: ItemCreate):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO items (title, description, completed)
        VALUES (?, ?, ?)
        """,
        (item.title, item.description, item.completed)
    )

    connection.commit()

    new_item = connection.execute(
        "SELECT * FROM items WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()

    connection.close()

    return dict(new_item)


@app.get("/items", response_model=list[ItemResponse])
def get_items():
    connection = get_connection()

    items = connection.execute(
        "SELECT * FROM items"
    ).fetchall()

    connection.close()

    return [dict(item) for item in items]


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    connection = get_connection()

    item = connection.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    connection.close()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    return dict(item)

@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item_data: ItemCreate):
    connection = get_connection()

    connection.execute(
        """
        UPDATE items
        SET title = ?, description = ?, completed = ?
        WHERE id = ?
        """,
        (
            item_data.title,
            item_data.description,
            item_data.completed,
            item_id
        )
    )

    connection.commit()

    updated_item = connection.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    connection.close()

    if updated_item is None:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    return dict(updated_item)

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM items WHERE id = ?",
        (item_id,)
    )

    connection.commit()

    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    return {"message": "Item deleted successfully"}
