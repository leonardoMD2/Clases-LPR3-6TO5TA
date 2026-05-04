import sqlite3
from typing import Dict, List

def registrarAlumno(connection: sqlite3.Connection, estudiante:Dict) -> None:
    with connection:
        connection.execute("INSERT INTO estudiante (nombre, apellido) VALUES (?,?)", (estudiante.get("nombre"), estudiante.get("apellido")))
        print("Agregado jeje") 

def seleccionarAlumnos(connection: sqlite3.Connection):
    with connection:
        resultado = connection.execute("SELECT * FROM estudiante").fetchall()
        return [res for res in resultado]