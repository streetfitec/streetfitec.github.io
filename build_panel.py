#!/usr/bin/env python3
"""Genera panel/index.html (app instalable del dueño/equipo) a partir de index.html.
Ejecutar siempre antes de hacer commit:  python3 build_panel.py"""
import re, json, os
root = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()

# rutas de recursos: la página vive en /panel/
s = re.sub(r'(["\'(])img/', r'\1../img/', s)
for f in ('icon-192.png', 'apple-touch-icon.png'):
    s = s.replace('"' + f + '"', '"../' + f + '"')
s = s.replace("register('sw.js')", "register('../sw.js')")

# modo panel
s = s.replace('<html lang="es">', '<html lang="es" data-mode="panel">', 1)
s = re.sub(r'<title>.*?</title>', '<title>Street FIT · Panel</title>', s, count=1)
s = s.replace('content="Street FIT"', 'content="SF Panel"', 1)
s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="robots" content="noindex,nofollow">', s, count=1)
s = s.replace('<meta name="theme-color" content="#1AA3DD">', '<meta name="theme-color" content="#0B1117">', 1)

os.makedirs(os.path.join(root, 'panel'), exist_ok=True)
open(os.path.join(root, 'panel', 'index.html'), 'w', encoding='utf-8').write(s)

m = {
    "name": "Street FIT Panel", "short_name": "SF Panel",
    "description": "Panel del dueño y del equipo de Street FIT",
    "start_url": "./", "scope": "./", "display": "standalone",
    "background_color": "#0B1117", "theme_color": "#0B1117", "lang": "es",
    "icons": [
        {"src": "../icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "../icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
    ],
}
json.dump(m, open(os.path.join(root, 'panel', 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False)
print('panel/ generado')
