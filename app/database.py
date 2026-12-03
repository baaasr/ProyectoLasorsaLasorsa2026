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
                        "CodComprador" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                        "ApellidoyNombre" TEXT,
                        "Documento" TEXT,
                        "Domicilio" TEXT,
                        "Telefono" TEXT,
                        "Mail" TEXT
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Vendedores" (
                        "CodVendedor" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                        "ApellidoyNombre" TEXT,
                        "Categoria" TEXT
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Datos_vend" (
                        "CodVendedor" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                        "Domicilio" TEXT,
                        "Localidad" TEXT,
                        "Fecha_Nacimiento" TEXT,
                        FOREIGN KEY ("CodVendedor")
                            REFERENCES "Vendedores" ("CodVendedor")
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Lotes disponibles" (
                        "CodLote" TEXT NOT NULL PRIMARY KEY UNIQUE,
                        "Zona" TEXT,
                        "Superficie" INTEGER,
                        "Disponible" TEXT,
                        "Precio_m2" INTEGER
                    )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "Ventas" (
                        "CodVenta" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                        "CodLote" TEXT,
                        "FechaVenta" TEXT,
                        "CodVendedor" INTEGER NOT NULL,
                        "CodComprador" INTEGER NOT NULL,
                        "Total" REAL NOT NULL,
                        "FormaPago" TEXT,
        
            
                        FOREIGN KEY ("CodLote")
                            REFERENCES "Lotes disponibles" ("CodLote"),
            
                        FOREIGN KEY ("CodVendedor")
                            REFERENCES "Vendedores" ("CodVendedor"),
            
                        FOREIGN KEY ("CodComprador")
                            REFERENCES "Compradores" ("CodComprador")
                    )
        """)

        # Cargar los registros originales sin duplicarlos si se ejecuta nuevamente.
        if not cursor.execute('SELECT 1 FROM "Compradores" LIMIT 1').fetchone():
            cursor.executemany('INSERT OR IGNORE INTO "Compradores" (ApellidoyNombre, Documento, Domicilio, Telefono, Mail )VALUES (?, ?, ?, ?, ?)', [
                ('Pérez Noelia', '12897654', 'Castro 2134', ' 4921-7392', None),
                ('Fernández Lucas', '16789876', 'Pergamino 23', ' 4625-4367', None),
                ('Perez Claudia', '17890765', 'San Juan 3456', None, None),
                ('Sánchez Roberto', '20987456', 'Sarmiento 289', ' 4304-6789', None),
                ('Vera Carlos', '30987654', 'Castro Barros 870', ' 4234-6789', None),
                ('García Laura', '16789123', 'Maipú 870', ' 4567-9087', None),
                ('Gonzalez Jorge', '15678345', 'Cuba 1450', None, None),
                ('Martinez Lucía', '14526098', 'Santa fe 568', ' 4897-3456', None),
                ('Suarez Emilce', '12098356', 'Formosa 98', ' 4625-8974', None),
                ('Vera Carla', '18765234', 'Santa Fe 4576', ' 4852-6932', None),
                ('Ramirez Claudia', '19876345', 'Arce 1289', None, None),
                ('Gutierrez Marta', '17890234', 'Potosí 567', ' 4526-3125', None),
                ('Marino Yessica', '25789609', 'Cabildo 1834', ' 4589-6325', None),
                ('Blanco Javier', '32987655', 'Garay 567', None, None),
                ('Rial José', '30447900', 'Santa Fe 1890', '4823-7809', None),
                ('Paez Miriam', '20987653', 'Berutti 1200', None, None),
                ('Canto Martín', '16944654', 'Rivadavia 2890', '5703-6578', None),
                ('Santos Pablo', '12987800', 'Ecuador 2373', '4962-1256', None),
                ('Fandiño Rocío', '18977554', 'Belgrano 1435', '5902-2321', None),
                ('Esteban Ana', '28887901', 'Amenabar 1470', None, None),
                ('Lopez Hernán', '14947620', 'Cabildo 2456', '4790-4020', None),
                ('Salas Juan', '10899347', 'Rosario 1345', '4923-5478', None),
                ('Zamora Elena', '23196780', 'Paraná 789', None, None),
                ('Ruiz Elsa', '20678123', 'Arenales 2413', '4827-7865', None),
                ('Merlo Ricardo', '14090234', 'Viel 1200', None, None),
                ('Juarez Emilia', '31234568', 'Gallo 1502', '4821-1245', None)
            ])
        if not cursor.execute('SELECT 1 FROM "Vendedores" LIMIT 1').fetchone():
            cursor.executemany('INSERT OR IGNORE INTO "Vendedores" (ApellidoyNombre, Categoria) VALUES (?, ?)', [
                ('Salas, Juan', 'Junior'),
                ('Brown, Maria', 'Junior'),
                ('Gomez, Marcelo', 'Senior'),
                ('Katz, Lucia', 'Senior'),
                ('Lamas, Sofia', 'Junior'),
                ('Lopez, Ezequiel', 'Senior'),
                ('Rodríguez Alberto', 'Senior'),
                ('Suarez Marianela', 'Junior')
            ])
        if not cursor.execute('SELECT 1 FROM "Datos_vend" LIMIT 1').fetchone():
            cursor.executemany('INSERT OR IGNORE INTO "Datos_vend" (Domicilio, Localidad, Fecha_Nacimiento) VALUES (?, ?, ?)', [
                ('Maure 1230', 'CABA', '1960-12-15 00:00:00'),
                ('Castelli 456', 'Olivos', '1990-07-02 00:00:00'),
                ('French 978', 'CABA', '1995-12-23 00:00:00'),
                ('Mitre 2300', 'Quilmes', '1982-03-14 00:00:00'),
                ('Mansilla 1800', 'CABA', '1992-09-07 00:00:00'),
                ('Maipú 1300', 'Olivos', '1987-11-14 00:00:00'),
                ('Alvear 689', 'Quilmes', '1993-05-10 00:00:00'),
                ('Parana 1790', 'CABA', '1965-10-03 00:00:00')
            ])
    
        cursor.executemany('INSERT OR IGNORE INTO "Lotes disponibles" (CodLote, Zona, Superficie, Disponible, Precio_m2)VALUES (?, ?, ?, ?, ?)', [
            ('NO-100', 'NORTE', 1500, 'SI', 500),
            ('NO-110', 'NORTE', 1500, 'NO', 700),
            ('NO-120', 'NORTE', 1500, 'NO', 800),
            ('NO-130', 'NORTE', 1500, 'SI', 800),
            ('NO-140', 'NORTE', 1500, 'SI', 800),
            ('NO-150', 'NORTE', 1500, 'NO', 800),
            ('NO-160', 'NORTE', 1500, 'SI', 800),
            ('NO-170', 'NORTE', 1500, 'SI', 800),
            ('NO-180', 'NORTE', 1500, 'SI', 700),
            ('NO-190', 'NORTE', 1500, 'SI', 500),
            ('NO-200', 'OESTE', 1500, 'SI', 500),
            ('NO-210', 'OESTE', 1500, 'SI', 700),
            ('NO-220', 'OESTE', 1500, 'SI', 800),
            ('NO-230', 'OESTE', 1500, 'SI', 700),
            ('NO-240', 'OESTE', 1500, 'SI', 500),
            ('SE-250', 'SUR', 1500, 'SI', 500),
            ('SE-260', 'SUR', 1500, 'SI', 700),
            ('SE-270', 'SUR', 1500, 'SI', 800),
            ('SE-280', 'SUR', 1500, 'SI', 800),
            ('SE-290', 'SUR', 1500, 'SI', 800),
            ('SE-300', 'SUR', 1500, 'SI', 800),
            ('SE-310', 'SUR', 1500, 'SI', 800),
            ('SE-320', 'SUR', 1500, 'SI', 800),
            ('SE-330', 'SUR', 1500, 'SI', 700),
            ('SE-340', 'SUR', 1500, 'SI', 500),
            ('SE-350', 'ESTE', 1500, 'SI', 500),
            ('SE-360', 'ESTE', 1500, 'SI', 700),
            ('SE-370', 'ESTE', 1500, 'SI', 800),
            ('SE-380', 'ESTE', 1500, 'SI', 700),
            ('SE-390', 'ESTE', 1500, 'SI', 500),
            ('NO-400', 'NORTE', 500, 'SI', 300),
            ('NO-410', 'NORTE', 500, 'SI', 300),
            ('NO-420', 'NORTE', 500, 'SI', 400),
            ('NO-430', 'NORTE', 500, 'SI', 400),
            ('NO-440', 'NORTE', 500, 'SI', 400),
            ('NO-450', 'NORTE', 500, 'SI', 400),
            ('NO-460', 'NORTE', 500, 'SI', 300),
            ('NO-470', 'NORTE', 500, 'SI', 300),
            ('SE-480', 'SUR', 500, 'SI', 300),
            ('SE-490', 'SUR', 500, 'SI', 300),
            ('SE-500', 'SUR', 500, 'SI', 400),
            ('SE-510', 'SUR', 500, 'SI', 400),
            ('SE-520', 'SUR', 500, 'SI', 400),
            ('SE-530', 'SUR', 500, 'SI', 400),
            ('SE-540', 'SUR', 500, 'SI', 300),
            ('SE-550', 'SUR', 500, 'SI', 300)
        ])
        if not cursor.execute('SELECT 1 FROM "Ventas" LIMIT 1').fetchone():
            cursor.executemany('INSERT OR IGNORE INTO "Ventas" (CodLote, FechaVenta, CodVendedor,CodComprador,Total,FormaPago) VALUES (?, ?, ?, ?,?, ?)', [
                ('NO-110', '2020-01-10 00:00:00', 1, 1,1050000, 'CUOTAS'),
                ('NO-120', '2020-02-04 00:00:00', 8, 2,1200000, 'EFECTIVO'),
                ('NO-150', '2020-02-08 00:00:00', 1, 3, 1200000,'EFECTIVO')
                
            ])
    
        conn.commit()

