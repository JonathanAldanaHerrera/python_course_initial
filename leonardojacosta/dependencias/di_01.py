"""Inyeccion de dependencias por constructor"""
#Clase que almacena el pedido
class RepositorioBD:
    def guardar(self,pedido:str):
        print(f"Pedido {pedido} almacenado exitodamente")

#Clase que implementa logica de negocio del pedido 
class ServicePedidos:
    def __init__(self,repositorio: RepositorioBD):
        self.repositorio= repositorio

    def crear_pedido(self,pedido:str):
        print("Notificacion por mensaje")
        print("Impresion de orden")
        self.repositorio.guardar(pedido)
        print("Notificacion de almacenado")

#inyeccion de dependencias por constructor
repo=RepositorioBD()
service = ServicePedidos(repo)

#Llamado a servicio
service.crear_pedido("Hamburguesita")



# """Setter Inyection"""
# #Clase que almacena el pedido
# class RepositorioBD:
#     def guardar(self,pedido:str):
#         print(f"Pedido {pedido} almacenado exitodamente")

# #Clase que implementa logica de negocio del pedido 
# class ServicePedidos:
#     def set_repo(self, repositorio: RepositorioBD):
#         '''Inicializa la instancia del repositorio'''
#         self.repositorio = repositorio


#     def crear_pedido(self,pedido:str):
#         print("Notificacion por mensaje")
#         print("Impresion de orden")
#         self.repositorio.guardar(pedido)
#         print("Notificacion de almacenado")

# #inyeccion de dependencias por constructor
# repo=RepositorioBD()
# service = ServicePedidos()

# #Llamada al setter
# service.set_repo(repo)

# #Llamado a servicio
# service.crear_pedido("Hamburguesita")



"""Interfaces como patrones"""
# from abc import ABC, abstractmethod

# class IRepositorioDB(ABC):
#     @abstractmethod
#     def guardar(self, pedido:str):
#         pass

# class RepositorioDB(IRepositorioDB):
#     def guardar(self, pedido):
#         print(f"Pedido {pedido} almacenado exitosamente")

# class ServicePedido:
#     def __init__(self,repositorio: IRepositorioDB):
#         self.repo = repositorio

#     def crear_pedido(self,pedido:str):
#         print("Notificacion por mensaje")
#         print("Impresion de orden")
#         self.repo.guardar(pedido)
#         print("Notificacion de almacenado")
        
# repoDB:IRepositorioDB = RepositorioDB()        
# service = ServicePedido(repositorio=repoDB)
# service.crear_pedido("Tacos")


"""Composicion/Inyeccion manual de dependencias """ #Lo importante es saber cuando usar que patron (tupla) [lista] {diccionario}
# class Container: 
#     def __init__(self):
#         self._servicios = {}
    
#     def register(self, nombre, creator):
#         self._servicios[nombre]= creator

#     def resolver(self,nombre):
#         return self._servicios[nombre]()

# container = Container()
# container.register("repositorio",lambda: RepositorioDB())
# container.register("service",lambda : ServicePedido(container.resolver("repositorio")))

# service= container.resolver("service")
# service.crear_pedido("Taquitos")