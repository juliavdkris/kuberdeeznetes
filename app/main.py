from http.server import HTTPServer, BaseHTTPRequestHandler
from time import sleep


class Server(BaseHTTPRequestHandler):
    def do_GET(self):
        sleep(1)
        name = self.path[1:] or "anonymous"
        self.wfile.write(bytes(f"Heya {name}!", "utf-8"))
        self.send_response(200)


httpd = HTTPServer(("", 80), Server)
httpd.serve_forever()
