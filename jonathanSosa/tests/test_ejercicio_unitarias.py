from src.ejercicio_unitarias import Cliente, HttpClient
from unittest.mock import Mock

def test_validar_email_success():
    # Arranqge
    email_valido = "jonas@mail.com"
    #llamada
    cliente_test = Cliente("Jonas", email_valido)
    #assert
    assert cliente_test.validar_email() is True

def test_request(monkeypatch):
    # Arranqge
    id = 20
    http_mock = Mock(status_code = 200)
    http_mock.json.return_value = { 'some' : 'data' }
    monkeypatch.setattr('requests.get', lambda url: http_mock)

    #llamada
    http_client = HttpClient('http://localhost:80/url/example.com')
    response = http_client.make_request(id)

    #assert
    assert response is not None


