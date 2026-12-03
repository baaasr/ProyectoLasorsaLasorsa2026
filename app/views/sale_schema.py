from pydantic import BaseModel , Field

class SaleCreate(BaseModel):
    CodLote: str = Field(..., min_length=1)
    FechaVenta: str
    CodVendedor: int = Field(..., gt=0)
    CodComprador: int = Field(..., gt=0)
    FormaPago: str

class SaleResponse(BaseModel):
    CodVenta: int
    CodLote: str
    FechaVenta: str
    comprador: str
    vendedor: str
    Total: float
    FormaPago: str

    class Config:
        from_attributes = True