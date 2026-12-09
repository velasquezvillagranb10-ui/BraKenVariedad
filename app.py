from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    {
        "nombre": "Cartera Pequeña Tejida Artesanal",
        "precio": 25,
        "detalle": "Diseño tejido con cadena dorada y borlas (3 estilos)",
        "categoria": "Carteras",
        "img_id": "VpDMTj7C/Whats-App-Image-2026-12-08-at-5-52-29-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña de Hombro Pastel",
        "precio": 25,
        "detalle": "Colores beige, lila y verde esmeralda",
        "categoria": "Carteras",
        "img_id": "RpCvDSv2/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Estilo Baguette",
        "precio": 25,
        "detalle": "Diseños cebra, rosa charol y mostaza acolchado",
        "categoria": "Carteras",
        "img_id": "WCTdjfB/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña de Hombro Clásica",
        "precio": 25,
        "detalle": "Negro clásico, corinto con pañuelo y blanco charol",
        "categoria": "Carteras",
        "img_id": "jv1f3FH6/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Variada",
        "precio": 25,
        "detalle": "Corinto con cadena, café estampado y bandolera blanca",
        "categoria": "Carteras",
        "img_id": "TFSDCYW/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Cruzada Negra y Bolso Margaritas",
        "precio": 25,
        "detalle": "Modelos negros cruzados y bolso tejido con margaritas",
        "categoria": "Carteras",
        "img_id": "20CfcpZX/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Acolchada con Cadena",
        "precio": 25,
        "detalle": "Blanca lisa, negra acolchada y amarilla con cadena dorada",
        "categoria": "Carteras",
        "img_id": "mr7Jf7pc/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Celeste, Amarilla y Negra",
        "precio": 25,
        "detalle": "Celeste con cadena dorada, amarilla y negra textura cocodrilo",
        "categoria": "Carteras",
        "img_id": "93cZmBpb/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Elegante Tonos Café",
        "precio": 25,
        "detalle": "Modelos café con herraje dorado y beige estampado con cadena",
        "categoria": "Carteras",
        "img_id": "dJ4rwdsD/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Elegante Negra y Café",
        "precio": 25,
        "detalle": "Negra acolchada, café estampada y negra estampada con cadena",
        "categoria": "Carteras",
        "img_id": "5XC5GWB2/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Herradura y Corinto",
        "precio": 25,
        "detalle": "Beige y menta estampadas con herradura dorada, y corinto cruzada",
        "categoria": "Carteras",
        "img_id": "BH65f81r/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Estilo Hobo y Bicolor",
        "precio": 25,
        "detalle": "Café efecto cuero con correa ancha y blanca bicolor",
        "categoria": "Carteras",
        "img_id": "HpRT2nJM/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Tipo Cámara",
        "precio": 25,
        "detalle": "Café estampada con borla, negra acolchada y negra de cuadros",
        "categoria": "Carteras",
        "img_id": "nNXyQr6q/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    }
]

@app.route("/")
def inicio():
    return render_template("index.html", productos=PRODUCTOS)

if __name__ == "__main__":
    app.run(debug=True)
