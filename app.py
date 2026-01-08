import os
from http.server import BaseHTTPRequestHandler, HTTPServer

FLAG = os.getenv("FLAG", "FLAG_NOT_SET")
TEAM_ID = os.getenv("TEAM_ID", "UNKNOWN")
CHALLENGE_ID = os.getenv("CHALLENGE_ID", "UNKNOWN")
PORT = int(os.getenv("EXPOSED_PORT", 8080))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Compose challenge running\n")

        elif self.path == "/debug":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(
                f"FLAG={FLAG}\nTEAM_ID={TEAM_ID}\nCHALLENGE_ID={CHALLENGE_ID}\n".encode()
            )

        else:
            self.send_response(404)
            self.end_headers()


HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
