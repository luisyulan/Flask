from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

# =========================
# CONFIGURACIÓN MYSQL
# =========================
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='flask_db',
        cursorclass=pymysql.cursors.DictCursor
    )

# =========================
# RUTA PRINCIPAL
# =========================
@app.route("/", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        nombre = request.form['nombre']
        correo = request.form['correo']

        connection = get_connection()
        with connection.cursor() as cursor:
            sql = "INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)"
            cursor.execute(sql, (nombre, correo))
            connection.commit()

        connection.close()
        return redirect(url_for('formulario'))

    return render_template("form.html")

# =========================
# EJECUCIÓN
# =========================
if __name__ == "__main__":
    app.run(debug=True)