#!/usr/bin/env python3
"""Local preview server for the YCV launcher + AI Agent prototypes.

file:// makes two things awkward: the browser caches the HTML however it likes,
and the launcher and the agent iframe count as different origins, so the
postMessage that keeps their bottom bars in sync is blocked. Serving the folder
over http fixes both. Every response carries no-store, so a plain reload is
always the file on disk.

    python3 serve.py [port]        # default 8765
"""
import http.server, socketserver, sys, socket

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def send_response(self, code, message=None):          # keep the log quiet
        super().send_response(code, message)


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        return s.getsockname()[0]
    except Exception:
        return None
    finally:
        s.close()


socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(('0.0.0.0', PORT), Handler) as httpd:
    print(f'  launcher   http://localhost:{PORT}/ycv-launcher-prototype.html')
    print(f'  AI Agent   http://localhost:{PORT}/ycv-ai-agent-prototype-main/index.html')
    ip = lan_ip()
    if ip:
        print(f'  on phone   http://{ip}:{PORT}/ycv-launcher-prototype.html')
    print('\n  Ctrl+C to stop\n')
    httpd.serve_forever()
