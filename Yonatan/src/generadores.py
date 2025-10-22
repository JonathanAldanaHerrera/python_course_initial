# Yield

def conteo_to_limit(limit:int):
    '''
    Contea desde 0 hasta el limite
    '''

    print("Iniciando...")
    for i in range(0,limit):
        print(f"Posicion: {i}")
        return i

    print("finalizando")

conteo_to_limit(3)

def conteo_generador(limit:int):
    '''
    Contea desde 0 hasta el limite
    '''

    print("Inicio del generador")
    for i in range(0,limit):
        print(f"Posicion: {i}")
        yield i
    
    print("finalizando")

for num in conteo_generador(3):
    print(num)