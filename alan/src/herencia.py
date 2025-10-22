class Persona:
  def __init__(self, nombre):
    self.nombre = nombre
    
class Empleado(Persona):
  def __init__(self, nombre, puesto):
    super().__init__(nombre)
    self.puesto = puesto
    
  def __str__(self):
    return f"{self.nombre} - {self.puesto}"
    
empleado = Empleado("ALAN", "DEV JR")

print(empleado)