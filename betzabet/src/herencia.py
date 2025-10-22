class persona:
    def __init__(self, nombre)-> None:
        self.nombre = nombre

class Empleado(persona):
    def __init__(self, nombre, puesto)-> None:
        super().__init__(nombre)
        self.puesto = puesto

    def __str__(self)-> str:
        return f"Empleado: {self.nombre}"
  
empleado = Empleado("Betzabet", "Desarrolladora")
print(empleado)