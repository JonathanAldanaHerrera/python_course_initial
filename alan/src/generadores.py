# yield

def conteo_to_limit(limit: int)-> int :
  ''' Cuenta de 0 hasta el limite '''
  print("Starting process....")
  for i in range(limit):
    print(f"Position: {i}")
    return i
  print("End proccess....")
  
def conteo_generador(limit: int):
  ''' Cuenta hasta limit '''
  print("Inicio del generador")
  for i in range(limit):
    print(f"Position: {i}")
    yield i
  print("End proccess....")
    
# conteo_to_limit(10)
# print(conteo_generador(10))

# for num in conteo_generador(10):
#   print(num)

def show_fibonacci_sequence(limit: int):
  ini, prev = 0, 1
  for _ in range(limit):
    yield ini
    ini, prev = prev, ini + prev
    
for num in show_fibonacci_sequence(15):
  print(num)