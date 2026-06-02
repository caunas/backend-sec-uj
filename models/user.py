class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def __str__(self):
        print(f"""
        USER DATA
        =========
        USERNAME: {self.username}
        PASSWORD: hahaha, nice try.
        """)
