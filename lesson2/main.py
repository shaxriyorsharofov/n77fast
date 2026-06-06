from fastapi import FastAPI
import book.models
from database import engine

app = FastAPI()


book.models.Base.metadata.create_all(bind=engine)


@app.get('/')
def index():
    return {'msg': 'Main'}
