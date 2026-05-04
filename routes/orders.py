from flask import Blueprint, jsonify, session, abort
from db_utils import get_connection

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/orders', methods=['GET'])
def get_orders():
    """
    Returns a list of orders for the currently logged‑in user.
    Each order includes its items, total price, status and timestamps.
    """
    username = session.get('user')
    if not username:
        return jsonify({"error": "User not logged in"}), 401

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    # Resolve user id
    cur.execute("SELECT id FROM users WHERE username = %s", (username,))
    user = cur.fetchone()
    if not user:
        cur.close()
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user['id']

    # Fetch orders
    cur.execute(
        """
        SELECT id, status, created_at
        FROM orders
        WHERE user_id = %s
        ORDER BY created_at DESC
        """,
        (user_id,),
    )
    orders = cur.fetchall()

    # Attach items to each order
    for order in orders:
        cur.execute(
            """
            SELECT oi.quantity, oi.price_at_purchase,
                   p.id AS product_id, p.name, p.image_url
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = %s
            """,
            (order['id'],),
        )
        order['items'] = cur.fetchall()
        # Compute total
        order['total'] = sum(item['quantity'] * float(item['price_at_purchase']) for item in order['items'])

    cur.close()
    conn.close()
    return jsonify(orders), 200