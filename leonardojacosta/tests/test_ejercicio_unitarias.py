from src.ejercicio_unitarias import Cliente,HttpClient,Producto

def test_validar_email_succes():
    #Arrange
    email_valido="email@test.com"
    #Llamada
    cliente_test = Cliente("Leo","email@test.com")
    #Assert
    assert cliente_test.validar_email() is True


def test_validar_aplicacion_descuento_correcta():
    #Arrange
    precio=100
    porcentaje_descuento=10
    #Act
    producto_test = Producto(precio)
    #Assert
    assert producto_test.aplicar_descuento(porcentaje_descuento)==90

def test_make_request_success(monkeypatch):
    #arrange
    id = 20
    #hacer objeto mok
    http_mock = Mock(status_code = 200)
    http_mock.json.return_value = {'some':'data'}
    monkeypatch.setattr("requests.get",lambda url: http_mock)

    #act
    http_client = HttpClient('http://localhost:80/url/example.com')
    response = http_client.make_request(id)

    #assert
    assert response is not None