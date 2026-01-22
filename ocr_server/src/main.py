from fastapi import FastAPI
from fastapi import Path, Query

from pydantic import BaseModel

class News(BaseModel):
    id: int 
    title: str
    content: str

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "hello world"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"hello {name}"}


@app.get("/book/{id}")
async def say_hello(id: int = Path(..., gt=0, lt=100)):
    return {"message": f"hello {id}"}


@app.get("/news/news_list")
async def get_news_list(skip: int = Query(), limit: int = 10):
    return {
        "skip": skip,
        "limit": limit
    }

@app.get("/news/{id}", response_model=News)
async def get_news(id: int):
    return News(id=10, title="name", content="hello")