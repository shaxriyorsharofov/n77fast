from fastapi import FastAPI 
from products.router import router as product_router
from accounts.router import router as account_router


app = FastAPI()

app.include_router(product_router, prefix='/product', tags=['Product'])
app.include_router(account_router, prefix='/account', tags=['Account'])


@app.get('/')
def test():
    return {"Message": "Fastapi"}



