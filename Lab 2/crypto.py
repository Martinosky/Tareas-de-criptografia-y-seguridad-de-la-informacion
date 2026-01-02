from Crypto.Util.Padding import pad, unpad
from Crypto.Cipher import AES
import os

class cipher:
    def __init__(self, key):
        self.key = key

    def encrypt(self, data):
        iv = os.urandom(16)
        cipher_object = AES.new(self.key, AES.MODE_CBC, iv)
        encrypted = cipher_object.encrypt(pad(data.encode(), 16))
        return (iv + encrypted).hex()

    def decrypt(self, data):
        try:
            data = bytes.fromhex(data)
        except ValueError:
            return None

        if len(data) % 16 != 0:
            return None

        iv, encrypted = data[:16], data[16:]

        cipher_object = AES.new(self.key, AES.MODE_CBC, iv)
        decrypted = unpad(cipher_object.decrypt(encrypted), 16)
        return decrypted.decode(errors = "ignore")