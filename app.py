
from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    # =========================
    # CARTERAS - Q25
    # =========================
    {
        "nombre": "Cartera Pequeña Tejida Artesanal",
        "precio": 25,
        "detalle": "Diseño tejido con cadena dorada y borlas",
        "categoria": "Carteras",
        "img_id": "VpDMTj7C/Whats-App-Image-2026-12-08-at-5-52-29-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña de Hombro Pastel",
        "precio": 25,
        "detalle": "Diseño en tonos pastel",
        "categoria": "Carteras",
        "img_id": "RpCvDSv2/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Estilo Baguette",
        "precio": 25,
        "detalle": "Diseño moderno",
        "categoria": "Carteras",
        "img_id": "WCTdjfB/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña de Hombro Clásica",
        "precio": 25,
        "detalle": "Diseño clásico",
        "categoria": "Carteras",
        "img_id": "jv1f3FH6/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Variada",
        "precio": 25,
        "detalle": "Diseño variado",
        "categoria": "Carteras",
        "img_id": "TFSDCYW/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Cruzada Negra y Bolso Margaritas",
        "precio": 25,
        "detalle": "Diseños variados",
        "categoria": "Carteras",
        "img_id": "20CfcpZX/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Acolchada con Cadena",
        "precio": 25,
        "detalle": "Diseño acolchado con cadena",
        "categoria": "Carteras",
        "img_id": "mr7Jf7pc/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Celeste, Amarilla y Negra",
        "precio": 25,
        "detalle": "Diseño en varios colores",
        "categoria": "Carteras",
        "img_id": "93cZmBpb/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Elegante Tonos Café",
        "precio": 25,
        "detalle": "Diseño elegante",
        "categoria": "Carteras",
        "img_id": "dJ4rwdsD/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Elegante Negra y Café",
        "precio": 25,
        "detalle": "Diseño elegante",
        "categoria": "Carteras",
        "img_id": "5XC5GWB2/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Herradura y Corinto",
        "precio": 25,
        "detalle": "Diseño variado",
        "categoria": "Carteras",
        "img_id": "BH65f81r/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Estilo Hobo y Bicolor",
        "precio": 25,
        "detalle": "Diseño bicolor",
        "categoria": "Carteras",
        "img_id": "HpRT2nJM/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },
    {
        "nombre": "Cartera Pequeña Tipo Cámara",
        "precio": 25,
        "detalle": "Diseño compacto",
        "categoria": "Carteras",
        "img_id": "nNXyQr6q/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"
    },

    # =========================
    # PANTALONES DE LONA - Q50
    # =========================
    {
        "nombre": "Pantalón de Lona Modelo 1",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "Rp6P00Vy/Whats-App-Image-2026-12-09-at-2-08-04-PM.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 2",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "wFxVyKVJ/Whats-App-Image-2026-12-09-at-2-08-05-PM-1.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 3",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "YF4NjkBZ/Whats-App-Image-2026-12-09-at-2-08-05-PM-2.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 4",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "Ldc0m197/Whats-App-Image-2026-12-09-at-2-08-05-PM-3.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 5",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "S40Sr3f6/Whats-App-Image-2026-12-09-at-2-08-05-PM-4.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 6",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "673KVSm7/Whats-App-Image-2026-12-09-at-2-08-05-PM-5.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 7",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "QFXC7cJ6/Whats-App-Image-2026-12-09-at-2-08-05-PM-6.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 8",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "27V7zFsk/Whats-App-Image-2026-12-09-at-2-08-05-PM.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 9",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "21m16kxV/Whats-App-Image-2026-12-09-at-2-08-06-PM-1.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 10",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "XkkmhpXt/Whats-App-Image-2026-12-09-at-2-08-06-PM-2.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 11",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "QvPFkTCZ/Whats-App-Image-2026-12-09-at-2-08-06-PM-3.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 12",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "6JRsD9Jj/Whats-App-Image-2026-12-09-at-2-08-06-PM-4.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 13",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "fGygvJNy/Whats-App-Image-2026-12-09-at-2-08-06-PM-5.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 14",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "1Gjt1zPr/Whats-App-Image-2026-12-09-at-2-08-06-PM-6.jpg"
    },
    {
        "nombre": "Pantalón de Lona Modelo 15",
        "precio": 50,
        "detalle": "Talla Única • Disponible",
        "categoria": "Ropa",
        "img_id": "VZ1tmmh/Whats-App-Image-2026-12-09-at-2-08-06-PM.jpg"
    },

    # =========================
    # BLUSAS Y VESTIDOS - Q50
    # =========================
    {
        "nombre": "Blusa o Vestido Modelo 1",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "kgMQC1b9/Whats-App-Image-2026-12-09-at-2-08-07-PM-1.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 2",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "8LFJw3Tt/Whats-App-Image-2026-12-09-at-2-08-07-PM-2.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 3",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "YHSFZDy/Whats-App-Image-2026-12-09-at-2-08-07-PM-3.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 4",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "wZ3kmv4y/Whats-App-Image-2026-12-09-at-2-08-07-PM-4.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 5",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "9mQxC7pc/Whats-App-Image-2026-12-09-at-2-08-07-PM-5.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 6",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "bg62VQzw/Whats-App-Image-2026-12-09-at-2-08-07-PM.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 7",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "FkFzCb7B/Whats-App-Image-2026-12-09-at-2-08-08-PM-1.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 8",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "DPxxKQNj/Whats-App-Image-2026-12-09-at-2-08-08-PM-2.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 9",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "9kt425F7/Whats-App-Image-2026-12-09-at-2-08-08-PM-3.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 10",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "p6vXL22s/Whats-App-Image-2026-12-09-at-2-08-08-PM-4.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 11",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "C5jVY5fn/Whats-App-Image-2026-12-09-at-2-08-08-PM-5.jpg"
    },
    {
        "nombre": "Blusa o Vestido Modelo 12",
        "precio": 50,
        "detalle": "Prenda disponible",
        "categoria": "Ropa",
        "img_id": "6R3NwpmH/Whats-App-Image-2026-12-09-at-2-08-08-PM-6.jpg"
    },

    # =========================
    # PERFUMES Y JABONES
    # =========================
    {
        "nombre": "Perfume en Forma de Robot",
        "precio": 25,
        "detalle": "Perfume",
        "categoria": "Perfumes y Jabones",
        "img_id": "7dhzJ8fH/Whats-App-Image-2026-12-09-at-2-36-34-PM-4.jpg"
    },
    {
        "nombre": "Jabón de Arroz Getole",
        "precio": 20,
        "detalle": "Jabón de arroz",
        "categoria": "Perfumes y Jabones",
        "img_id": "Ld3J8X0j/Whats-App-Image-2026-12-09-at-2-36-32-PM.jpg"
    },
    {
        "nombre": "Jabón en Barra Carbón Flower Secret",
        "precio": 10,
        "detalle": "Jabón en barra",
        "categoria": "Perfumes y Jabones",
        "img_id": "Kp2zgLYs/Whats-App-Image-2026-12-09-at-2-36-33-PM.jpg"
    },
    {
        "nombre": "Gel de Ducha / Jabón Líquido Thao & Vy",
        "precio": 35,
        "detalle": "Gel de ducha",
        "categoria": "Perfumes y Jabones",
        "img_id": "LhP46hQs/Whats-App-Image-2026-12-09-at-2-37-11-PM.jpg"
    },
    {
        "nombre": "Mascarilla Facial Carbón Chovemoar",
        "precio": 10,
        "detalle": "Mascarilla facial",
        "categoria": "Perfumes y Jabones",
        "img_id": "xKZwjDb2/Whats-App-Image-2026-12-09-at-2-36-33-PM-1.jpg"
    }
]


@app.route("/")
def inicio():
    print("TOTAL DE PRODUCTOS:", len(PRODUCTOS))
    print("PRIMER PRODUCTO:", PRODUCTOS[0] if PRODUCTOS else "LISTA VACÍA")

    return render_template("index.html", productos=PRODUCTOS)
