from dataclasses import dataclass
class persona:
    def __init__(self, nombre)-> None:
        self.nombre = nombre

#Data class
@dataclass
class PersonaDto:
    nombre: str
    edad: int
    cat: str

persona = PersonaDto("Betzabet", 25, "Dev")

print(persona)
