#!/usr/bin/env python3
"""Compass: ad-free heading dial over Tailscale HTTPS (tailnet :8497)."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
HOST, PORT = "127.0.0.1", 8131
BASE = os.path.dirname(os.path.abspath(__file__))
ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="28" fill="#070b12"/><circle cx="64" cy="64" r="46" fill="#f8fafc"/><polygon points="64,26 74,64 54,64" fill="#e11d48"/><polygon points="64,102 74,64 54,64" fill="#334155"/><circle cx="64" cy="64" r="6" fill="#0f172a"/></svg>"""
MANIFEST = {"name":"Compass","short_name":"Compass","start_url":"/","display":"standalone",
 "background_color":"#070b12","theme_color":"#070b12",
 "icons":[{"src":"/icon.svg","sizes":"any","type":"image/svg+xml"}]}
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): return
    def _send(self,code,ctype,data):
        if isinstance(data,str): data=data.encode()
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(data)))
        self.send_header("Cache-Control","no-cache, no-store, must-revalidate"); self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        p=self.path.split("?",1)[0]
        if p in ("/","/index.html"):
            self._send(200,"text/html; charset=utf-8",open(os.path.join(BASE,"index.html"),"rb").read())
        elif p=="/healthz":
            v=open(os.path.join(BASE,"VERSION")).read().strip()
            self._send(200,"application/json",json.dumps({"ok":True,"service":"compass","port":PORT,"version":v}))
        elif p=="/icon.svg": self._send(200,"image/svg+xml",ICON)
        elif p=="/manifest.webmanifest": self._send(200,"application/manifest+json",json.dumps(MANIFEST))
        else: self._send(404,"text/plain","Not Found")
if __name__=="__main__":
    print(f"Compass listening on http://{HOST}:{PORT}",flush=True)
    ThreadingHTTPServer((HOST,PORT),H).serve_forever()
