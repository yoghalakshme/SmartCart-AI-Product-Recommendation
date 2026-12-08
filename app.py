
from flask import Flask, render_template, request, redirect, session, url_for, flash
import sqlite3
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from recommendation import get_recommendations

app = Flask(__name__)
app.secret_key = "smartcart_secret_key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smartcart.db")
PRODUCT_IMAGES = {
    "Laptop": "laptop.jpg",
    "Mouse": "mouse.jpg",
    "Keyboard": "keyboard.jpg",
    "Headphones": "headphones.jpg",
    "Smartphone": "smartphone.jpg",
    "T-Shirt": "tshirt.jpg",
    "Jeans": "jeans.jpg",
    "Shoes": "shoes.jpg",
    "Laptop Stand": "laptop_stand.jpg",
    "USB Hub": "usb_hub.jpg"
}

# DATABASE CONNECTION
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"].strip()

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        conn.close()

        if user:
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["cart"] = []

            return redirect(url_for("home"))

        flash("User not found!")

    return render_template("login.html")


# HOME PAGE

@app.route("/home")
def home():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    products = conn.execute(
        "SELECT * FROM products"
    ).fetchall()

    conn.close()

    recommendations = get_recommendations(
        session["user_id"]
    )

    return render_template(
        "index.html",
        products=products,
        recommendations=recommendations,
        username=session["username"],
        product_images=PRODUCT_IMAGES
    )



# ADD TO CART
@app.route("/add_to_cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    product = conn.execute(
        "SELECT product_id FROM products WHERE product_id = ?",
        (product_id,)
    ).fetchone()

    conn.close()

    if not product:
        flash("Product not found!")
        return redirect(url_for("home"))

    cart = session.get("cart", [])
    cart.append(product_id)
    session["cart"] = cart

    flash("Product added to cart!")

    return redirect(url_for("home"))


# SHOPPING CART
@app.route("/cart")
def cart():

    if "user_id" not in session:
        return redirect(url_for("login"))

    cart_ids = session.get("cart", [])

    conn = get_db()

    cart_products = []

    for pid in cart_ids:

        product = conn.execute(
            "SELECT * FROM products WHERE product_id = ?",
            (pid,)
        ).fetchone()

        if product:
            cart_products.append(product)

    conn.close()

    total = sum(
        product["price"] for product in cart_products
    )

    return render_template(
        "cart.html",
        cart_products=cart_products,
        total=total
    )


# PURCHASE

@app.route("/purchase", methods=["POST"])
def purchase():

    if "user_id" not in session:
        return redirect(url_for("login"))

    cart = session.get("cart", [])

    if not cart:
        flash("Your cart is empty!")
        return redirect(url_for("cart"))

    conn = get_db()

    try:
        for product_id in cart:

            conn.execute("""
                INSERT INTO purchases
                (user_id, product_id, purchase_date)
                VALUES (?, ?, CURRENT_TIMESTAMP)
            """, (session["user_id"], product_id))

        conn.commit()

        session["cart"] = []

        flash("Purchase successful!")

    except sqlite3.Error:
        conn.rollback()
        flash("Purchase failed!")

    finally:
        conn.close()

    return redirect(url_for("home"))

# PURCHASE HISTORY


@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    records = conn.execute("""
        SELECT p.name, p.category, p.price, pu.purchase_date
        FROM purchases pu
        JOIN products p
        ON pu.product_id = p.product_id
        WHERE pu.user_id = ?
        ORDER BY pu.purchase_id DESC
    """, (session["user_id"],)).fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )



@app.route("/analytics")
def analytics():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]
    recommendations = get_recommendations(user_id)
    print("Logged-in User ID:", user_id)
    print("Recommendations:", recommendations)
    conn = get_db()
    user = conn.execute("""
    SELECT username
    FROM users
    WHERE user_id = ?
""", (user_id,)).fetchone()

    # Total purchases and spending
    stats = conn.execute("""
        SELECT
            COUNT(*) AS total_purchases,
            COALESCE(SUM(p.price), 0) AS total_spent
        FROM purchases pu
        JOIN products p
        ON pu.product_id = p.product_id
        WHERE pu.user_id = ?
    """, (user_id,)).fetchone()

    # Purchase history
    history = conn.execute("""
        SELECT
            p.name,
            p.category,
            p.price,
            pu.purchase_date
        FROM purchases pu
        JOIN products p
        ON pu.product_id = p.product_id
        WHERE pu.user_id = ?
        ORDER BY pu.purchase_id DESC
    """, (user_id,)).fetchall()

    # Category-wise spending
    category_data = conn.execute("""
        SELECT p.category, SUM(p.price)
        FROM purchases pu
        JOIN products p
        ON pu.product_id = p.product_id
        WHERE pu.user_id = ?
        GROUP BY p.category
    """, (user_id,)).fetchall()

    conn.close()

    categories = [row[0] for row in category_data]
    amounts = [row[1] for row in category_data]

    # Generate chart
    plt.figure(figsize=(7, 4))

    if categories:
        plt.bar(categories, amounts)
    else:
        plt.text(0.5, 0.5, "No purchase data",
                 ha="center", va="center")

    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()

    chart_path = os.path.join(
        BASE_DIR, "static", "images", "analytics.png"
    )

    plt.savefig(chart_path)
    plt.close()

    return render_template(
        "analytics.html",
        stats=stats,
        history=history,
        username=user["username"] if user else "User",
        recommendations=recommendations
    )



# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
