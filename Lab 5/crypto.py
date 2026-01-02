from hashlib import sha256
import os

class Session:
    def __init__(self):
        self.key = os.urandom(32)

    def sign(self, data):
        return sha256(self.key + data.encode()).hexdigest()

    def verify(self, data, signature):
        return self.sign(data) == signature

    def generate_token(self, user, role):
        return f"{user}.{role}.{self.sign(user + role)}"

    def verify_token(self, token):
        user, role, signature = token.split(".")

        if self.verify(user + role, signature):
            return {"user": user, "role": role }
        
        return False
        