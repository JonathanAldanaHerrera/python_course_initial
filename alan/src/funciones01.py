def saludar(nombre: str) -> str: # Es para documentación la firma del str
  ''' Funcion devuelve un saludo '''
  return f"hola {nombre}"

print(saludar('Alan'))

# Funcion con argumento por default
def saludo_generico(name = "user"):
  return f"hola {name}"

print(saludo_generico())

# Funcion con argumento kwargs


# Lambdas
def suma(num1: int, num2: int) -> int:
  ''' Suma de dos numeros '''
  return num1 + num2

suma_lambda = lambda a, b : a + b
print(suma(2, 3))
print(suma_lambda(2, 3))

# Map y Filter
## Map
nums_list = [1, 2, 3, 4, 5]
cuadrados = map(lambda num: num **2, nums_list)
print(list(cuadrados))

## Filter
pares = list(filter(lambda n: n % 2 == 0, nums_list))
print(pares)
