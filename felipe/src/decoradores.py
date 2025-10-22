import time

#print("Time", time.time())
#sum([i**2 for i in range(100000)])
#print("Time", time.time())


def decorator(func):
    def envoltura():
        print("Inicio")
        func()
        print("Fin")
    return envoltura
def tiempo_transcurrido(func):
    def wrappper_one():
        ini = time.time()
        print(ini)
        func()
        fin = time.time()
        print(fin)
    return wrappper_one

@decorator
@tiempo_transcurrido 
def saludo():
    #print("Inicio")
    print("Hola Mundo")
    time.sleep(1)
    #print("Fin")
saludo()
#funcion_decorada = decorator(saludo)
#funcion_decorada()