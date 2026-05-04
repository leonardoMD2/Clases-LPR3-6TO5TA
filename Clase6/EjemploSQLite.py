import sqlite3


class Producto:
    total_creados = 0  # atributo de clase

    def __init__(self, nombre, precio):
        self.nombre = nombre      # atributo de instancia
        self.precio = precio      # atributo de instancia
        Producto.total_creados += 1

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"


class Tienda:
    def __init__(self, archivo="tienda.db"):
        self.conexion = sqlite3.connect(archivo)
        self.cursor = self.conexion.cursor()
        self._crear_tabla()

    def _crear_tabla(self):
        self.cursor.execute(
            "CREATE TABLE IF NOT EXISTS productos (nombre TEXT PRIMARY KEY, precio REAL)"
        )
        self.conexion.commit()

    def agregar(self, producto):
        try:
            self.cursor.execute(
                "INSERT INTO productos VALUES (?, ?)",
                (producto.nombre, producto.precio)
            )
            self.conexion.commit()
        except sqlite3.IntegrityError:
            print(f"El producto '{producto.nombre}' ya existe.")

    def listar(self):
        self.cursor.execute("SELECT nombre, precio FROM productos")
        filas = self.cursor.fetchall()
        productos = []
        for nombre, precio in filas:
            productos.append(Producto(nombre, precio))
        return productos

    def cerrar(self):
        self.conexion.close()


# Uso
tienda = Tienda()

tienda.agregar(Producto("Teclado", 50.0))
tienda.agregar(Producto("Mouse", 30.0))
tienda.agregar(Producto("Teclado", 55.0))  # generar error por duplicado

print("Productos en la base de datos:")
for p in tienda.listar():
    print(p)

print(f"Total de instancias creadas: {Producto.total_creados}")

tienda.cerrar()