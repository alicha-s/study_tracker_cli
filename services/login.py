import json

class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email

    def login(self):
        with open("users.json","w") as file:
            json.dump()
            