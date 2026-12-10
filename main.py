"""ms-chao: microservicio interno que responde "chao".

Endpoints:
  GET /chao -> chao
  GET /live -> ok
"""

import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8000"))

RUTAS = {
    "/chao": "chao",
    "/live": "ok",
}


class Handler(BaseHTTPRequestHandler):
    server_version = "ms-chao"
    sys_version = ""

    def _responder(self, codigo, texto):
        cuerpo = (texto + "\n").encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        ruta = self.path.split("?", 1)[0]
        if ruta in RUTAS:
            self._responder(200, RUTAS[ruta])
        else:
            self._responder(404, "no encontrado")


def apagar(signum, frame):
    # Como PID 1 en el contenedor, Python ignora SIGTERM si no lo atrapamos
    # y Kubernetes tendria que esperar 30 s para matar el pod.
    sys.exit(0)


def main():
    signal.signal(signal.SIGTERM, apagar)
    servidor = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"ms-chao escuchando en el puerto {PORT}", flush=True)
    servidor.serve_forever()


if __name__ == "__main__":
    main()
