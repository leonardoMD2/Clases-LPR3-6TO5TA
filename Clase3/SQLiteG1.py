#1. IMportar SQLITE3
import sqlite3

#2. Crear la conexión
#Si la db existe; se conecta, sino la crea
connection = sqlite3.connect("estudiantes.db")

#3. crear el cursor
cursor = connection.cursor()

#4. Crear la tabla
cursor.execute("CREATE TABLE IF NOT EXISTS estudiantes (id INTEGER PRIMARY KEY, nombre TEXT, apellido TEXT)")
connection.commit()

#5. Insertar datos
""" cursor.execute("INSERT INTO estudiantes (nombre, apellido) VALUES (?,?)",("PEPE","PEREZ"))
connection.commit() """

#6. Leer datos
resultado = cursor.execute("SELECT * FROM estudiantes").fetchall()
for estudiante in resultado:
    print(estudiante)