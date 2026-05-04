from flask import Blueprint, request, jsonify, session, abort
from db_utils import get_connection

feedback_bp = Blueprint('feedback', __name__)

@feedback_bp.route('/feedback', methods=['POST'])
def post_feedback():
    """
    Submit a review for a product.
    Expected JSON:
    {
        "product_id": <int>,
        "rating": 1‑5,
        "comment": "text"
    }
    """
    data = request.get_json(silent=True) or {}
    product_id = data.get('product_id')
    rating = data.get('rating')
    comment = data.get('comment', '')

    if not product_id or not rating:
        return jsonify({"error": "product_id and rating required"}), 400
    if not (1 <= int(rating) <= 5):
        return jsonify({"error": "rating must be between 1 and 5"}), 400

    username = session.get('user')
    if not username:
        return jsonify({"error": "User not logged in"}), 401

    conn = get_connection()
    cur = conn.cursor()

    # Resolve user id (create placeholder if needed)
    cur.execute("SELECT id FROM users WHERE username = %s", (username,))
    row = cur.fetchone()
    if row:
        user_id = row[0]
    else:
        cur.execute("INSERT INTO users (username) VALUES (%s)", (username,))
        user_id = cur.lastrowid

    # Insert feedback
    cur.execute(
        """
        INSERT INTO feedback (user_id, product_id, rating, comment)
        VALUES (%s, %s, %s, %s)
        """,
        (user_id, product_id, rating, comment),
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Feedback submitted"}), 201


@feedback_bp.route('/feedback/<int:product_id>', methods=['GET'])
def get_feedback(product_id):
    """
    Retrieve all feedback for a given product.
    Returns a list of {username, rating, comment, created_at}
    """
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        """
        SELECT u.username, f.rating, f.comment, f.created_at
        FROM feedback f
        JOIN users u ON f.user_id = u.id
        WHERE f.product_id = %s
        ORDER BY f.created_at DESC
        """,
        (product_id,),
    )
    feedback = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(feedback), 200