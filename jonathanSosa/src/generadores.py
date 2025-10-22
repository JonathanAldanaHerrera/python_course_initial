#yield
def conteo_to_limit(limit: int):
    """Conteo desde 0 hasta el limite usando lista"""
    print("Inicio de función tradicional")
    lista = []  # Cambié el nombre de 'list' por 'lista'
    for i in range(limit):
        print(f"En la posición {i}")  # Usando f-string
        lista.append(i)
    print("Finaliza la función tradicional")
    return lista


def conteo_generador(limit: int):
    """Conteo desde 0 hasta el limite usando generador"""
    print("Inicio de función generador")
    for i in range(limit):
        print(f"En la posición {i}")  # Usando f-string
        yield i
    print("Finaliza la función generador")


# Usando la función tradicional
print("Usando la función tradicional:")
for numero in conteo_to_limit(5):
    print("En tradicional", numero)

# Usando la función generador
print("\nUsando la función generador:")
for numero in conteo_generador(5):
    print("En generador", numero)
