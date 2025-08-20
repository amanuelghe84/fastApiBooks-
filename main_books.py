


import os
from typing import Any, TypeAlias
from fastapi import FastAPI
from fastapi.responses import HTMLResponse


book: TypeAlias =  dict[str, str | int | float | bool] 


books: list[book] = [
    {
        "id": 1,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "published": "2008-08-01",
        "pages": 464,
        "in_stock": True,
        "price": 35.99,
        "rating": 4.7
    },
    {
        "id": 2,
        "title": "Clean Architecture",
        "author": "martin C. Robert",
        "published": "2017-09-20",
        "pages": 432,
        "in_stock": False,
        "price": 29.99,
        "rating": 4.7
    }
]

APP_NAME = os.getenv("APP_NAME", "FastAPI Books")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
APP_DESCRIPTION = os.getenv("APP_DESCRIPTION","A simple FastAPI Application")

app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
    
)


@app.post("/books")
async def create_book(payload: book |  list[book]) -> book | list[book]:
    if isinstance(payload, list):
        for item in payload:
        item["id"] = len(books) + 1
        books.append(item)
    else:
        payload["id"] = len(books) + 1
        books.append[payload]
    return payload


@app.get("/book_id")



@app.get(f"{SCALAR_URL}") # type: ignore
async def get_scalar()-> HTMLResponse:
    content: HTMLResponse = get_scalar_api_reference( # type: ignore
        openapi_url=app.openapi_url, title=APP_NAME
    )
    
    
    return content


if __name__ == "main"
    