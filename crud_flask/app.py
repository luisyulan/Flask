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
# READ - LISTAR
# =========================
@app.route("/")
def index():
    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
    connection.close()
    return render_template("index.html", usuarios=usuarios)

# =========================
# CREATE - AGREGAR
# =========================
@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form['nombre']
    correo = request.form['correo']

    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)",
            (nombre, correo)
        )
        connection.commit()
    connection.close()

    return redirect(url_for('index'))

# =========================
# UPDATE - EDITAR
# =========================
@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    connection = get_connection()

    if request.method == "POST":
        nombre = request.form['nombre']
        correo = request.form['correo']

        with connection.cursor() as cursor:
            cursor.execute(
                "UPDATE usuarios SET nombre=%s, correo=%s WHERE id=%s",
                (nombre, correo, id)
            )
            connection.commit()

        connection.close()
        return redirect(url_for('index'))

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM usuarios WHERE id=%s", (id,))
        usuario = cursor.fetchone()

    connection.close()
    return render_template("editar.html", usuario=usuario)

# =========================
# DELETE - ELIMINAR
# =========================
@app.route("/eliminar/<int:id>")
def eliminar(id):
    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM usuarios WHERE id=%s", (id,))
        connection.commit()
    connection.close()

    return redirect(url_for('index'))

# =========================
# EJECUCIÓN
# =========================
if __name__ == "__main__":
    app.run(debug=True)
