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

    def __eq__(self, other):
        return(
                self.username == other.username,
                self.password == other.password
                )
