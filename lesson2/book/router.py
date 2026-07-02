from fastapi import APIRouter,  Depends
from book.schema import BookCreateSchema, BookUpdateSchema
from sqlalchemy.orm import Session
from database import get_db
from book.crud import book_create, book_list, book_detail, book_delete, book_update
from fastapi import status
from typing import List

router = APIRouter()


@router.post('/create', status_code=status.HTTP_201_CREATED)
def book_create_router(book: BookCreateSchema, db: Session = Depends(get_db)):
    return book_create(db, book)
    
@router.get('/list')
def book_list_router(db: Session = Depends(get_db)):
    return book_list(db)

@router.get('/detail/{book_id}')
def book_detail_router(book_id: int, db: Session = Depends(get_db)):
    return book_detail(db, book_id)

@router.delete('/delete/{book_id}')
def book_delate_router(book_id: int, db: Session = Depends(get_db)):
    return book_delete(db, book_id)

@router.patch('/update/{book_id}')
def book_update_router(book_id: int, book_data: BookUpdateSchema, db: Session = Depends(get_db)):
    return book_update(db=db, book_id=book_id, book_data=book_data)