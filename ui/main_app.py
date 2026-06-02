from textual.app import App

from ui.login_screen import LoginScreen


class AuthApp(App):

    def on_mount(self):
        self.push_screen(LoginScreen())