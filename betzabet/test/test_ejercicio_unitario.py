from src.ejercicio_unitarias import Cliente
from src.ejercicio_unitarias import HttpClient
from unittest.mock import Mock
from src.dependencias.di_02 import ServicioPedidos, RepositorioBD


def test_validar_email_sucess():
    #Arrange
    email_valido = "email@test.com"

    #Llamada
    cliente_test = Cliente("Jona", email_valido)

    #Assert
    assert cliente_test.validar_email() is True


def test_make_request_sucess(monkeypatch):
    #arrange
    id=20
    http_mock = Mock (status_code =200)
    http_mock.json.return_value = {'some' : 'data'}
    monkeypatch.setattr('requests.get', lambda url:http_mock )

    #act
    http_client = HttpClient('http://localhost:80/url/example.com')
    response = http_client.make_request(id)

    #assert
    assert response is not None
    
def test_validar_crear_pedido_sucess(monkeypatch):
    #arrange
    '''Dato de prueba'''
    pedido = "PedidoTest001" 
    repositorio_mock = Mock(spec=IRepositorio)
    #act
    servicio = ServicioPedidos(repositorio_mock)
    servicio.crear_pedido(pedido)

    #assert
    repo_mock.guardar.assert_called_once_with(pedido)