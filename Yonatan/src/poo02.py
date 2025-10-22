class Persona:
    def __init__(self, nombre: str):
        self.nombre = nombre

class Empleado(Persona):
    def __init__(self, nombre, puesto:str):
        super().__init__(nombre)
        self.puesto = puesto

    def __str__(self):
        return f"Empleado {self.nombre} con cargo {self.puesto}"

empleado_1 = Empleado('Yonas', 'Front')
print(empleado_1)