import sqlite3
from typing import Generator

DB_NAME = "campo.sqlite"


def get_db_connection() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
    finally:
        conn.close()


def init_db() -> None:
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Compradores" (
                        "CodComprador" TEXT NOT NULL PRIMARY KEY,
                        "ApellidoyNombre" TEXT,
                        "Documento" TEXT,
                        "Domicilio" TEXT,
                        "Telefono" TEXT,
                        "Mail" TEXT
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Vendedores" (
                        "CodVendedor" INTEGER NOT NULL PRIMARY KEY,
                        "NombreyApellido" TEXT,
                        "Categoría" TEXT
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Datos_vend" (
                        "CodVendedor" INTEGER NOT NULL PRIMARY KEY,
                        "Domicilio" TEXT,
                        "Localidad" TEXT,
                        "Fecha Nacimiento" TEXT,
                        FOREIGN KEY ("CodVendedor")
                            REFERENCES "Vendedores" ("CodVendedor")
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Lotes disponibles" (
                        "CodLote" TEXT NOT NULL PRIMARY KEY,
                        "Zona" TEXT,
                        "Superficie" INTEGER,
                        "Venta Si/No" TEXT,
                        "Precio m2" INTEGER
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Ventas" (
                        "CodVenta" INTEGER NOT NULL,
                        "CodLote" TEXT NOT NULL,
                        "Fecha Venta" TEXT,
                        "CodVendedor" INTEGER,
                        "CodComprador" TEXT,
                        "Forma Pago" TEXT,
            
                        PRIMARY KEY ("CodVenta", "CodLote"),
            
                        FOREIGN KEY ("CodLote")
                            REFERENCES "Lotes disponibles" ("CodLote"),
            
                        FOREIGN KEY ("CodVendedor")
                            REFERENCES "Vendedores" ("CodVendedor"),
            
                        FOREIGN KEY ("CodComprador")
                            REFERENCES "Compradores" ("CodComprador")
                    )
        """)

        # Cargar los registros originales sin duplicarlos si se ejecuta nuevamente.

        cursor.executemany('INSERT OR IGNORE INTO "Compradores" VALUES (?, ?, ?, ?, ?, ?)', [
            ('C1', 'Pérez Noelia', '12897654', 'Castro 2134', ' 4921-7392', None),
            ('C2', 'Fernández Lucas', '16789876', 'Pergamino 23', ' 4625-4367', None),
            ('C3', 'Perez Claudia', '17890765', 'San Juan 3456', None, None),
            ('C4', 'Sánchez Roberto', '20987456', 'Sarmiento 289', ' 4304-6789', None),
            ('C5', 'Vera Carlos', '30987654', 'Castro Barros 870', ' 4234-6789', None),
            ('C6', 'García Laura', '16789123', 'Maipú 870', ' 4567-9087', None),
            ('C7', 'Gonzalez Jorge', '15678345', 'Cuba 1450', None, None),
            ('C8', 'Martinez Lucía', '14526098', 'Santa fe 568', ' 4897-3456', None),
            ('C9', 'Suarez Emilce', '12098356', 'Formosa 98', ' 4625-8974', None),
            ('C10', 'Vera Carla', '18765234', 'Santa Fe 4576', ' 4852-6932', None),
            ('C11', 'Ramirez Claudia', '19876345', 'Arce 1289', None, None),
            ('C12', 'Gutierrez Marta', '17890234', 'Potosí 567', ' 4526-3125', None),
            ('C13', 'Marino Yessica', '25789609', 'Cabildo 1834', ' 4589-6325', None),
            ('C14', 'Blanco Javier', '32987655', 'Garay 567', None, None),
            ('C15', 'Rial José', '30447900', 'Santa Fe 1890', '4823-7809', None),
            ('C16', 'Paez Miriam', '20987653', 'Berutti 1200', None, None),
            ('C17', 'Canto Martín', '16944654', 'Rivadavia 2890', '5703-6578', None),
            ('C18', 'Santos Pablo', '12987800', 'Ecuador 2373', '4962-1256', None),
            ('C19', 'Fandiño Rocío', '18977554', 'Belgrano 1435', '5902-2321', None),
            ('C20', 'Esteban Ana', '28887901', 'Amenabar 1470', None, None),
            ('C21', 'Lopez Hernán', '14947620', 'Cabildo 2456', '4790-4020', None),
            ('C22', 'Salas Juan', '10899347', 'Rosario 1345', '4923-5478', None),
            ('C23', 'Zamora Elena', '23196780', 'Paraná 789', None, None),
            ('C24', 'Ruiz Elsa', '20678123', 'Arenales 2413', '4827-7865', None),
            ('C25', 'Merlo Ricardo', '14090234', 'Viel 1200', None, None),
            ('C26', 'Juarez Emilia', '31234568', 'Gallo 1502', '4821-1245', None)
        ])

        cursor.executemany('INSERT OR IGNORE INTO "Vendedores" VALUES (?, ?, ?)', [
            (1, 'Salas, Juan', 'Junior'),
            (2, 'Brown, Maria', 'Junior'),
            (3, 'Gomez, Marcelo', 'Senior'),
            (4, 'Katz, Lucia', 'Senior'),
            (5, 'Lamas, Sofia', 'Junior'),
            (6, 'Lopez, Ezequiel', 'Senior'),
            (7, 'Rodríguez Alberto', 'Senior'),
            (8, 'Suarez Marianela', 'Junior')
        ])

        cursor.executemany('INSERT OR IGNORE INTO "Datos_vend" VALUES (?, ?, ?, ?)', [
            (1, 'Maure 1230', 'CABA', '1960-12-15 00:00:00'),
            (2, 'Castelli 456', 'Olivos', '1990-07-02 00:00:00'),
            (3, 'French 978', 'CABA', '1995-12-23 00:00:00'),
            (4, 'Mitre 2300', 'Quilmes', '1982-03-14 00:00:00'),
            (5, 'Mansilla 1800', 'CABA', '1992-09-07 00:00:00'),
            (6, 'Maipú 1300', 'Olivos', '1987-11-14 00:00:00'),
            (7, 'Alvear 689', 'Quilmes', '1993-05-10 00:00:00'),
            (8, 'Parana 1790', 'CABA', '1965-10-03 00:00:00')
        ])

        cursor.executemany('INSERT OR IGNORE INTO "Lotes disponibles" VALUES (?, ?, ?, ?, ?)', [
            ('NO-100', 'NORTE', 1500, 'NO', 500),
            ('NO-110', 'NORTE', 1500, 'SI', 700),
            ('NO-120', 'NORTE', 1500, 'SI', 800),
            ('NO-130', 'NORTE', 1500, 'NO', 800),
            ('NO-140', 'NORTE', 1500, 'NO', 800),
            ('NO-150', 'NORTE', 1500, 'SI', 800),
            ('NO-160', 'NORTE', 1500, 'SI', 800),
            ('NO-170', 'NORTE', 1500, 'NO', 800),
            ('NO-180', 'NORTE', 1500, 'SI', 700),
            ('NO-190', 'NORTE', 1500, 'SI', 500),
            ('NO-200', 'OESTE', 1500, 'NO', 500),
            ('NO-210', 'OESTE', 1500, 'SI', 700),
            ('NO-220', 'OESTE', 1500, 'NO', 800),
            ('NO-230', 'OESTE', 1500, 'SI', 700),
            ('NO-240', 'OESTE', 1500, 'NO', 500),
            ('SE-250', 'SUR', 1500, 'NO', 500),
            ('SE-260', 'SUR', 1500, 'SI', 700),
            ('SE-270', 'SUR', 1500, 'SI', 800),
            ('SE-280', 'SUR', 1500, 'NO', 800),
            ('SE-290', 'SUR', 1500, 'SI', 800),
            ('SE-300', 'SUR', 1500, 'SI', 800),
            ('SE-310', 'SUR', 1500, 'NO', 800),
            ('SE-320', 'SUR', 1500, 'SI', 800),
            ('SE-330', 'SUR', 1500, 'SI', 700),
            ('SE-340', 'SUR', 1500, 'NO', 500),
            ('SE-350', 'ESTE', 1500, 'NO', 500),
            ('SE-360', 'ESTE', 1500, 'SI', 700),
            ('SE-370', 'ESTE', 1500, 'SI', 800),
            ('SE-380', 'ESTE', 1500, 'SI', 700),
            ('SE-390', 'ESTE', 1500, 'NO', 500),
            ('NO-400', 'NORTE', 500, 'NO', 300),
            ('NO-410', 'NORTE', 500, 'SI', 300),
            ('NO-420', 'NORTE', 500, 'NO', 400),
            ('NO-430', 'NORTE', 500, 'SI', 400),
            ('NO-440', 'NORTE', 500, 'SI', 400),
            ('NO-450', 'NORTE', 500, 'NO', 400),
            ('NO-460', 'NORTE', 500, 'SI', 300),
            ('NO-470', 'NORTE', 500, 'NO', 300),
            ('SE-480', 'SUR', 500, 'NO', 300),
            ('SE-490', 'SUR', 500, 'SI', 300),
            ('SE-500', 'SUR', 500, 'SI', 400),
            ('SE-510', 'SUR', 500, 'NO', 400),
            ('SE-520', 'SUR', 500, 'SI', 400),
            ('SE-530', 'SUR', 500, 'SI', 400),
            ('SE-540', 'SUR', 500, 'SI', 300),
            ('SE-550', 'SUR', 500, 'NO', 300)
        ])

        cursor.executemany('INSERT OR IGNORE INTO "Ventas" VALUES (?, ?, ?, ?, ?, ?)', [
            (1, 'NO-110', '2020-01-10 00:00:00', 1, 'C1', 'CUOTAS'),
            (2, 'NO-120', '2020-02-04 00:00:00', 8, 'C2', 'EFECTIVO'),
            (3, 'NO-150', '2020-02-08 00:00:00', 1, 'C3', 'EFECTIVO'),
            (4, 'NO-160', '2020-03-15 00:00:00', 6, 'C4', 'CUOTAS'),
            (5, 'NO-180', '2020-02-20 00:00:00', 8, 'C5', 'CUOTAS'),
            (6, 'NO-190', '2019-12-20 00:00:00', 1, 'C6', 'CUOTAS'),
            (7, 'NO-210', '2020-03-02 00:00:00', 6, 'C7', 'EFECTIVO'),
            (8, 'NO-230', '2019-12-02 00:00:00', 7, 'C8', 'EFECTIVO'),
            (9, 'SE-260', '2020-02-15 00:00:00', 2, 'C9', 'CUOTAS'),
            (10, 'SE-270', '2019-11-20 00:00:00', 4, 'C10', 'CUOTAS'),
            (11, 'SE-290', '2020-02-03 00:00:00', 5, 'C11', 'CUOTAS'),
            (12, 'SE-300', '2020-03-15 00:00:00', 5, 'C12', 'EFECTIVO'),
            (13, 'SE-320', '2019-12-18 00:00:00', 2, 'C13', 'EFECTIVO'),
            (14, 'SE-330', '2020-01-23 00:00:00', 2, 'C14', 'CUOTAS'),
            (15, 'SE-360', '2020-03-12 00:00:00', 3, 'C15', 'CUOTAS'),
            (16, 'SE-370', '2019-11-30 00:00:00', 4, 'C16', 'EFECTIVO'),
            (17, 'SE-380', '2020-03-16 00:00:00', 3, 'C17', 'CUOTAS'),
            (18, 'NO-410', '2019-12-10 00:00:00', 7, 'C18', 'EFECTIVO'),
            (19, 'NO-430', '2020-01-30 00:00:00', 8, 'C19', 'CUOTAS'),
            (20, 'NO-440', '2019-12-06 00:00:00', 6, 'C20', 'CUOTAS'),
            (21, 'NO-460', '2019-12-10 00:00:00', 7, 'C21', 'EFECTIVO'),
            (22, 'SE-490', '2020-03-14 00:00:00', 2, 'C22', 'EFECTIVO'),
            (23, 'SE-500', '2019-11-15 00:00:00', 4, 'C23', 'CUOTAS'),
            (24, 'SE-520', '2020-02-28 00:00:00', 5, 'C24', 'CUOTAS'),
            (25, 'SE-530', '2020-03-10 00:00:00', 3, 'C25', 'EFECTIVO'),
            (26, 'SE-540', '2019-11-17 00:00:00', 3, 'C26', 'EFECTIVO')
        ])

        conn.commit()


if __name__ == "__main__":
    init_db()
    with sqlite3.connect(DB_NAME) as conn:
        print(f"Base de datos creada correctamente: {DB_NAME}")
        cantidad = conn.execute('SELECT COUNT(*) FROM "Compradores"').fetchone()[0]
        print(f"Compradores: {cantidad} registros")
        cantidad = conn.execute('SELECT COUNT(*) FROM "Vendedores"').fetchone()[0]
        print(f"Vendedores: {cantidad} registros")
        cantidad = conn.execute('SELECT COUNT(*) FROM "Datos_vend"').fetchone()[0]
        print(f"Datos_vend: {cantidad} registros")
        cantidad = conn.execute('SELECT COUNT(*) FROM "Lotes disponibles"').fetchone()[0]
        print(f"Lotes disponibles: {cantidad} registros")
        cantidad = conn.execute('SELECT COUNT(*) FROM "Ventas"').fetchone()[0]
        print(f"Ventas: {cantidad} registros")
