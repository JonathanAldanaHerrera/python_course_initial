
class Cliente:
    def __init__(self, nombre: str , correo: str):
        self.nombre = nombre
        self.correo = correo

    def validar_email(self)->bool:
        ''''''
        return "@" in self.correo and "." in self.correo
    
class DiscountProduct():
    def __init__(self, precio: float):
        self.precio = precio
    def calculadescuentos(self, porcentaje: float)->float:
        '''calculo descuentos'''
        return self.precio - (self.precio * (porcentaje / 100 ))
import requests 
class HttpClient:
    def __init__(self,url: str):
        self.url = url
    def do_request(self,id: int):
        response = requests.get(f"{self.url}/{id}")
        return response.json()

client = Cliente("cliente","correo@correo.de")
print(client.validar_email())

