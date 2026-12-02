from pydantic import BaseModel , Field

class ProductBase(BaseModel):
    CodLote:str = Field(...,min_length=1,max_length=100)
    Zona:str = Field(None,min_length=1,max_length=100)
    Superficie:int = Field(None, gt=0)
    EstadoVenta:str = Field(None,min_length=1,max_length=100)
    Precio_m2: float = Field(..., gt=0)

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True