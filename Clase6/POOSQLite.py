import sqlite3

class Biblioteca:
    def __init__(self):
        self.conexion = sqlite3.connect("biblioteca.db")
        self.cursor = self.conexion.cursor()
        self.iniciarTabla()

    def iniciarTabla(self):
        self.cursor.execute("CREATE TABLE IF NOT EXISTS libros (id INTEGER PRIMARY KEY, nombre TEXT, autor TEXT)")
        self.conexion.commit()

    def agregar_libro(self, nombreLibro:str, autorLibro:str):
        self.cursor.execute("INSERT INTO libros (nombre, autor) VALUES (?,?)",(nombreLibro, autorLibro))
        self.conexion.commit()

    def borrar_libro(self, idLibro: int):
        self.cursor.execute("DELETE FROM libros WHERE id = ?",(idLibro, ))
        self.conexion.commit()

    def modificar_libro(self, nombreLibro:str, autorLibro:str, idLibro: int):
        self.cursor.execute("UPDATE libros SET nombre = ?, autor = ? WHERE id = ?",(nombreLibro, autorLibro, idLibro))
        self.conexion.commit()

    def mostrar_libros(self):
        libros = self.cursor.execute("SELECT * FROM libros").fetchall()
        for libro in libros:
            print(libro)


escuelaTecnica = Biblioteca()
#escuelaTecnica.agregar_libro("Game of Thrones", "George RR Martin")
escuelaTecnica.mostrar_libros()
print("-----------------")
escuelaTecnica.modificar_libro("It","Stephen King", 1)
escuelaTecnica.mostrar_libros()
