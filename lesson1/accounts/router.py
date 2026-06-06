from fastapi import APIRouter

router = APIRouter()

@router.get('/')
def account():
    return {'msg': 'accounts app'}

@router.get('/login')
def login():
    return {'msg': 'login'}
