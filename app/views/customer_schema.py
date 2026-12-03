from pydantic import BaseModel , Field
from typing import Optional

class CustomerBase(BaseModel):
    ApellidoyNombre:str = Field(...,min_length=1,max_length=150)
    Documento: Optional[str] = Field(None, max_length=8)
    Domicilio: str = Field(...,max_length=150)
    Telefono: Optional[str] = Field(None,max_length=15)
    Mail: Optional[str] = Field(None,max_length=150)

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(CustomerBase):
    pass


class CustomerResponse(CustomerBase):
    CodComprador: int
    
    class Config:
        from_attributes = True