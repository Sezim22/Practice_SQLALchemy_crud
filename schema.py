from pydantic import BaseModel, EmailStr

class UserProfileSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    user_name: str

    class Config:
        form_attributes = True

class CategorySchema(BaseModel):
    id: int
    category_name: str

    class Config:
        form_attributes = True

class ProductOutSchema(BaseModel):
    id: int
    product_name: str
    image: int
    price: int

    class Config:
        form_attributes = True

class ProductCreateSchema(BaseModel):
    product_name: str
    image: int
    price: int
    category_id: int

    class Config:
        form_attributes = True
