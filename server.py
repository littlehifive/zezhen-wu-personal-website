#!/usr/bin/env python3
import http.server
import socketserver
import os
from datetime import datetime

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add cache-control headers to ensure fresh content
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        # Add last-modified header based on file modification time
        if self.path == '/' or self.path.endswith('.html'):
            try:
                file_path = self.translate_path(self.path)
                if os.path.isfile(file_path):
                    mtime = os.path.getmtime(file_path)
                    last_modified = datetime.fromtimestamp(mtime).strftime('%a, %d %b %Y %H:%M:%S GMT')
                    self.send_header('Last-Modified', last_modified)
            except:
                pass
        super().end_headers()

PORT = 8000
Handler = CustomHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server running at http://localhost:{PORT}/")
    print("Auto-refresh enabled - page will reload when files change")
    httpd.serve_forever()