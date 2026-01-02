from flask import Flask, request, jsonify
from crypto import Session
import os

def create_app():
    app = Flask(__name__)

    @app.route("/register", methods = ["POST"])
    def register():
        data = request.get_json()
        if not isinstance(data, dict) or "user" not in data:
            return jsonify({"error": "Missing 'user' field"})

        user = data["user"]
        token = session.generate_token(user, "Student")

        return jsonify({"token": token})

    @app.route("/login", methods = ["POST"])
    def login():
        data = request.get_json()
        if not isinstance(data, dict) or "token" not in data:
            return jsonify({"error": "Missing 'token' field"})

        token = data["token"]

        payload = session.verify_token(token)

        if not payload:
            return jsonify({"error": "Invalid signature"})

        if payload["role"] == "Professor":
            return jsonify({"message": f"Welcome TEL252 professor {payload['user']}! Here's your secret cookie: {os.urandom(32).hex()}"})

        return jsonify({"message": f"Welcome TEL252 student {payload['user']}!"})

    return app

if __name__ == "__main__":
    session = Session()
    app = create_app()
    app.run(host = "0.0.0.0", port = 5000, debug = True)
