# Street FIT

App de reservas y control de clases de Street FIT (Izamba, Ambato).

- `index.html`: página del gimnasio, cuenta del cliente y panel del equipo (todo en un archivo).
- Instalable como app (PWA): `manifest.webmanifest`, `sw.js`, íconos.
- Despliegue: GitHub Pages desde `main` (carpeta raíz).

## Estado actual
Los datos viven en **Supabase** (proyecto `corestudio`, schema aislado `streetfit`; no se mezcla con otros clientes). El navegador solo usa la clave pública y llama a funciones `public.sf_*` que validan cada sesión en el servidor (tablas sin acceso directo). Cupos, clases y asistencia se validan en el servidor. Para mover a un proyecto propio: exportar el schema `streetfit` + las funciones `sf_*` y cambiar `SB`/`SBK` en `index.html`.

Acceso del equipo: enlace «Acceso del equipo» al pie de la página. PIN inicial: dueño `0000`, staff `1111`. Cámbialos en Panel → Configuración (se guardan cifrados en el servidor).

## App del panel (dueño y equipo)

`/panel/` es una app instalable aparte (ícono "SF Panel"). Se genera desde `index.html`: ejecuta `python3 build_panel.py` antes de cada commit.

La app del cliente vive en `/cuenta/` (también generada). La landing (`/`) no es instalable: así cada app tiene su propio alcance y no se abren entre sí.
