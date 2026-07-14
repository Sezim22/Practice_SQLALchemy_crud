from fastapi import FastAPI, HTTPException, Depends
from unicodedata import category

from models import Category, Product
from schema import CategorySchema
from database import SessionLocal
from sqlalchemy.orm import Session
from typing import List
import uvicorn
from schema import ProductOutSchema, ProductCreateSchema


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

shop_app = FastAPI()


@shop_app.post('/create/', response_model=CategorySchema)
async def create_category(category: CategorySchema, db: Session = Depends(get_db)):
    category_db = Category(category_name = category.category_name)
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@shop_app.get('/', response_model=List[CategorySchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()

@shop_app.get('/{category_id}/')
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id==category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Kategoriya jok')
    return category_db


@shop_app.put('/{category_id}/', response_model=dict)
async def update_category(category: CategorySchema, category_id: int,
                          db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Kategoriya jok')
    category_db.category_name = category.category_name

    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return {'message': 'Updated'}

@shop_app.delete('/{category_id}/')
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id==category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Kategoriya jok')

    db.delete(category_db)
    db.commit()
    return {'message': 'Deleted'}


@shop_app.post('/product/create/', response_model=dict)
async def product_create(product: ProductCreateSchema, db: Session = Depends(get_db)):
    product_db = Product(**product.model_dump())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return {'message': 'Saved'}

@shop_app.get('/product/', response_model=List[ProductOutSchema])
async def product_list(db: Session = Depends(get_db)):
    return db.query(Product).all()

@shop_app.get('/product/{product_id}/', response_model=ProductOutSchema)
async def product_detail(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if product_db is None:
        raise HTTPException(status_code=404, detail='Product jok')
    return product_db


@shop_app.put('/{product_id}/', response_model=ProductOutSchema)
async def update_product(product_id: int, product: ProductCreateSchema,
                          db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if product_db is None:
        raise HTTPException(status_code=404, detail='Kategoriya jok')
    for product_key, product_value in  product.dict().items():
        setattr(product_db, product_key, product_value)

    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return {'message': 'Updated'}

@shop_app.delete('/{product_id}/')
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if product_db is None:
        raise HTTPException(status_code=404, detail='Kategoriya jok')

    db.delete(product_db)
    db.commit()
    return {'message': 'Deleted'}



if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=2000)
