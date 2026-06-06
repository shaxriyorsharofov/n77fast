from fastapi import APIRouter

router = APIRouter()

@router.get('/')
def product():
    return {"page": 'Product'}

@router.get('/list')
def product_list():
    return {"products": ['olama', 'anor', 'gilos']}