
from http.server import BaseHTTPRequestHandler, HTTPServer
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class App(BaseHTTPRequestHandler):
    def do_GET(self):

        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
            logging.info("HTTP 200 - Health check requested")

        elif self.path == "/":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Hello from Python!")
            logging.info("HTTP 200 - Home page requested")

        elif self.path == "/bad-request":
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Bad Request")
            logging.warning("HTTP 400 - Bad request")

        elif self.path == "/error/500":
            self.send_response(500)
            self.end_headers()
            self.wfile.write(b"Internal Server Error")
            logging.error("HTTP 500 - Internal server error")

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")
            logging.warning("HTTP 404 - Page not found: %s", self.path)

server = HTTPServer(("0.0.0.0", 8000), App)

logging.info("Python server started on port 8000")
server.serve_forever()
