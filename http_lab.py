# Creating a local HTTP login lab 

from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

HTML = b"""<!DOCTYPE html>
<html>
<head><title>Local HTTP Lab</title></head>
<body>
    <h2>Wireshark Practice Login</h2>
    <form action="/login" method="POST">
        <label>Username:</label>
        <input type="text" name="username" required>
        <br><br>
        <label>Password:</label>
        <input type="password" name="password" required>
        <br><br>
        <button type="submit">Test Login</button>
    </form>
</body>
</html>
"""


class LoginHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(HTML)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        data = parse_qs(body)

        username = data.get("username", [""])[0]
        password = data.get("password", [""])[0]

        # Display only in your local terminal; do not save credentials.
        print("\n--- Test login received ---")
        print("Username:", username)
        print("Password:", password)

        message = b"Test login received. Check your Wireshark capture."
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(message)

    def log_message(self, format, *args):
        pass


server = HTTPServer(("0.0.0.0", 8000), LoginHandler)
print("Local HTTP lab: http://127.0.0.1:8000/login")
print("Access from kali: http://192.168.1.6:8000/login")
print("Listening on all available IPv4 interfaces.")
print("Press Ctrl+C to stop.")
server.serve_forever()
