from flask import Flask, render_template
from productos import productos_bp
from ventas import ventas_bp
from reportes import reportes_bp

app = Flask(__name__)

app.register_blueprint(productos_bp)
app.register_blueprint(ventas_bp)
app.register_blueprint(reportes_bp)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
