import sqlite3
from fastapi import HTTPException, status
from app.models.product import ProductModel
from app.views import ProductCreate, ProductUpdate

class ProductController:

    @staticmethod
    def list_products(conn: sqlite3.Connection):
        rows = ProductModel.get_all(conn)
        return [dict(row) for row in rows]

    @staticmethod
    def get_product(conn: sqlite3.Connection, product_id: str):
        row = ProductModel.get_by_id(conn, product_id)
        if not row:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"El lote con el codigo {product_id} no se encuentra."
            )
        return dict(row)

    @staticmethod
    def create_product(conn: sqlite3.Connection, data: ProductCreate):
        ProductModel.create(conn, data.CodLote,data.Zona ,data.Superficie ,data.Disponible , data.Precio_m2)
        return{**data.model_dump()}

    @staticmethod
    def update_product(conn: sqlite3.Connection, product_id: str ,data: ProductUpdate):
        update = ProductModel.update(conn, product_id, data.Zona, data.Superficie, data.Disponible,data.Precio_m2)
        if not update:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"El lote con el codigo {product_id} no se encuentra."
            )
        return {**data.model_dump(), "CodLote": product_id}

    @staticmethod
    def delete_product(conn: sqlite3.Connection, product_id: str):
        try:
            delete = ProductModel.delete(conn, product_id)
            if not delete:
                 raise HTTPException(
                     status_code=status.HTTP_404_NOT_FOUND,
                     detail=f"El lote con el codigo {product_id} no se encuentra."
                    )
            return {"detail": "Lote eliminado exitosamente"}
        except sqlite3.IntegrityError:
            raise HTTPException(status_code=400, detail="No se puede eliminar un lote que ya tiene una venta asociada")