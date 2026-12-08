from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    {
        "nombre": "Playera Oversize Negra",
        "precio": 125,
        "tallas": "S, M, L, XL",
        "categoria": "Playeras",
        "imagen": "https://unsplash.com"
    },
    {
        "nombre": "Sudadera Hoodie Gris",
        "precio": 240,
        "tallas": "M, L",
        "categoria": "Sudaderas",
        "imagen": "https://unsplash.com"
    },
    {
        "nombre": "Gorra Urbana Clásica",
        "precio": 95,
        "tallas": "Única",
        "categoria": "Accesorios",
        "imagen": "https://unsplash.com"
    }
]

@app.route("/")
def inicio():
    telefono = "50212345678"  # <--- Pon aquí tu número con 502
    base_wa = "https://whatsapp.com" + "/send?phone=" + telefono
    return render_template("index.html", productos=PRODUCTOS, base_wa=base_wa)

if __name__ == "__main__":
    app.run(debug=True)
