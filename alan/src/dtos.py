from dataclasses import dataclass
@dataclass
class Persona:
    nombre: str
    
@dataclass
class PersonaDto(Persona):
  nombre: str
  edad: int
  cateoria: str
  
person = PersonaDto("Alan", 25, "Dev Jr")
print(person)