from textual.screen import Screen
from textual.widgets import Input, Button, Label

from auth import create_new_account


class RegisterScreen(Screen):

    def compose(self):
        yield Label("Criar conta")

        yield Input(
            placeholder="Usuário",
            id="username"
        )

        yield Input(
            placeholder="Senha",
            id="password",
            password = True
        )
        
        yield Input(
            placeholder="Confirmar senha",
            id="confirmPassword",
            password = True
        )

        yield Button(
            "Cadastrar",
            id="register"
        )

        yield Label("", id="message")

    def on_button_pressed(self, event):

        username = self.query_one("#username", Input).value
        password = self.query_one("#password", Input).value

        confirm_password = self.query_one(
            "#confirmPassword",
            Input
        ).value

        message = self.query_one("#message", Label)

        try:
            if password != confirm_password:
                raise ValueError("As senhas não coincidem.")
            
            result = create_new_account(username, password)

            message.update(result)

            # volta para a tela de login
            self.app.pop_screen()

        except ValueError as e:
            message.udate(str(e))