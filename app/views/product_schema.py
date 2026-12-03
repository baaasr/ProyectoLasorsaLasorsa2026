from pydantic import BaseModel , Field

class ProductBase(BaseModel):
    Zona:str = Field(None,min_length=1,max_length=100)
    Superficie:int = Field(None, gt=0)
    Disponible:str = Field(None,min_length=1,max_length=100)
    Precio_m2: int = Field(..., gt=0)

class ProductCreate(ProductBase):
    CodLote:str = Field(...,min_length=1,max_length=100)


class ProductUpdate(ProductBase):
    pass

class ProductResponse(ProductBase):
    CodLote: str

    class Config:
        from_attributes = True