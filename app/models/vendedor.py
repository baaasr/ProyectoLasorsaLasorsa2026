import sqlite3
from typing import List, Optional

class VendedorModel:

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        cursor = conn.cursor()
        cursor.execute("SELECT CodVendedor, ApellidoyNombre, Categoria FROM Vendedores ORDER BY CodVendedor DESC")
        return cursor.fetchall()

    @staticmethod
    def get_all_by_name(conn: sqlite3.Connection, name:str) -> List[sqlite3.Row]:
            cursor = conn.cursor()
            cursor.execute("SELECT CodVendedor, ApellidoyNombre, Categoria FROM Vendedores WHERE ApellidoyNombre LIKE ?",(f"%{name}%",))
            return cursor.fetchall()
