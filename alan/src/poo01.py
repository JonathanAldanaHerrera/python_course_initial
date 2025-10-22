class Product:
  ''' Product class '''
  def __init__(self, name, price):
    ''' Class construct '''
    self.name = name
    self.price = price

product = Product('some', 100)
print(product.price)

class ProductSetter:
  ''' Product class setter'''
  def __init__(self, name, price):
    ''' Class construct '''
    self.name = name
    self.price = price
    
  @property
  def price(self):
    ''' Getter example '''
    return self._price
  
  @price.setter
  def price(self, value: float):
    ''' Nos permite modificar el valor de la propiedad precio, y aplicar validaciones  '''
    if value <= 0:
      raise ValueError("El precio debe ser mayor a cero")
    self._price = value
  
  def __str__(self):
    ''' Sobreescribe el metodo str cuando se convierte a una cadena de texto '''
    return f'El producto: {self.name} tiene un costo de: ${self.price}'

producto_dos = ProductSetter('some data', 90.87)
print(producto_dos)

producto_dos.price = -90

    