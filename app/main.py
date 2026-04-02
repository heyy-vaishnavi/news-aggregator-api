from fastapi import FastAPI
from app.database import engine
from app import models
from app.routes import auth
from app.routes import news

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

app.include_router(news.router)


@app.get("/")
def home():
    return {"message": "News Aggregator API is running 🚀"}

from app.routes import bookmarks

app.include_router(bookmarks.router)