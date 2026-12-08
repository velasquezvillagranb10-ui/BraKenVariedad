from flask import Flask, render_template

app = Flask(__name__)

# Aquí agregas o editas tu ropa fácilmente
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
    telefono_whatsapp = "502 5550 4928"  # <--- CAMBIA ESTO por tu número con 502 adelante
    return render_template("index.html", productos=PRODUCTOS, telefono=telefono_whatsapp)

if __name__ == "__main__":
    app.run(debug=True)
