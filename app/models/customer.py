import sqlite3
from typing import List, Optional

class CustomerModel:

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        cursor = conn.cursor()
        cursor.execute("SELECT CodComprador, ApellidoyNombre, Documento, Domicilio, Telefono, Mail FROM Compradores ORDER BY CodComprador DESC")
        return cursor.fetchall()

    @staticmethod
    def get_all_by_name(conn: sqlite3.Connection, name:str) -> List[sqlite3.Row]:
            cursor = conn.cursor()
            cursor.execute("SELECT CodComprador, ApellidoyNombre FROM Compradores WHERE ApellidoyNombre LIKE ?",(f"%{name}%",))
            return cursor.fetchall()

    @staticmethod
    def create(conn: sqlite3.Connection, nombre: str, dni:str,domicilio:str, telefono: Optional[str], mail: Optional[str]) -> int:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Compradores (ApellidoyNombre, Documento, Domicilio, Telefono, Mail) VALUES (?,?,?,?,?)", (nombre,dni,domicilio,telefono, mail))
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(conn: sqlite3.Connection,comprador_id:int , nombre: str, dni:str,domicilio:str, telefono:str, mail:str) -> bool:
                cursor = conn.cursor()
                cursor.execute("UPDATE Compradores SET ApellidoyNombre= ?, Documento = ?, Domicilio = ?, Telefono=?, Mail=? WHERE CodComprador = ?", (nombre,dni,domicilio,telefono,mail,comprador_id))
                conn.commit()
                return cursor.rowcount > 0

    @staticmethod
    def delete(conn: sqlite3.Connection, customer_id: int) -> bool:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Compradores WHERE CodComprador = ?", (customer_id,))
        conn.commit()
        return cursor.rowcount > 0