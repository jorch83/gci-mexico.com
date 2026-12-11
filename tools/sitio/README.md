# Sitio público GCI · Tailwind CSS + Alpine.js

Mismo esquema que el administrador (`gci-wireframes/tools/admin`).

| Archivo | Qué es |
|---|---|
| `src/app.css` | Entrada de Tailwind v4. Los **colores son los mismos tokens del administrador** (mismo nombre y valor); tipografía, radios y sombras son del sitio. |
| `src/app.js` | Comportamiento con Alpine: pestañas del buscador, carrusel de hoteles, botón fijo en móvil. Menú móvil y formularios de las páginas internas van en la propia plantilla (x-data). |
| `templates/layout.html` | Página maestra del Inicio: franja superior, encabezado con menú móvil, pie. |
| `templates/layout_sub.html` | Página maestra de las páginas internas (Nosotros, Servicios, Reservaciones, hoteles por evento, Legal), con su encabezado y pie propios. |
| `templates/pages/` | Una plantilla por página. Genera español e inglés. |
| `templates/partials/` | Piezas compartidas: íconos, contacto (Inicio y Nosotros), aviso de enviado, aviso de privacidad por idioma. |
| `textos.py` | Textos comunes (`COMUN`) y del Inicio (`{{ t.clave }}` en las plantillas). |
| `textos_sub.py` | Textos de las páginas internas. Cada clave lleva el prefijo de su página (`nos_`, `serv_`, `tec_`, `res_`, `rot_`, `leg_`). |
| `data.py` | Hoteles por ciudad, logos de eventos, cadenas. |
| `vendor/alpine.min.js` | Alpine.js 3 (sin CDN). |

Salida en la raíz del repo: un HTML por página, `css/app.css`, `js/`.
Todas las páginas se generan desde aquí: no edites los HTML de la raíz a mano, se sobrescriben.

## Regenerar

```
pip install jinja2
python tools/sitio/build.py
```

Usa el CLI standalone de Tailwind v4 (variable `TAILWIND`, `tailwindcss` en el PATH,
o el del administrador en `../gci-wireframes/tools/admin/`).
