from src.unitarias import Cliente

def test_validate_email_success():
    #Arrange
    email_valido = 'test@test.com'

    #Act    
    cliente_test = Cliente('Yonas', email_valido)

    #Assert
    assert cliente_test.validar_email() is True

def test_validate_email_error():
    #Arrange
    email_valido = 'testtest.com'

    #Act    
    cliente_test = Cliente('Yonas', email_valido)

    #Assert
    assert cliente_test.validar_email() is False