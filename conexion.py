# conexion.py
import mysql.connector

def conectar_bd():
    try:
        # Configuración del enlace local con MySQL Workbench
        enlace = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin", 
            database="restaurante_db"
        )
        return enlace
    except mysql.connector.Error as error_conexion:
        print(f"-> Error: No se pudo conectar a MySQL")
        return None