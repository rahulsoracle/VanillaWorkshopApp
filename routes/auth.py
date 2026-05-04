from flask import Blueprint, request, session, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Simple unauthenticated login.
    Expects JSON: {"username": "<name>"}
    Stores the username in the Flask session.
    """
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    if not username:
        return jsonify({"error": "Username required"}), 400

    session['user'] = username
    return jsonify({"message": f"Logged in as {username}"}), 200

@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return jsonify({"message": "Logged out"}), 200

@auth_bp.route('/whoami', methods=['GET'])
def whoami():
    user = session.get('user')
    if not user:
        return jsonify({"error": "Not logged in"}), 401
    return jsonify({"username": user}), 200