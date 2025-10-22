from src.unitarias import Cliente, HttpClient
from unittest.mock import Mock
from src.dependencias.di_01 import IRepositorioDB, ServicePedido

def test_validar_mail():
  # arrange
  mail = "some@example.com"
  
  # act
  cliente_test = Cliente("Test", mail)
  
  # assert
  assert cliente_test.validar_mail is True
  
def test_make_request_success(monkeypatch):
  # arrange
  id = 20
  http_mock = Mock(status_code = 200)
  http_mock.json.return_value = { 'some' : 'data' }
  monkeypatch.setattr('requests.get', lambda url:http_mock)
  
  # act
  http_client = HttpClient('http://localhost:80/url/example.com')
  response = http_client.make_request(id)
  
  # assert
  assert response is not None
  
def test_crear_pedido_success(monkeypatch):
  # arrange
  pedido = "Panucho"
  response = f"Pedido {pedido} almacenado exitosamente"
  repo_mock = Mock(IRepositorioDB)
  # repo_mock.guardar.r
  
  # act
  service = ServicePedido(repo_mock)
  service.crear_pedido(pedido)
  
  # assert
  assert repo_mock.guardar.called is True