#!/usr/bin/env python3
"""Genera panel/ (app del dueño/equipo) y cuenta/ (app del cliente) a partir de index.html.
Cada una es una app instalable independiente (scope propio). Ejecutar antes de cada commit:  python3 build_panel.py"""
import re, json, os
root = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(root, 'index.html'), encoding='utf-8').read()

def build(folder, mode, title, short, name, desc, theme, bg, apptitle):
    s = src
    s = re.sub(r'(["\'(])img/', r'\1../img/', s)
    for f in ('icon-192.png', 'apple-touch-icon.png'):
        s = s.replace('"' + f + '"', ('"' + f + '"') if mode == 'panel' else ('"../' + f + '"'))
    s = s.replace("register('sw.js')", "register('../sw.js')")
    s = s.replace('<html lang="es">', '<html lang="es" data-mode="%s">' % mode, 1)
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, s, count=1)
    s = s.replace('content="Street FIT"', 'content="%s"' % apptitle, 1)
    s = s.replace('<meta name="theme-color" content="#1AA3DD">', '<meta name="theme-color" content="%s">' % theme, 1)
    s = s.replace('<link rel="apple-touch-icon"', '<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon"', 1)
    if mode == 'panel':
        s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="robots" content="noindex,nofollow">', s, count=1)
    os.makedirs(os.path.join(root, folder), exist_ok=True)
    open(os.path.join(root, folder, 'index.html'), 'w', encoding='utf-8').write(s)
    m = {"id": "/%s/" % folder, "name": name, "short_name": short, "description": desc,
         "start_url": "./", "scope": "./", "display": "standalone",
         "background_color": bg, "theme_color": theme, "lang": "es",
         "icons": [{"src": ("icon-192.png" if mode == "panel" else "../icon-192.png"), "sizes": "192x192", "type": "image/png"},
                   {"src": ("icon-512.png" if mode == "panel" else "../icon-512.png"), "sizes": "512x512", "type": "image/png", "purpose": "any"}]}
    json.dump(m, open(os.path.join(root, folder, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False)

build('panel', 'panel', 'Street FIT · Panel', 'SF Panel', 'Street FIT Panel', 'Panel del dueño y del equipo de Street FIT', '#0B1117', '#0B1117', 'SF Panel')
build('cuenta', 'cuenta', 'Street FIT · Mi cuenta', 'Street FIT', 'Street FIT', 'Reserva tu clase en Street FIT', '#1AA3DD', '#F3F8FB', 'Street FIT')
print('panel/ y cuenta/ generados')
