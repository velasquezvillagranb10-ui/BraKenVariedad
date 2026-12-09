from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    # Lista de los 13 modelos de carteras con detalles, precios y enlaces de imágenes
]

@app.route("/")
def inicio():
    return render_template("index.html", productos=PRODUCTOS)

if __name__ == "__main__":
    app.run(debug=True)
