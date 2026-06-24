from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

class Calculation(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urlparse(self.path)
        path = parsed_url.path
        parameters = parse_qs(parsed_url.query)

        if path == "/multiply":
            a = int(parameters["a"][0])
            b = int(parameters["b"][0])
            result = a * b
            response = {
                "a": a,
                "b": b,
                "Result": result
            }
        elif path == "/add":
            a = int(parameters["a"][0])
            b = int(parameters["b"][0])
            result = a + b
            response = {
                "a": a,
                "b": b,
                "Result": result
            } 
        elif path == "/subtract":
            a = int(parameters["a"][0])
            b = int(parameters["b"][0])
            result = a - b
            response = {
                "a": a,
                "b": b,
                "Result": result
            }
        elif path == "divide":
            a = int(parameters["a"][0])
            b = int(parameters["b"][0])
            result = a / b
            response = {
                "a": a,
                "b": b,
                "Result": result
            }
        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Endpoint not found"}).encode())
            return
        
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

server = HTTPServer(("localhost", 5000), Calculation)
print("Server is running...")
server.serve_forever()