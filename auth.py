from models.user import User

users = []

def create_new_account(username, password):
    # usuário e senha não podem ser vazios;
    
    if not username or not password:
        raise ValueError("Um ou mais campos vazios.")

    # senha deve possuir pelo menos 4 caracteres;

    if len(password) < 4:
        raise ValueError("Senha deve ter ao menos 4 caracteres.")

    user = User(username, password)

    if user in users:
        raise Exception("Usuário já cadastrado.")

    users.append(user)

    return "Usuário cadastrado, logue com seu e-mail e senha."


def signin(username, password):
    # usuário e senha não podem ser vazios;

    if not username or not password:
        raise ValueError("Preencha todos os campos.")

    # login deve validar usuário e senha.

    payload = User(username, password)

    if payload in users:
        return f"Bem-vindo {payload.username}"
    else:
        raise ValueError("Credenciais inválidas.")


