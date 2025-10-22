class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Empleado(Persona):
    def __init__(self, nombre, puesto):
        super().__init__(nombre)
        self.puesto = puesto
    
    def __str__(self):
        return f"empleado {self.nombre} "

empleado = Empleado("Jonathan", "Dev")
print(empleado)
