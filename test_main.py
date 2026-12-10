"""Pruebas de ms-chao. Correr con: python -m unittest -v"""

import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import main


class MsChaoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), main.Handler)
        cls.url = f"http://127.0.0.1:{cls.servidor.server_port}"
        threading.Thread(target=cls.servidor.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def get(self, ruta):
        try:
            with urllib.request.urlopen(self.url + ruta, timeout=3) as resp:
                return resp.status, resp.read().decode().strip()
        except urllib.error.HTTPError as error:
            return error.code, error.read().decode().strip()

    def test_chao_responde_chao(self):
        self.assertEqual(self.get("/chao"), (200, "chao"))

    def test_live_responde_ok(self):
        self.assertEqual(self.get("/live"), (200, "ok"))

    def test_ruta_desconocida_da_404(self):
        self.assertEqual(self.get("/otra")[0], 404)


if __name__ == "__main__":
    unittest.main()
