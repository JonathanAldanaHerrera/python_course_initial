#definir clase se usa la primera en mayuscula
class Producto: 
    '''Clase producto. Propiedades de un producto'''
    def __init__(self, nombre:str, precio:float):
        '''Constructor de clase No hay modificadores'''
        self.nombre = nombre
        self.precio = precio

producto_uno = Producto("Refresco",25.0)
print (f"Producto 1: {producto_uno.nombre} cuesta: {producto_uno.precio}")


#Property y Setter (modificadores de acceso)
class ProductoSetter: 
    '''Clase producto. Propiedades de un producto'''
    def __init__(self, nombre:str, precio:float):
        '''Constructor de clase No hay modificadores'''
        self.nombre = nombre
        self.precio = precio

#property permite proteger la funcion (tratarla como propiedad)
    @property 
    def precio(self)->float:
        '''Especie de Getter. Permite acceder a la propiedad sin pasarle los parentesis'''
        return self._precio
    
    @precio.setter
    def precio(self,value:float):
        '''La notacion permite modificar el valor de la propiedad precio y aplicar validacion si se necesita'''
        if value <= 0: 
            raise ValueError("El precio debe ser mayor a cero")
        self._precio = value
    
    def __str__(self) -> str:
        #Metodos magicos o especiales (Como un to string) permite el llamado para convertir a cadena de texto
        return f"El producto {self.nombre} tiene un costo de {self.precio}"


producto_dos = ProductoSetter("Pan de caja", 32.0)
print(producto_dos)
print(f"Producto 2: {producto_dos.nombre} cuesta: {producto_dos.precio}")

producto_dos.precio = 80
print(f"Producto 2: {producto_dos.nombre} cuesta: {producto_dos.precio}")

#Cual fue el cambio de tratarla como una propiedad?

