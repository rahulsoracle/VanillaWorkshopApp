#!/usr/bin/env python3
"""
Main entry point for the E‑commerce Flask application.
"""

import os
from flask import Flask, session, redirect, url_for, request, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env (project root)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.secret_key = os.urandom(24)  # Simple secret for session signing

    # Enable CORS for all routes (frontend may be served from same origin)
    CORS(app)

    # Register blueprints
    from routes.auth import auth_bp
    from routes.products import products_bp
    from routes.orders import orders_bp
    from routes.feedback import feedback_bp

    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(products_bp, url_prefix="/api")
    app.register_blueprint(orders_bp, url_prefix="/api")
    app.register_blueprint(feedback_bp, url_prefix="/api")

    # ------------------------------------------------------------------
    # UI Routes (render HTML pages)
    # ------------------------------------------------------------------
    @app.route("/")
    def home_page():
        return render_template("home.html")

    @app.route("/login")
    def login_page():
        return render_template("login.html")

    @app.route("/product/<int:product_id>")
    def product_detail_page(product_id):
        return render_template("product_detail.html", product_id=product_id)

    @app.route("/orders")
    def orders_page():
        return render_template("orders.html")

    @app.route("/feedback")
    def feedback_page():
        return render_template("feedback.html")

    # Simple error handlers
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Internal server error"}), 500

    return app


if __name__ == "__main__":
    # Run the app on localhost:5000
    flask_app = create_app()
    flask_app.run(host="0.0.0.0", port=5000, debug=True)