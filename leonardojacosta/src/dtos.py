from dataclasses import dataclass
class Persona:
    def __init__(self,nombre):
        self.nombre = nombre

#dataclass
@dataclass
class PersonaDto:
    nombre: str
    edad: int
    cat: str

persona = PersonaDto("Leo",24,"DevJr")

    
print(persona)