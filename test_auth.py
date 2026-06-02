import pytest

from auth import create_new_account, signin, users

@pytest.fixture(autouse=True)
def clear_users():
    users.clear()
    yield
    users.clear()

def test_cadastro_valido():
    create_new_account("cauan", "123456")

    assert len(users) == 1
    assert users[0].username == "cauan"

def test_senha_curta():
    with pytest.raises(ValueError):
        create_new_account("cauan", "123")

def test_login_valido():
    create_new_account("cauan", "123456")

    result = signin("cauan", "123456")

    assert "Bem-vindo" in result

def test_login_invalido():
    create_new_account("cauan", "123456")

    with pytest.raises(ValueError):
        signin("cauan", "isnotapassword")

def test_check_duplicate_user():
    create_new_account("cauan", "123456")

    with pytest.raises(Exception):
        create_new_account("cauan", "123456")