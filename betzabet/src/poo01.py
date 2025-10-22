class producto:
    '''Clase producto. Propiedades de un producto'''
    def __init__(self, nombre: str, precio: float):
        '''Constructor de la clase'''
        self.nombre = nombre
        self.precio = precio
        

print("Hola")
producto_uno = producto("Pan Integral", 30.00)
print(f"Producto 1: {producto_uno.nombre}, Precio: {producto_uno.precio}")

#Property y setter
class ProductoSetter:
    '''Clase producto. Propiedades del producto'''
    def __init__(self, nombre: str, precio: float):
        '''Constructor de la clase'''
        self._nombre = nombre
        self._precio = precio
    
    @property
    def precio(self) -> float:
        '''Getter del precio. Nos permite acceder a la propiedad precio sin pasarle los paréntesis'''
        return self._precio
    
    @precio.setter
    def precio(self, value: float):
        '''Setter del precio. Nos permite modificar la propiedad precio'''
        if value < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = value
        
    def __str__(self) -> str:
        '''Método que devuelve una representación en cadena del objeto'''
        return f"El Producto: {self._nombre}, tiene un precio de: {self._precio}"
    


    
prducto_dos = ProductoSetter("Pan con linaza", 25.00)
print(producto_uno)
print(prducto_dos)  # Llama al método __str__
print(f"Producto 2: {prducto_dos._nombre}, Precio: {prducto_dos.precio}")
prducto_dos.precio = 28.00  # Modificando el precio usando el setter
print(f"Producto 2 modificado: {prducto_dos._nombre}, Precio: {prducto_dos.precio}")


  
