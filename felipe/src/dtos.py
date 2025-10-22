from dataclasses import dataclass

@dataclass
class Persona:
    nombre:str
##dataclase

@dataclass
class PersonaDto(Persona):
    edad:int
    cat: str

person = PersonaDto("jon",25,"Dev")
print(person)