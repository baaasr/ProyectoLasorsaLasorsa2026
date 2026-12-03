from fastapi import APIRouter, Depends, status
import sqlite3
from typing import List

from app.database import get_db_connection
from app.models.vendedor import VendedorModel
from app.views import VendedorResponse

router = APIRouter(prefix="/vendedor", tags=["Vendedor"])

@router.get("/", response_model=List[VendedorResponse])
def get_vendedores(db: sqlite3.Connection = Depends(get_db_connection)):
    return [dict(v) for v in VendedorModel.get_all(db)]
