from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        message = "Hello Abdul! CI/CD Pipeline isss working! we did it 🚀"
        self.wfile.write(message.encode("utf-8"))  # Encode string to bytes

server = HTTPServer(("0.0.0.0", 8000), SimpleHandler)
print("Server running on port 8000...")
server.serve_forever()