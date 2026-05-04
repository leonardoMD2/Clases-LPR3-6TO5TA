import sqlite3

#COnexión a db
connection = sqlite3.connect('example.db')

#Cursor
cursor = connection.cursor()

#Crear tabla
cursor.execute("CREATE TABLE IF NOT EXISTS estudiante (id INTEGER PRIMARY KEY, nombre TEXT)")

#Confirmar el cambio
connection.commit()

#INsertar un solo valor
cursor.execute("INSERT INTO estudiante (nombre) VALUES (?)", ("Jose",))
connection.commit()

#INsertar multiples valores
valores = [("Juan",),("Algo",)]
cursor.executemany("INSERT INTO estudiante (nombre) VALUES (?)", valores )
connection.commit()

estudiantes = cursor.execute("SELECT * FROM estudiante").fetchall()

for estudiante in estudiantes:
    print(estudiante)