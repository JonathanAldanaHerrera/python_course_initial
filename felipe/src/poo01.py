class Producto:
    ''' Clase Producto. Propiedades del Producto. '''
    def __init__(self, nombre: str, precio: float):
        '''Constructor de clase'''
        self.nombre = nombre
        self.precio = precio

## Instancia de Producto
producto_uno = Producto("Producto XYZ", 3.2)

print(f"Producto 1: {producto_uno.nombre} costo actual: {producto_uno.precio} ")

class ProductoSetter:
    ''' Clase Producto. Propiedades del Producto. '''
    def __init__(self, nombre: str, precio: float):
        '''Constructor de clase'''
        self.nombre = nombre
        self.precio = precio
    @property    
    def precio(self)-> float :
        '''Getter. de precio'''
        return self._precio
    @precio.setter
    def precio(self, value: float):
        '''Setter'''
        if(value <=0):
            raise ValueError("El precio debe ser mayor o cero")
        self._precio = value

    def __str__(self)-> str:
        '''Metodo special que permite la conversiones  texto '''
        return f" --- El producto {self.nombre} tiene un costo de  {self.precio}"

producto_dos = ProductoSetter("Producto dos", 5.5)
print(producto_dos)
print(f"Producto 2: {producto_dos.nombre} costo actual: {producto_dos.precio} ")
# producto_dos.precio = 0
# print(f"Producto 2: {producto_dos.nombre} costo actual: {producto_dos.precio} ")