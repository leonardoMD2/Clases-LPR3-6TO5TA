import sqlite3

def initDB() -> sqlite3.Connection:
    connection = sqlite3.connect("db.db")
    connection.row_factory = sqlite3.Row

    connection.execute("CREATE TABLE IF NOT EXISTS estudiante (id INTEGER PRIMARY KEY, nombre TEXT, apellido TEXT)")
    connection.commit()

    return connection

