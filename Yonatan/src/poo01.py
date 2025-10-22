class Producto:
    '''
    Clase de un producto
    '''

    def __init__(self, nombre: str, precio: float):
        '''
        Constructor
        '''
        self.nombre = nombre
        self.precio = precio


producto_1 = Producto('mac', 300)
print(producto_1.nombre, producto_1.precio)

#Properties y setter
class ProductoSetter:
    '''
    Clase de un producto
    '''

    def __init__(self, nombre: str, precio: float):
        '''
        Constructor
        '''
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        '''
        Getter. Nos permite acceder a la propiedad de precio sin pasarle parentecis
        '''
        return self._precio
    
    @precio.setter
    def precio(self, valor: float): 
        '''
        Setter. Nos permite darle un valor a la propiedad de precio
        '''
        if valor <= 0:
            raise ValueError('Precio incorrecto.')
        self._precio = valor

    def __str__(self) -> str:
        '''
        Metodo especial que permite el llamado para convertir a una cadena de texto
        '''
        return f"El producto {self.nombre} tiene un costo de {self.precio}"

producto_2 = ProductoSetter('mac pro', 300.5)
producto_2.precio = 50
print(producto_2)
