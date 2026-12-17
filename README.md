# Street FIT

App de reservas y control de clases de Street FIT (Izamba, Ambato).

- `index.html`: página del gimnasio, cuenta del cliente y panel del equipo (todo en un archivo).
- Instalable como app (PWA): `manifest.webmanifest`, `sw.js`, íconos.
- Despliegue: GitHub Pages desde `main` (carpeta raíz).

## Estado actual
Los datos (clientes, reservas, pagos) se guardan **en el navegador de cada dispositivo**. Para operar con varios celulares a la vez falta conectar una base de datos (siguiente paso: Supabase con cuentas reales).

Acceso del equipo: enlace «Acceso del equipo» al pie de la página. PIN inicial: dueño `0000`, staff `1111`. Cámbialos en Panel → Configuración.

## App del panel (dueño y equipo)

`/panel/` es una app instalable aparte (ícono "SF Panel"). Se genera desde `index.html`: ejecuta `python3 build_panel.py` antes de cada commit.

La app del cliente vive en `/cuenta/` (también generada). La landing (`/`) no es instalable: así cada app tiene su propio alcance y no se abren entre sí.
