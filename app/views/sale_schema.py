from pydantic import BaseModel, Field, field_validator
from typing import Literal
from datetime import datetime

class SaleCreate(BaseModel):
    CodLote: str = Field(..., min_length=1)
    FechaVenta: str
    CodVendedor: int = Field(..., gt=0)
    CodComprador: int = Field(..., gt=0)
    FormaPago: Literal["Efectivo", "Cuotas"]

    @field_validator("FechaVenta")
    @classmethod
    def validar_fecha(cls, value):
        try:
            datetime.strptime(value, "%d/%m/%Y")
        except ValueError:
            raise ValueError("La fecha debe ser válida y tener formato DD/MM/AAAA.")
        return value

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