from pydantic import BaseModel , Field
from typing import List

class SaleCreate(BaseModel):
    Cod_Lote: str = Field(None)
    FechaVenta: str=Field(None)
    CodVendedor: int=Field(..., gt=0)
    CodComprador: int=Field(..., gt=0)
    FormaPago: str=Field(None)

class SaleResponse(BaseModel):
    id:int 
    
    class Config:
        from_attributes = True