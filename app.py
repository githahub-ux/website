from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

PORT = 8000
LOGFILE = "logs.txt"

class IPLoggerHandler(BaseHTTPRequestHandler):
    def log_ip(self):
        client_ip = self.client_address[0]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_line = f"[{timestamp}] IP: {client_ip}\n"

        # Log in Datei schreiben
        with open(LOGFILE, "a") as f:
            f.write(log_line)

        print(f"Besucher: {client_ip}")

    def do_GET(self):
        self.log_ip()

        # HTML-Seite ausgeben
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        html = f"""
        <html>
            <head><title>Coole Seite</title></head>
            <body>
                <h1>Willkommen!</h1>
                <p>Hau ab!</p>
                <p><strong>Nichts</strong> ist hier</p>
            </body>
        </html>
        """
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    print(f"Starte Server auf http://localhost:{PORT}")
    server = HTTPServer(("0.0.0.0", PORT), IPLoggerHandler)
    server.serve_forever()
