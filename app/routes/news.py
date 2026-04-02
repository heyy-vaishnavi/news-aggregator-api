from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services.news_fetcher import fetch_news
from app import crud

router = APIRouter(prefix="/news")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/fetch")
def fetch_and_store_news(db: Session = Depends(get_db)):
    articles = fetch_news()
    crud.save_articles(db, articles)
    return {"message": "News fetched and stored"}

@router.get("/")
def get_news(db: Session = Depends(get_db)):
    articles = crud.get_all_articles(db)
    return articles

@router.get("/search")
def search_news(q: str, db: Session = Depends(get_db)):
    results = crud.search_articles(db, q)
    return results

@router.get("/category/{name}")
def get_by_category(name: str, db: Session = Depends(get_db)):
    articles = crud.get_articles_by_category(db, name)
    return articles