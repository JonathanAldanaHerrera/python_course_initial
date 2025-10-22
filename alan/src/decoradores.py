def decorador(func: function):
  def envoltura():
    print('first')
    func()
    print('end')
  return envoltura
    
# Primera forma de llamar
@decorador # se puede sin la declarativa @
def saludo():
  print('hello')

decorador(saludo)()
saludo()