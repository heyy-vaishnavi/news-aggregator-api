from sqlalchemy.orm import Session
from app import models
from fastapi import HTTPException

def create_user(db: Session, name: str, email: str, password: str):
    existing_user = db.query(models.User).filter(models.User.email == email).first()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = models.User(name=name, email=email, password=password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    
    if not user or user.password != password:
        return None
    
    return user

def save_articles(db, articles):
    from app import models

    for article in articles:
        existing = db.query(models.Article).filter(models.Article.url == article["url"]).first()
        
        if not existing:
            new_article = models.Article(
                title=article["title"],
                content=article["content"],
                url=article["url"],
                category=article["category"]
            )
            db.add(new_article)
    
    db.commit()

def get_all_articles(db):
    from app import models
    return db.query(models.Article).all()

def search_articles(db, keyword):
    from app import models
    return db.query(models.Article).filter(
        models.Article.title.contains(keyword)
    ).all()

def add_bookmark(db, user_id, article_id):
    from app import models

    existing = db.query(models.Bookmark).filter(
        models.Bookmark.user_id == user_id,
        models.Bookmark.article_id == article_id
    ).first()

    if existing:
        return {"message": "Already bookmarked"}

    bookmark = models.Bookmark(user_id=user_id, article_id=article_id)
    db.add(bookmark)
    db.commit()
    return {"message": "Bookmarked successfully"}


def remove_bookmark(db, user_id, article_id):
    from app import models

    bookmark = db.query(models.Bookmark).filter(
        models.Bookmark.user_id == user_id,
        models.Bookmark.article_id == article_id
    ).first()

    if not bookmark:
        return {"message": "Bookmark not found"}

    db.delete(bookmark)
    db.commit()
    return {"message": "Bookmark removed"}


def get_user_bookmarks(db, user_id):
    from app import models

    return db.query(models.Bookmark).filter(
        models.Bookmark.user_id == user_id
    ).all()

def get_articles_by_category(db, category):
    from app import models
    return db.query(models.Article).filter(
        models.Article.category == category
    ).all()