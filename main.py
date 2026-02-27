#!/usr/bin/env python3
"""
Simple Hello World HTTP server for testing Shakudo microservice deployment.
"""
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime

PORT = int(os.environ.get("PORT", "8787"))
HOST = os.environ.get("HOST", "0.0.0.0")


class HelloHandler(BaseHTTPRequestHandler):
    """Simple HTTP handler that returns hello world responses."""
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path == "/health":
            self._send_json({"status": "healthy", "timestamp": datetime.utcnow().isoformat()})
        elif self.path == "/":
            self._send_json({
                "message": "Hello, World!",
                "service": "hello-world-test",
                "timestamp": datetime.utcnow().isoformat(),
                "version": "1.0.0"
            })
        else:
            self._send_json({"error": "Not found", "path": self.path}, status=404)
    
    def _send_json(self, data: dict, status: int = 200):
        """Send JSON response."""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode())
    
    def log_message(self, format, *args):
        """Log HTTP requests."""
        print(f"[{datetime.utcnow().isoformat()}] {args[0]}")


def main():
    """Start the HTTP server."""
    print(f"Starting Hello World server on {HOST}:{PORT}")
    server = HTTPServer((HOST, PORT), HelloHandler)
    print(f"Server is ready! Listening on http://{HOST}:{PORT}")
    print("Endpoints:")
    print(f"  GET /       - Hello World message")
    print(f"  GET /health - Health check")
    server.serve_forever()


if __name__ == "__main__":
    main()
