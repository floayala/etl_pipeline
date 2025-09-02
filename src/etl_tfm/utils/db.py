import psycopg2
import logging
import os

def get_connection():
    """
    Devuelve una conexión a PostgreSQL usando variables de entorno
    (o valores por defecto de Docker Compose).
    """
    try:
        conn = psycopg2.connect(
            host=os.environ.get("DB_HOST", "postgres"),
            database=os.environ.get("DB_NAME", "airflow"),
            user=os.environ.get("DB_USER", "airflow"),
            password=os.environ.get("DB_PASSWORD", "airflow")
        )
        return conn
    except Exception as e:
        logging.error(f"Error conectando a la base de datos: {e}")
        raise

