class Producto:
    ''' Clase Producto. Propiedades de un producto, '''
    
    def __init__(self, nombre: str, precio: float):
        ''' Constructor de clase'''
        self.nombre = nombre
        self.precio = precio

# instancias objeto
producto_uno = Producto("Pan", 45.5)

print(f"Producto 1: {producto_uno.nombre} costo de {producto_uno.precio}")

# Property y setter
class ProductoSetter:
    ''' Clase Producto. Propiedades de un producto, '''
    
    def __init__(self, nombre: str, precio: float):
        ''' Constructor de clase'''
        self.nombre = nombre
        self.precio = precio
    
    @property
    def precio(self) -> float:
        ''' Getter.  nos permite acceder a la propiedad de .precio pero sin pasarle los parentesis'''
        return self._precio

    @precio.setter
    def precio(self, value: float):
        '''Nos permite modificar el valor de la propiedad y aplicar validaciones'''
        if value <= 0:
            raise ValueError("el precio debe ser mayor a cero")
        self._precio = value

    def __str__(self) -> str:
        '''Metodo especial que nos permite  el llamado para convertir a cadena de texto'''
        return f"-----el producto {self.nombre} tiene un costro de {self.precio}"

producto_dos = ProductoSetter("Pan blanco", 40.0)

print(producto_dos)

print(f"Producto 2: {producto_dos.nombre} costo de {producto_dos.precio}")

producto_dos.precio = 89

print(f"Producto 2: {producto_dos.nombre} costo de {producto_dos.precio}")


