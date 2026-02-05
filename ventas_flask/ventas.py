from flask import Blueprint, render_template, request, redirect, url_for
from database import get_connection

ventas_bp = Blueprint("ventas", __name__, url_prefix="/ventas")

@ventas_bp.route("/", methods=["GET", "POST"])
def ventas():
    connection = get_connection()

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

    if request.method == "POST":
        producto_id = request.form["producto"]
        cantidad = int(request.form["cantidad"])

        with connection.cursor() as cursor:
            cursor.execute("SELECT precio FROM productos WHERE id=%s", (producto_id,))
            precio = cursor.fetchone()["precio"]

            total = precio * cantidad

            cursor.execute(
                "INSERT INTO ventas (producto_id, cantidad, total) VALUES (%s,%s,%s)",
                (producto_id, cantidad, total)
            )
            connection.commit()

    connection.close()
    return render_template("ventas.html", productos=productos)
