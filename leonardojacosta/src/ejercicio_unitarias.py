import requests 
class Cliente:
    def __init__(self, nombre: str, correo: str):
        self.nombre = nombre
        self.correo = correo
    
    def validar_email(self) ->bool:
        return "@" in self.correo and "." in self.correo
        
    
client = Cliente("Leon", "correo@.io")
print(client.validar_email())


class Producto:
    def __init__(self, precio: float):
        self.precio = precio

    def aplicardescuento(self, porcentaje:float):
        """Aplica un descuento al precio del producto"""
        descuento = self.precio *(porcentaje/100)
        return self.precio - descuento
    
class HttpClient:
    def __init__(self,url):
        self.url = url

    def make_request (self, id):
        response = requests.get(f"{self.url}/{id}")
        return response.json()
    
http = HttpClient("https://rickandmortyapi.com/api/character")
print(http.make_request(10))
            
    