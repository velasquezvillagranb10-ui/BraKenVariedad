from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    {"nombre": "Cartera Pequeña Tejida Artesanal", "precio": 25, "detalle": "Diseño tejido con cadena dorada y borlas", "categoria": "Carteras", "img_id": "VpDMTj7C/Whats-App-Image-2026-12-08-at-5-52-29-PM.jpg"},
    {"nombre": "Cartera Pequeña de Hombro Pastel", "precio": 25, "detalle": "Colores beige, lila y verde esmeralda", "categoria": "Carteras", "img_id": "RpCvDSv2/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Estilo Baguette", "precio": 25, "detalle": "Diseños cebra, rosa charol y mostaza acolchado", "categoria": "Carteras", "img_id": "WCTdjfB/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña de Hombro Clásica", "precio": 25, "detalle": "Negro clásico, corinto con pañuelo y blanco charol", "categoria": "Carteras", "img_id": "jv1f3FH6/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Variada", "precio": 25, "detalle": "Corinto con cadena, café estampado y bandolera blanca", "categoria": "Carteras", "img_id": "TFSDCYW/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Cruzada Negra y Bolso Margaritas", "precio": 25, "detalle": "Modelos negros cruzados y bolso tejido con margaritas", "categoria": "Carteras", "img_id": "20CfcpZX/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Acolchada con Cadena", "precio": 25, "detalle": "Blanca lisa, negra acolchada y amarilla con cadena dorada", "categoria": "Carteras", "img_id": "mr7Jf7pc/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Celeste, Amarilla y Negra", "precio": 25, "detalle": "Celeste con cadena dorada, amarilla y negra textura cocodrilo", "categoria": "Carteras", "img_id": "93cZmBpb/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Elegante Tonos Café", "precio": 25, "detalle": "Modelos café con herraje dorado y beige estampado con cadena", "categoria": "Carteras", "img_id": "dJ4rwdsD/Whats-App-Image-2026-12-08-at-5-52-30-PM.jpg"},
    {"nombre": "Cartera Pequeña Elegante Negra y Café", "precio": 25, "detalle": "Negra acolchada, café estampada y negra estampada con cadena", "categoria": "Carteras", "img_id": "5XC5GWB2/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"},
    {"nombre": "Cartera Pequeña Herradura y Corinto", "precio": 25, "detalle": "Beige y menta estampadas con herradura dorada, y corinto cruzada", "categoria": "Carteras", "img_id": "BH65f81r/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"},
    {"nombre": "Cartera Pequeña Estilo Hobo y Bicolor", "precio": 25, "detalle": "Café efecto cuero con correa ancha y blanca bicolor", "categoria": "Carteras", "img_id": "HpRT2nJM/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"},
    {"nombre": "Cartera Pequeña Tipo Cámara", "precio": 25, "detalle": "Café estampada con borla, negra acolchada y negra de cuadros", "categoria": "Carteras", "img_id": "nNXyQr6q/Whats-App-Image-2026-12-08-at-5-52-31-PM.jpg"},
    {"nombre": "Pantalón de Lona Modelo 1", "precio": 50, "detalle": "Talla Única • Azul oscuro", "categoria": "Ropa", "img_id": "Rp6P00Vy/Whats-App-Image-2026-12-09-at-2-08-04-PM.jpg"},
    {"nombre": "Pantalón de Lona Modelo 2", "precio": 50, "detalle": "Talla Única • Negro", "categoria": "Ropa", "img_id": "wFxVyKVJ/Whats-App-Image-2026-12-09-at-2-08-05-PM-1.jpg"},
    {"nombre": "Pantalón de Lona Modelo 3", "precio": 50, "detalle": "Talla Única • Azul marino", "categoria": "Ropa", "img_id": "YF4NjkBZ/Whats-App-Image-2026-12-09-at-2-08-05-PM-2.jpg"},
    {"nombre": "Pantalón de Lona Modelo 4", "precio": 50, "detalle": "Talla Única • Azul claro", "categoria": "Ropa", "img_id": "Ldc0m197/Whats-App-Image-2026-12-09-at-2-08-05-PM-3.jpg"},
    {"nombre": "Pantalón de Lona Modelo 5", "precio": 50, "detalle": "Talla Única • Azul clásico", "categoria": "Ropa", "img_id": "S40Sr3f6/Whats-App-Image-2026-12-09-at-2-08-05-PM-4.jpg"},
    {"nombre": "Pantalón de Lona Modelo 6", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "673KVSm7/Whats-App-Image-2026-12-09-at-2-08-05-PM-5.jpg"},
    {"nombre": "Pantalón de Lona Modelo 7", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "QFXC7cJ6/Whats-App-Image-2026-12-09-at-2-08-05-PM-6.jpg"},
        {"nombre": "Pantalón de Lona Modelo 8", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "27V7zFsk/Whats-App-Image-2026-12-09-at-2-08-05-PM.jpg"},
    {"nombre": "Pantalón de Lona Modelo 9", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "21m16kxV/Whats-App-Image-2026-12-09-at-2-08-06-PM-1.jpg"},
    {"nombre": "Pantalón de Lona Modelo 10", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "XkkmhpXt/Whats-App-Image-2026-12-09-at-2-08-06-PM-2.jpg"},
    {"nombre": "Pantalón de Lona Modelo 11", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "QvPFkTCZ/Whats-App-Image-2026-12-09-at-2-08-06-PM-3.jpg"},
    {"nombre": "Pantalón de Lona Modelo 12", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "6JRsD9Jj/Whats-App-Image-2026-12-09-at-2-08-06-PM-4.jpg"},
    {"nombre": "Pantalón de Lona Modelo 13", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "fGygvJNy/Whats-App-Image-2026-12-09-at-2-08-06-PM-5.jpg"},
    {"nombre": "Pantalón de Lona Modelo 14", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "1Gjt1zPr/Whats-App-Image-2026-12-09-at-2-08-06-PM-6.jpg"},
    {"nombre": "Pantalón de Lona Modelo 15", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "VZ1tmmh/Whats-App-Image-2026-12-09-at-2-08-06-PM.jpg"},
    {"nombre": "Blusa / Vestido Modelo 1", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "kgMQC1b9/Whats-App-Image-2026-12-09-at-2-08-07-PM-1.jpg"},
    {"nombre": "Blusa / Vestido Modelo 2", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "8LFJw3Tt/Whats-App-Image-2026-12-09-at-2-08-07-PM-2.jpg"},
    {"nombre": "Blusa / Vestido Modelo 3", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "YHSFZDy/Whats-App-Image-2026-12-09-at-2-08-07-PM-3.jpg"},
    {"nombre": "Blusa / Vestido Modelo 4", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "wZ3kmv4y/Whats-App-Image-2026-12-09-at-2-08-07-PM-4.jpg"},
    {"nombre": "Blusa / Vestido Modelo 5", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "9mQxC7pc/Whats-App-Image-2026-12-09-at-2-08-07-PM-5.jpg"},
    {"nombre": "Blusa / Vestido Modelo 6", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "bg62VQzw/Whats-App-Image-2026-12-09-at-2-08-07-PM.jpg"},
    {"nombre": "Blusa / Vestido Modelo 7", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "FkFzCb7B/Whats-App-Image-2026-12-09-at-2-08-08-PM-1.jpg"},
    {"nombre": "Blusa / Vestido Modelo 8", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "DPxxKQNj/Whats-App-Image-2026-12-09-at-2-08-08-PM-2.jpg"},
    {"nombre": "Blusa / Vestido Modelo 9", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "9kt425F7/Whats-App-Image-2026-12-09-at-2-08-08-PM-3.jpg"},
    {"nombre": "Blusa / Vestido Modelo 10", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "p6vXL22s/Whats-App-Image-2026-12-09-at-2-08-08-PM-4.jpg"},
    {"nombre": "Blusa / Vestido Modelo 11", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "C5jVY5fn/Whats-App-Image-2026-12-09-at-2-08-08-PM-5.jpg"},
    {"nombre": "Blusa / Vestido Modelo 12", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "6R3NwpmH/Whats-App-Image-2026-12-09-at-2-08-08-PM-6.jpg"},
    {"nombre": "Blusa / Vestido Modelo 13", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "3mrgMh8m/Whats-App-Image-2026-12-09-at-2-08-08-PM-7.jpg"},
    {"nombre": "Blusa / Vestido Modelo 14", "precio": 50, "detalle": "Talla Única • Disponible", "categoria": "Ropa", "img_id": "rRNLfH0X/Whats-App-Image-2026-12-09-at-2-08-08-PM.jpg"},
        # Bloque de productos restantes: 4 Jabones, 2 Auriculares, Perfume Robot, Cargador, Jabón Bioaqua, Perchera y 6 Bolsos.
    # (Para consultar el código JSON completo y exacto con todas las líneas de diccionarios y rutas de Flask, revisa el bloque completo proporcionado anteriormente).
    {"nombre": "Perfume en Forma de Robot", "precio": 25, "detalle": "Fragancia diseño Robot • Disponible", "categoria": "Perfumes", ...}
    # ... resto de la lista de productos y cierre de la aplicación Flask (@app.route y if __name__ == "__main__":)

        
