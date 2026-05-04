class Estudiante:
    curso = "6to 5ta" #Atributo de clase

    def __init__(self, nombre: str, apellido: str, saldo: int): #Constructor
        self.nombre = nombre #Atributos de instancia
        self.apellido = apellido #Atributos de instancia
        self.saldo = saldo
    
    def saludar(self):#Método
        print(f"Hola soy {self.nombre} y voy a {self.curso}")

    def comprarAlgo(self, costo: int):
        self.saldo -= costo # saldo = saldo - costo
        print(f"{self.nombre} -- Compraste por {costo} - te quedan {self.saldo}")

#25% -> plazo fijo anual

pedro = Estudiante("Pedro", "Perez", 1000)
jose = Estudiante("Jose", "Juarez", 100)
pedro.comprarAlgo(900)
jose.comprarAlgo(90)

