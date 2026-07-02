from fastapi import status
from fastapi.exceptions import HTTPException
from book.models import Books
from book.schema import BookCreateSchema, BookUpdateSchema
from sqlalchemy.orm import Session



def book_create(db: Session, book: BookCreateSchema):
    new_book = Books(
        title=book.title,
        desc=book.desc
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    
    response = {
        'msg': "Book created",
        'status': status.HTTP_201_CREATED,
        'id': new_book.id
    }
    return response



def book_list(db: Session):
    books = db.query(Books).all() #Books.objects.
    response = {
        'msg': "Books",
        'status': status.HTTP_200_OK,
        'count': len(books),
        'books': books
    }
    return response


def book_detail(db: Session, book_id: int):
    book = db.query(Books).filter(Books.id == book_id).first()
    if not book:
        raise HTTPException(detail='Book not found', status_code=status.HTTP_404_NOT_FOUND)
    
    response = {
        'msg': "Book detail",
        'status': status.HTTP_200_OK,
        'book': book
    }
    return response

def book_delete(db: Session, book_id: int):
    book = db.query(Books).filter(Books.id == book_id).first()
    if not book:
        raise HTTPException(detail='Book not found', status_code=status.HTTP_404_NOT_FOUND)
    
    db.delete(book)
    db.commit()
    
    response = {
        'msg': "Book deleted",
        'status': status.HTTP_204_NO_CONTENT,
    }
    return response


def book_update(book_id: int, db: Session, book_data: BookUpdateSchema):
    book = db.query(Books).filter(Books.id == book_id).first()
    if not book:
        raise HTTPException(detail='Book not found', status_code=status.HTTP_404_NOT_FOUND)
    
    # if book_data.title:
    #     book.title = book_data.title
        
    # if book_data.desc:
    #     book.desc = book_data.desc
    for key, value in book_data.dict().items():
        if value is not None:
            setattr(book, key, value)
                
    db.commit()
    db.refresh(book)
    
    response = {
        'msg': "Book updated",
        'status': status.HTTP_200_OK,
        'book': book
    }
    return response