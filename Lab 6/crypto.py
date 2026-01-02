from Crypto.Util.number import getPrime

from ecdsa import SigningKey, NIST256p
from ecdsa.util import sigencode_string, sigdecode_string

from secrets import randbelow
import base64
import json

class RNG:
    def __init__(self):
        self.p     = getPrime(256)
        self.state = randbelow(self.p)

    def next(self):
        self.state = pow(self.state, self.p, self.p)
        return self.state

class Session:
    def __init__(self):
        self.sk = SigningKey.generate(curve = NIST256p)
        self.vk = self.sk.verifying_key

        self.rng = RNG()

    def sign(self, data):
        return self.sk.sign(data, k = self.rng.next(), sigencode = sigencode_string)

    def verify(self, data, signature):
        return self.vk.verify(signature, data, sigdecode = sigdecode_string)

    def encode(self, data):
        return base64.urlsafe_b64encode(data).decode("utf-8").rstrip("=")

    def decode(self, data):
        return base64.urlsafe_b64decode(data + "=" * (len(data) % 4))

    def generate_token(self, user, role):
        header  = json.dumps({ "alg": "ES256", "typ": "JWT" }).encode("utf-8")
        payload = json.dumps({ "user": user,   "role": role }).encode("utf-8")

        signature = self.sign(header + b"." + payload)

        return f"{self.encode(header)}.{self.encode(payload)}.{self.encode(signature)}"

    def verify_token(self, token):
        header, payload, signature = [ self.decode(param) for param in token.split(".") ]

        if not self.verify(header + b"." + payload, signature):
            return False

        return json.loads(payload.decode("utf-8"))
        
        
        