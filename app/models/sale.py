import sqlite3
from typing import List, Dict
from fastapi import HTTPException

class SaleModel:

    @staticmethod
    def create_transaction(conn: sqlite3.Connection, comprador_id: int, vendedor_id:int, items:Dict,fecha:str,pago:str) -> int:
        cursor = conn.cursor()
        try:

            cursor.execute("SELECT CodComprador FROM Compradores WHERE CodComprador = ?", (comprador_id,))
            if not cursor.fetchone():
                raise HTTPException(status_code=404, detail="Comprador no encontrado")

            total_sale = 0.0


            cursor.execute("SELECT CodLote, Zona, Superficie, Disponible,Precio_m2 FROM Lotes disponibles WHERE CodLote = ?", (items["CodLote"],))
            prod = cursor.fetchone()
            if not prod:
                raise HTTPException(status_code=404, detail=f"El lote {items['CodLote']} no existe")

            total_sale = prod["price"] * items["Superficie"]
            
            cursor.execute("INSERT INTO Ventas (CodLote,FechaVenta,CodVendedor,CodComprador,Total,FormaPago) VALUES (?,?,?,?,?,?)", (items['CodLote'],fecha, vendedor_id,comprador_id, total_sale,pago))
            sale_id = cursor.lastrowid

            cursor.execute("UPDATE Lotes disponibles SET Disponible = ? WHERE CodLote = ?", ('NO',items['CodLote']))

            conn.commit()
            return sale_id
        
        except Exception:
            conn.rollback()
            raise

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[dict]:
            cursor = conn.cursor()
            cursor.execute("""
            
            SELECT s.CodVenta, s.CodLote, s.FechaVenta, c.ApellidoyNombre as comprador, v.ApellidoYNombre as vendedor, s.Total, s.FormaPago
            FROM Ventas s
            JOIN Compradores c ON s.CodComprador = c.CodComprador
            JOIN Vendedores v ON s.CodVendedor = v.CodVendedor
            ORDER BY s.CodVenta DESC
            """)

            sales = [dict(row) for row in cursor.fetchall()]

            """ 
            for s in sales:
            cursor.execute(

            SELECT sd.id, sd.product_id, p.name as product_name, sd.quantity, sd.unit_price, sd.subtotal
            FROM sale_details sd
            JOIN products p ON sd.product_id = p.id
            WHERE sd.sale_id = ?

            , (s["id"],))
            s["items"] = [dict(d) for d in cursor.fetchall()]
            """
            return sales
