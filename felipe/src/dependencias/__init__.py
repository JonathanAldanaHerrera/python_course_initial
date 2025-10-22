'''
DI metodo set_repo
'''
#clase accion pedido
class RepositorioBD:
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

#clase implementacion logica negocio pedido
class ServicioPedidos:
    def set_repo(self,  repositorio: RepositorioBD):
        self.repositorio = repositorio

    def crear_pedido(self, pedido: str):
        print("step 1")
        self.repositorio.guardar(pedido)
        print("step 2")
        print("step 3")

#implementacion
repo= RepositorioBD()
service = ServicioPedidos()
service.set_repo(repo)

service.crear_pedido("unaBurguesa")


'''
DI por constructor

#clase accion pedido
class RepositorioBD:
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

#clase implementacion logica negocio pedido
class ServicioPedidos:
    def __init__(self, repositorio: RepositorioBD):
        self.repositorio = repositorio

    def crear_pedido(self, pedido: str):
        print("step 1")
        self.repositorio.guardar(pedido)
        print("step 2")
        print("step 3")

#implementacion
repo= RepositorioBD()
service = ServicioPedidos(repo)

service.crear_pedido("unaBurguesa")
'''