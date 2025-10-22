from dataclasses import dataclass

@dataclass
class PersonaDto:
    nombre: str
    edad: int
    categoria: str

persona_1 = PersonaDto('Yonas', 25, 'Develop')
print(persona_1)