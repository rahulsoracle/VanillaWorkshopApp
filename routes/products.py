from flask import Blueprint, jsonify, request, abort
from db_utils import get_connection

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def get_products():
    """
    Return a JSON list of all products.
    Supports optional query parameters:
        ?search=term   – simple case‑insensitive name/description filter
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    search = request.args.get('search')
    if search:
        query = """
            SELECT id, name, description, price, rating, image_url
            FROM products
            WHERE LOWER(name) LIKE %s OR LOWER(description) LIKE %s
            ORDER BY id
        """
        term = f"%{search.lower()}%"
        cursor.execute(query, (term, term))
    else:
        cursor.execute("SELECT id, name, description, price, rating, image_url FROM products ORDER BY id")
    products = cursor.fetchall()

    # Convert Decimal fields to native Python floats for JSON serialization
    for p in products:
        p['price'] = float(p['price'])
        p['rating'] = float(p['rating'])
    cursor.close()
    conn.close()
    return jsonify(products), 200


@products_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """
    Retrieve a single product by its ID.
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, name, description, price, rating, image_url FROM products WHERE id = %s",
        (product_id,),
    )
    product = cursor.fetchone()
    if product:
        product['price'] = float(product['price'])
        product['rating'] = float(product['rating'])
    cursor.close()
    conn.close()
    if not product:
        abort(404, description="Product not found")
    return jsonify(product), 200


@products_bp.route('/buy-now', methods=['POST'])
def buy_now():
    """
    Creates a new order (single product) for the currently logged‑in user.
    Expected JSON payload:
        {
            "product_id": <int>,
            "quantity": <int>
        }
    Returns the created order ID.
    """
    data = request.get_json(silent=True) or {}
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    if not product_id:
        return jsonify({"error": "product_id required"}), 400
    if quantity < 1:
        return jsonify({"error": "quantity must be at least 1"}), 400

    # Identify user – if no session, use a default placeholder user 'guest'
    from flask import session
    username = session.get('user', 'guest')

    conn = get_connection()
    cursor = conn.cursor()

    # Ensure user exists (create if not)
    cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
    row = cursor.fetchone()
    if row:
        user_id = row[0]
    else:
        cursor.execute("INSERT INTO users (username) VALUES (%s)", (username,))
        user_id = cursor.lastrowid

    # Get product price at the moment
    cursor.execute("SELECT price FROM products WHERE id = %s", (product_id,))
    prod = cursor.fetchone()
    if not prod:
        cursor.close()
        conn.close()
        return jsonify({"error": "Product not found"}), 404
    price_at_purchase = prod[0]

    # Create order
    cursor.execute(
        "INSERT INTO orders (user_id, status) VALUES (%s, 'Processing')",
        (user_id,),
    )
    order_id = cursor.lastrowid

    # Create order_items entry
    cursor.execute(
        """
        INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase)
        VALUES (%s, %s, %s, %s)
        """,
        (order_id, product_id, quantity, price_at_purchase),
    )

    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"order_id": order_id, "status": "Processing"}), 201