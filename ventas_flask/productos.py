from flask import Blueprint, render_template, request, redirect, url_for
from database import get_connection

productos_bp = Blueprint("productos", __name__, url_prefix="/productos")

@productos_bp.route("/", methods=["GET", "POST"])
def productos():
    connection = get_connection()

    if request.method == "POST":
        nombre = request.form["nombre"]
        precio = request.form["precio"]
        stock = request.form["stock"]

        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO productos (nombre, precio, stock) VALUES (%s,%s,%s)",
                (nombre, precio, stock)
            )
            connection.commit()

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

    connection.close()
    return render_template("productos.html", productos=productos)
