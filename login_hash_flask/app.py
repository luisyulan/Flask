import pymysql
pymysql.install_as_MySQLdb()

from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "clave_secreta"  # Necesaria para sesiones

# =========================
# CONEXIÓN A MYSQL
# =========================
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="flask_login_hash",
        cursorclass=pymysql.cursors.DictCursor
    )

# =========================
# LOGIN
# =========================
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM usuarios WHERE usuario = %s",
                (usuario,)
            )
            user = cursor.fetchone()
        connection.close()

        if user and check_password_hash(user["password"], password):
            session["usuario"] = usuario
            return redirect(url_for("dashboard"))
        else:
            return "Usuario o contraseña incorrectos"

    return render_template("login.html")

# =========================
# REGISTRO
# =========================
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        password_hash = generate_password_hash(password)

        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO usuarios (usuario, password) VALUES (%s, %s)",
                (usuario, password_hash)
            )
            connection.commit()
        connection.close()

        return redirect(url_for("login"))

    return render_template("registro.html")

# =========================
# DASHBOARD (PROTEGIDO)
# =========================
@app.route("/dashboard")
def dashboard():
    if "usuario" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html", usuario=session["usuario"])

# =========================
# LOGOUT
# =========================
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# =========================
# EJECUCIÓN
# =========================
if __name__ == "__main__":
    app.run(debug=True)
