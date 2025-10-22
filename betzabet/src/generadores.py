# yield
def conteo_to_limit(limit: int):
    '''Conteo desde 0 hasta el limite'''
    print("Inicio de función tradicional")
    for i in range(limit):
        print("En la posición:", i)
    print("Fin de función tradicional")
    return i  

conteo_to_limit(10)

def generador_conteo_to_limit(limit: int):
    '''Generador que cuenta hasta el limite'''
    print("Inicio de generador")
    for i in range(limit):
        print("En la posición del generador:", i)
        yield i
    print("Fin de generador")

for numero in generador_conteo_to_limit(10):
    print("En generador", numero)   