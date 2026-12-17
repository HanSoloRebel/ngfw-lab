"""Server-mock
http, https
"""

import ssl
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

CERT = "/etc/certs/server.crt"
KEY = "/etc/certs/server.key"

def server_http(port: int, tls: bool) -> None:
    with ThreadingHTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler) as httpd:
        if tls:
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(CERT, KEY)
            httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
        httpd.serve_forever()

if __name__ == "__main__":
    threading.Thread(target=server_http, args=(80, False), daemon=True).start()
    threading.Thread(target=server_http, args=(443, True), daemon=True).start()
    threading.Event().wait()
