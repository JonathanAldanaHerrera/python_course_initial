#gen yield

def conteo_to_limite(limit: int):
    '''Conteo de cero al lmiite'''
    print("Inicia la funcion Tradicional")
    list = []
    for i in range(limit):
        print("En la posicion ", i) #otra forma f-string
        list.append(i)        
    print("Finaliza la funcion Tradicional")
    return list

def conteo_gen(limit: int):
    '''Conteo de cero a limite'''
    print("Inicio generador")
    for i in range(limit):
        print("En la posicion ", i) #otra forma f-string
        yield i
    print("Fin generador")

# conteo_to_limite(10)
# conteo_gen(10)

for numero in conteo_to_limite(5):
    print("Tradicional", numero)

for numero in conteo_gen(5):
    print("Generado", numero)
