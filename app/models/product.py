import sqlite3
from typing import List, Optional

class ProductModel:

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        cursor = conn.cursor()
        cursor.execute("SELECT CodLote, Zona, Superficie, Disponible, Precio_m2 FROM 'Lotes disponibles' ORDER BY CodLote DESC")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(conn: sqlite3.Connection, product_id: str) -> Optional[sqlite3.Row]:
        cursor = conn.cursor() 
        cursor.execute("SELECT CodLote, Zona, Superficie, Disponible, Precio_m2 FROM 'Lotes disponibles' WHERE CodLote = ?",(product_id,))
        return cursor.fetchone()

    @staticmethod
    def create(conn: sqlite3.Connection, codigo: str, zona: str, superficie: int, disponible: str, precio: int) -> int:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO 'Lotes disponibles' (CodLote, Zona, Superficie, Disponible, Precio_m2) VALUES (?,?,?,?,?)", (codigo, zona, superficie, disponible, precio))
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(conn: sqlite3.Connection,codigo: str, zona: str, superficie: int, disponible: str, precio: int) -> bool:
            cursor = conn.cursor()
            cursor.execute("UPDATE 'Lotes disponibles' SET Zona = ?, Superficie = ?, Disponible = ?, Precio_m2= ? WHERE CodLote = ?", (zona, superficie, disponible, precio, codigo))
            conn.commit()
            return cursor.rowcount > 0
    
    @staticmethod
    def delete(conn: sqlite3.Connection, codigo: str) -> bool:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM 'Lotes disponibles' WHERE CodLote = ?", (codigo,))
        conn.commit()
        return cursor.rowcount > 0