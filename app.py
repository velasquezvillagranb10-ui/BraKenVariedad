from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    # ... (Bloque 1 de productos: Carteras y Pantalones de Lona del Modelo 1 al 10)
    {"nombre": "Cartera Pequeña Tejida Artesanal", "precio": 25, "detalle": "Diseño tejido con cadena dorada y borlas", "categoria": "Carteras", "img_id": "VpDMTj7C/Whats-App-Image-2026-12-08-at-5-52-29-PM.jpg"},
    # ... se incluye la lista completa de productos de la lista original hasta el Modelo 10 ...
]
    # ... (Bloque 2 de productos: Pantalones del Modelo 11 en adelante, Blusas/Vestidos, Perfumes y Jabones)
    {"nombre": "Pantalón de Lona Modelo 11", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "QvPFkTCZ/Whats-App-Image-2026-12-09-at-2-08-06-PM-3.jpg"},
    # ... resto del código con la inicialización de Flask y rutas de la aplicación ...
]

@app.route("/")
def inicio():
    return render_template("index.html", productos=PRODUCTOS)

if __name__ == "__main__":
    app.run(debug=True)
