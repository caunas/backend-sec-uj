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

    def on_button_pressed(self, event):
        if event.button.id == "go_register":
            self.app.push_screen(RegisterScreen())
            return
        
        if event.button.id == "login":

            username = self.query_one("#username")
            password = self.query_one("#password")

            user = signin(username, password)

            message = self.query_one("#message")

            try:
                result = signin(username, password)
                message.update(result)

                # poderia ir para a home

            except ValueError as e:
                message.update(str(e))
