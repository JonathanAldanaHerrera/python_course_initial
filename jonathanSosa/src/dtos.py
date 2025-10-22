from dataclasses import dataclass

class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

# dataclass
@dataclass
class PersonaDTO:
    nombre: str
    edad: int
    cat: str

person = PersonaDTO("Jonathan", 36, "Dev")

print(person)