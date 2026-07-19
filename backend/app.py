from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
       host="ecommerce-mysql",
       user="ecommerce_user",
       password="EcommercePass123",
       database="ecommerce_db"
)

@app.route("/")
def home():
    return "Ecommerce Backend is Running!"

@app.route("/api/products")
def products():
    return jsonify([
	{"id": 1, "name": "Laptop", "price": 50000},
	{"id": 2, "name": "Phone", "price": 25000}
    ])

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE username = %s AND password = %s",
        (username, password)
    )

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if user:
        return jsonify({"message": "Login successfull!"})

    return jsonify({"message": "Invalid username or password"}), 401

app.run(host="0.0.0.0", port=5000)
