"""La cocina: una API mínima que atiende pedidos (solo biblioteca estándar de Python).

    python cocina.py

Luego, en otra terminal, pide como lo haría una app:

    curl -i "http://localhost:8000/pedido?platillo=tacos"

Solo escucha en tu propia computadora (127.0.0.1) y no guarda nada. Detenla con Ctrl+C.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

MENU = ["tacos", "enchiladas", "pozole"]


class Mesero(BaseHTTPRequestHandler):
    """Recibe el pedido, lo lleva a la cocina y regresa la respuesta."""

    def do_GET(self):
        ruta = urlparse(self.path)
        if ruta.path == "/menu":
            self.responder(200, {"menu": MENU})
        elif ruta.path == "/pedido":
            platillo = parse_qs(ruta.query).get("platillo", [""])[0]
            if platillo in MENU:
                print(f"Cocina: llegó un pedido de {platillo}.")
                self.responder(200, {"platillo": platillo, "estado": "listo"})
            else:
                self.responder(404, {"error": "Ese platillo no está en el menú"})
        else:
            self.responder(404, {"error": "Aquí no hay nada"})

    def responder(self, codigo, datos):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, formato, *args):
        pass  # sin bitácora técnica: solo los avisos de la cocina


if __name__ == "__main__":
    print("La cocina está abierta en http://localhost:8000 (Ctrl+C para cerrar)")
    try:
        HTTPServer(("127.0.0.1", 8000), Mesero).serve_forever()
    except KeyboardInterrupt:
        print("\nLa cocina cerró.")
