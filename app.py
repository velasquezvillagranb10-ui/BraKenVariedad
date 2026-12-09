# Código de Flask para app.py con el listado de productos de BraKen Variedades
from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    # Lista de 13 modelos de carteras con sus respectivos precios, detalles y códigos de imagen.
    # Puedes consultar el código completo en la fuente original.
]

@app.route("/")
def inicio():
    return render_template("index.html", productos=PRODUCTOS)

if __name__ == "__main__":
    app.run(debug=True)
