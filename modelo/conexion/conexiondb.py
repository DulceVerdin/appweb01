import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row


class ConexionBD:
    def __init__(self):
        self.conexion = None

    def conectar(self):
        try:
            load_dotenv(override=True)

            self.conexion = psycopg.connect(
                host=os.environ["DB_HOST"],
                port=os.environ.get("DB_PORT", "5432"),
                dbname=os.environ["DB_NAME"],
                user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
                row_factory=dict_row,
            )
            print("Conexión exitosa a la base de datos.")
            return True
        except Exception as e:
            error = str(e).encode("ascii", errors="backslashreplace").decode("ascii")
            print(f"Error al conectar a la base de datos: {error}")
            return False

    def desconectar(self):
        if self.conexion:
            self.conexion.close()
            self.conexion = None
            print("Conexión cerrada.")

    def obtener_conexion(self):
        return self.conexion
