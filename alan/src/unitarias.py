import requests 

class Cliente:
  def __init__(self, nombre: str, correo: str):
    self.nombre = nombre
    self.correo = correo
  
  @property
  def validar_mail(self):
    return "@" in self.correo and "." in self.correo

cliente = Cliente("Alan", "some")

class HttpClient:
  def __init__(self, url):
    self.url = url
    
  def make_request(self, id):
    response = requests.get(f"{self.url}/{id}")
    return response.json()

# print(cliente.validar_mail)

http = HttpClient("https://rickandmortyapi.com/api/character")

print(http.make_request(10))