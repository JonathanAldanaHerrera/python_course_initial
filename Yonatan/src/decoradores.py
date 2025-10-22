import time

# print("Time", time.time())
# sum([i**2 for i in range(100000)])
# print("Time", time.time())

def decorador(func):
    def envoltura(*args):
        print("Inicio")
        func(*args)
        print("final")
    return envoltura

@decorador
def saludo(name: str):
    print(f"Hola {name}")

saludo('Yon')