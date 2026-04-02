from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud

router = APIRouter(prefix="/bookmarks")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{article_id}")
def bookmark(article_id: int, user_id: int, db: Session = Depends(get_db)):
    return crud.add_bookmark(db, user_id, article_id)


@router.delete("/{article_id}")
def unbookmark(article_id: int, user_id: int, db: Session = Depends(get_db)):
    return crud.remove_bookmark(db, user_id, article_id)


@router.get("/{user_id}")
def get_bookmarks(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_bookmarks(db, user_id)