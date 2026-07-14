import os
import time

from flask import Flask, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "app_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "app_password")
DB_NAME = os.getenv("DB_NAME", "hola_mundo_db")


def get_connection(retries=10, delay=3):
    """Intenta conectarse a MySQL, reintentando mientras el contenedor de la BD arranca."""
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
            )
            return conn
        except Error as e:
            last_error = e
            print(f"[Intento {attempt}/{retries}] No se pudo conectar a MySQL: {e}")
            time.sleep(delay)
    raise last_error


@app.route("/")
def hola_mundo():
    return "¡Hola Mundo! Aplicación Flask corriendo con Docker Compose."


@app.route("/db")
def hola_mundo_db():
    """Ruta que consulta la base de datos MySQL para demostrar la conexión."""
    try:
        conn = get_connection(retries=3, delay=2)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT mensaje, creado_en FROM saludos ORDER BY id DESC LIMIT 5")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()

        # Convertir datetime a string para que sea serializable en JSON
        for fila in filas:
            if "creado_en" in fila and fila["creado_en"] is not None:
                fila["creado_en"] = str(fila["creado_en"])

        return jsonify({
            "estado": "conectado",
            "mensaje": "Conexión exitosa a la base de datos MySQL",
            "saludos": filas
        })
    except Error as e:
        return jsonify({
            "estado": "error",
            "mensaje": f"No se pudo conectar a la base de datos: {str(e)}"
        }), 500


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
