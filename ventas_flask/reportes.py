from flask import Blueprint, redirect, url_for
from database import get_connection
from reportlab.pdfgen import canvas

reportes_bp = Blueprint("reportes", __name__, url_prefix="/reportes")

@reportes_bp.route("/pdf")
def generar_pdf():
    connection = get_connection()

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT p.nombre, v.cantidad, v.total, v.fecha
            FROM ventas v
            JOIN productos p ON v.producto_id = p.id
        """)
        ventas = cursor.fetchall()

    pdf = canvas.Canvas("static/reportes/ventas.pdf")
    pdf.setFont("Helvetica", 10)

    y = 800
    pdf.drawString(50, y, "REPORTE DE VENTAS")
    y -= 30

    for v in ventas:
        pdf.drawString(50, y, f"{v['nombre']} | Cantidad: {v['cantidad']} | Total: ${v['total']}")
        y -= 20

    pdf.save()
    connection.close()

    return redirect(url_for("index"))
