from fastapi import status
from fastapi.exceptions import HTTPException
from models import Books
from schema import BookCreate
from sqlalchemy.orm import Session



def book_create(db: Session, book: BookCreate):
    new_book = Books(
        title=book.title,
        desc=book.desc
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book



def book_list(db: Session):
    books = db.query(Books).all() #Books.objects.
    return books


