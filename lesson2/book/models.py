from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Books(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True)
    title = Column(String)
    desc = Column(String(200))
    author = Column(String(30), nullable=True)
    