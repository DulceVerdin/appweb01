import logging
import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
ENV_FILE = Path(__file__).resolve().with_name(".env")


class ConexionBD:
    def __init__(self):
        self.conexion = None

    def conectar(self):
        self.desconectar()
        load_dotenv(dotenv_path=ENV_FILE)

        variables_requeridas = (
            "DB_HOST",
            "DB_NAME",
            "DB_USER",
            "DB_PASSWORD",
        )
        faltantes = [nombre for nombre in variables_requeridas if not os.getenv(nombre)]
        if faltantes:
            logger.warning(
                "No se puede conectar a la base de datos; faltan variables: %s",
                ", ".join(faltantes),
            )
            return False

        try:
            self.conexion = psycopg2.connect(
                host=os.environ["DB_HOST"],
                port=os.getenv("DB_PORT", "5432"),
                dbname=os.environ["DB_NAME"],
                user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
                connect_timeout=5,
            )
        except (psycopg2.Error, ValueError) as error:
            logger.warning("No fue posible conectar con PostgreSQL: %s", error)
            self.conexion = None
            return False

        return self.verificar_conexion()

    def verificar_conexion(self):
        if self.conexion is None or self.conexion.closed:
            return False

        try:
            with self.conexion.cursor() as cursor:
                cursor.execute("SELECT 1")
                return cursor.fetchone() == (1,)
        except psycopg2.Error as error:
            logger.warning("Falló la prueba de conexión con PostgreSQL: %s", error)
            return False

    def desconectar(self):
        if self.conexion is not None:
            try:
                self.conexion.close()
            except psycopg2.Error as error:
                logger.warning("No fue posible cerrar la conexión PostgreSQL: %s", error)
            finally:
                self.conexion = None

    def obtener_conexion(self):
        return self.conexion
