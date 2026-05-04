""" class Estudiante:

    curso = "6to 5ta"

    def __init__(self, nombre: str, edad: int):
        self.nombreAtributo = nombre
        self.edad = edad
    
    def presentarse(self):
        print(f"Hola soy {self.nombreAtributo} y voy a {self.curso}")



Segundo = Estudiante("Segundo", 11)
Tercero = Estudiante("Tercero",22)
Cuarto = Estudiante("Cuarto",33)


Segundo.presentarse()
Tercero.presentarse()
Cuarto.presentarse() """

class Mouse:
    def __init__(self, marca: str, precio: float):
        self.marca = marca
        self.precio = precio
        self.sensi = 0

    def info(self) -> str:
        return f"El mouse es {self.marca} y cuesta ${self.precio}"
    
    def sensibilidad(self, nuevaSensibilidad):
        self.sensi = nuevaSensibilidad
        return f"La nueva sensibilidad es: {nuevaSensibilidad}"
    
logitech = Mouse("logitech", 12500.15)
resultado = logitech.info()
res = logitech.sensibilidad(5)
print(resultado, res)

