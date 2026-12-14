from flask import Blueprint, request, jsonify, redirect
from app.database import db
from app.models import URL
from app.utils import generate_short_code

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return {"message": "URL Shortener API is running!"}


@main.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json()

    if not data or not data.get("url"):
        return jsonify({"error": "URL is required"}), 400

    original_url = data["url"]

    if not original_url.startswith(("http://", "https://")):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()

    new_url = URL(short_code=short_code, original_url=original_url)
    db.session.add(new_url)
    db.session.commit()

    return jsonify({
        "original_url": original_url,
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@main.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    url = URL.query.filter_by(short_code=short_code).first()

    if url is None:
        return jsonify({"error": "Short code not found"}), 404

    return redirect(url.original_url)