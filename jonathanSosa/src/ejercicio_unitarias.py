import requests

class Cliente:
    def __init__(self, nombre: str, correo: str):
        self.nombre = nombre
        self.correo = correo

    def validar_email(self) -> bool:
        '''valida la estructura del correo'''
        return "@" in self.correo and "." in self.correo

class HttpClient:
    def __init__(self,url):
        self.url = url

    def make_request(self, id):
        response = requests.get(f"{self.url}/{id}")
        return response.json()


http = HttpClient("https://rickandmortyapi.com/api/character")
print(http.make_request(10))

cliente = Cliente("Jonathan", "jonathan@correo.com")

print(cliente.validar_email())