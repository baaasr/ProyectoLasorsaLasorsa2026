from pydantic import BaseModel , Field

class VendedorBase(BaseModel):
    ApellidoyNombre:str = Field(None,max_length=100)
    Categoria:str = Field(None,max_length=100)
    
class VendedorCreate(VendedorBase):
    pass

class VendedorUpdate(VendedorBase):
    pass

class VendedorResponse(VendedorBase):
    CodVendedor: int

    class Config:
        from_attributes = True