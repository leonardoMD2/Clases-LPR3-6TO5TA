from typing import Dict, List, Optional

# Mal uso
nombre = "Pepe"
nombre = 22

#Buen uso
nombre: str = "Jose"


""" 
def suma(num1, num2):
    return num1 + num2 

None | int
    
    """

def suma(num1: int, num2: int) -> Optional[int]:

    """hacer algo"""
    
""" suma(1,1)

frutas: List[str] = ["Manzana","Frutilla","Mandarina"]
estudiante: Dict[str, str, int] = {
    "nombre":"Pedro",
    "curso":"6to",
    "edad": 17
}
print(estudiante) """