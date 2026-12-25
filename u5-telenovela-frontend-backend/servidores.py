"""Frontend en el puerto 8000 y Backend en el 8001, para ver CORS de verdad.

    python servidores.py              # CORS mal configurado
    python servidores.py --arreglado  # CORS bien configurado

Luego abre http://localhost:8000 en tu navegador. Solo usa Python, sin librerías.
"""
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

AQUI = Path(__file__).parent
ARREGLADO = '--arreglado' in sys.argv
# El error: Backend autoriza un origen que no es el de Frontend (otro puerto).
PERMITIDO = 'http://localhost:8000' if ARREGLADO else 'http://localhost:3000'


class Frontend(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/':
            self.send_error(404)
            return
        cuerpo = (AQUI / 'frontend.html').read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, formato, *args):
        pass


class Backend(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/datos':
            self.send_error(404)
            return
        codigo = 200
        cuerpo = '{"mensaje": "Aquí están tus datos"}'.encode('utf-8')
        self.send_response(codigo)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', PERMITIDO)
        self.end_headers()
        self.wfile.write(cuerpo)
        origen = self.headers.get('Origin')
        print(f'Backend: GET /datos pedido desde {origen}. Respondí {codigo}.', flush=True)

    def log_message(self, formato, *args):
        pass


def main():
    for puerto, manejador in ((8000, Frontend), (8001, Backend)):
        servidor = ThreadingHTTPServer(('localhost', puerto), manejador)
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
    modo = 'arreglado' if ARREGLADO else 'mal configurado'
    print(f'CORS {modo}: Backend permite {PERMITIDO}', flush=True)
    print('Abre http://localhost:8000 (Ctrl+C para salir)', flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print('Listo.')


if __name__ == '__main__':
    main()
