from textual.screen import Screen
from textual.widgets import Input, Button, Label

from auth import signin
from ui.register_screen import RegisterScreen


class LoginScreen(Screen):

    def compose(self):
        yield Label("Login")

        yield Input(
            placeholder="Usuário",
            id="username"
        )

        yield Input(
            placeholder="Senha",
            password=True,
            id="password"
        )

        yield Button(
            "Entrar",
            id="login"
        )

        yield Label("", id="message")

        yield Button(
            "Criar conta",
            id="go_register"
        )

    def handle_login(self):
        username = self.query_one("#username", Input).value
        password = self.query_one("#password", Input).value

        return signin(username, password)

    def on_button_pressed(self, event):

        message = self.query_one("#message", Label)

        if event.button.id == "go_register":
            self.app.push_screen(RegisterScreen())
            return

        if event.button.id == "login":

            try:
                result = self.handle_login()
                message.update(result)


            except ValueError as e:
                message.update(str(e))

            except Exception:
                message.update("Erro inesperado no login.")