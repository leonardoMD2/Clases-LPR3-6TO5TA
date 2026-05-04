from db.configDB import initDB
from db.CRUD import registrarAlumno, seleccionarAlumnos

connection = initDB()
registrarAlumno(connection, {"nombre":"pepe", "apellido":"perez"})


for item in seleccionarAlumnos(connection):
    print(item["nombre"] )
