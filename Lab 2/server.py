from flask import Flask, request, jsonify
import crypto
import os

def create_app():
    app = Flask(__name__)

    @app.route("/register", methods = ["POST"])
    def register():
        data = request.get_json()
        if not isinstance(data, dict) or "user" not in data:
            return jsonify({"error": "Missing 'user' field"})

        user = data["user"]
        token = cipher.encrypt(f"{user}&admin=false")
        return jsonify({"token": token})

    @app.route("/login", methods = ["POST"])
    def login():
        data = request.get_json()
        if not isinstance(data, dict) or "token" not in data:
            return jsonify({"error": "Missing 'token' field"})

        encrypted_token = data["token"]
        token = cipher.decrypt(encrypted_token)

        if token is None:
            return jsonify({"error": "Invalid 'token' field"})

        user, role = token.split("&")

        if "admin=true" in role:
            return jsonify({"message": f"Welcome TEL252 professor {user}! Here's your secret cookie: {os.urandom(32).hex()}"})

        return jsonify({"message": f"Welcome TEL252 student {user}!"})

    return app

if __name__ == "__main__":
    cipher = crypto.cipher(os.urandom(16))
    app = create_app()
    app.run(host = "0.0.0.0", port = 5000, debug = True)
