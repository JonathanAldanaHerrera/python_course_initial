#yield

def conteo_to_limit(limit: int)->int:
    '''Contea desde cero hasta el limite'''
    print("Inicio de funcion tradicional")
    for i in range(limit):
        print("En la posicion", i) #preferible usar f-string
        return i
    print("Finaliza la funcion tradicional")

def conteo_gen(limit:int)->generator: 
    for i in range(limit):
        print("En la posicion",i)
        yield i
    print("Fin del generador")

conteo_to_limit(10)
#print(type(conteo_gen(10)))
#print(type(conteo_to_limit(10)))

for numero in conteo_gen(5):
    print("En generador",numero)