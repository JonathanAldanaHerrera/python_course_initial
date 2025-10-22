'''
    Inyeccion de dependencias por constructor
'''
# Clase que almacena el pedido
''' class RepositorioDB:
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

# Clase que implementa logica de negocio del pedido
class ServicePedidos:
    def __init__(self, repositorio: RepositorioDB):
        self.repositorio = repositorio

    def crear_pedido(self, pedido: str):
        print("notificacion por mensaje")
        print("impresion de orden")
        self.repositorio.guardar(pedido)
        print("notificacion de almacenado")

# Inyeccion de dependencias por constructor
repo = RepositorioDB()
service = ServicePedidos(repo)

service.crear_pedido("pasta") '''

'''
    Inyeccion de dependencias por setter
'''
# Clase que almacena el pedido
''' class RepositorioDB:
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

# Clase que implementa logica de negocio del pedido
class ServicePedidos:
    def set_repo(self, repositorio: RepositorioDB):
        #Inicializa la instancia del repositorio
        self.repositorio = repositorio

    def crear_pedido(self, pedido: str):
        print("notificacion por mensaje")
        print("impresion de orden")
        self.repositorio.guardar(pedido)
        print("notificacion de almacenado")

# Inyeccion de dependencias por constructor
repo = RepositorioDB()
service = ServicePedidos()

# llamada al setter
service.set_repo(repo)

# llamada al servicio
service.crear_pedido("Hamburguesa") '''

'''
    Interfaces como patrones
'''


from abc import ABC, abstractmethod

class IRepositorioDB(ABC):
    @abstractmethod
    def guardar(self, pedido):
        pass

class RepositorioDB(IRepositorioDB):
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

class ApiTercerosAdapter(IRepositorioDB):
    def guardar(self, pedido: str):
        print(f"guardado pero de forma distinta {pedido}")

class ServicePedido:
    def __init__(self, repositorio: IRepositorioDB):
        self.repositorio =  repositorio
    
    def crear_pedido(self, pedido: str):
        print("notificacion por mensaje")
        print("impresion de orden")
        self.repositorio.guardar(pedido)
        print("notificacion de almacenado")

#repoDB: IRepositorioDB = RepositorioDB()
#repoApi: IRepositorioDB = ApiTercerosAdapter()

#service = ServicePedido(repoDB)
#service = ServicePedido(repoDB)

#service.crear_pedido("tacos")


'''
    Inyeccion manual de dependencias
'''
class Container:
    def __init__(self):
        self._servicios = {}

    def register(self, nombre, creator):
        self._servicios[nombre] = creator

    def resolver(self, nombre):
        return self._servicios[nombre]()

container = Container()
container.register("repositorio", lambda: ApiTercerosAdapter())
container.register("service", lambda: ServicePedido(container.resolver("repositorio")))

service = container.resolver("service")

service.crear_pedido("pizza")



