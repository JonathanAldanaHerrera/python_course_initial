class Persona:
    def __init__(self,nombre):
        self.nombre = nombre
class Empleado(Persona):
    def __init__(self,nombre, puesto):
        super().__init__(nombre)
        self.puesto = puesto

    def __str__(self)-> str:
        return f"Empleado {self.nombre}"

empleado = Empleado("Filip","Consultant")
print(empleado)
