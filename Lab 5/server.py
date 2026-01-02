from flask import Flask, request, jsonify
from crypto import Session
import os

def create_app():
    app = Flask(__name__)

    @app.route("/register", methods = ["POST"])
    def register():
        data = request.get_json()
        if not isinstance(data, dict) or "user" not in data or "role" not in data:
            return jsonify({"error": "Missing 'user' or 'role' field"})
        
        if data.get("role") == "Professor":
            return jsonify({"error": "Professor role is not allowed for registration"})
        
        user = data.get("user")
        role = data.get("role")

        token = session.generate_token(user, role)

        return jsonify({ "token": token })

    @app.route("/login", methods = ["POST"])
    def login():
        data = request.get_json()
        if not isinstance(data, dict) or "token" not in data:
            return jsonify({"error": "Missing 'token' field"})

        token = data.get("token")

        payload = session.verify_token(token)

        if payload == False:
            return jsonify({"error": "Invalid signature"})

        user = payload.get("user")
        role = payload.get("role")

        if role == "Professor":
            return jsonify({"message": f"Welcome TEL252 professor {user}! Here's your secret cookie: {os.urandom(32).hex()}"})

        return jsonify({"message": f"Welcome TEL252 {role} {user}!"})

    return app

if __name__ == "__main__":
    session = Session()
    app = create_app()
    app.run(host = "0.0.0.0", port = 5000, debug = True)
