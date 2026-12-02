# antonprods.com

Web de ANTON PRODS (Fernando Antón) — modelado 3D y visualización de producto.
Sitio estático para GitHub Pages: sin frameworks ni dependencias externas.

## Estructura

```
index.html          Página principal en español (fuente de verdad, incluye las traducciones EN)
en/index.html       Versión inglesa — GENERADA, no editar a mano
en/privacy.html     Privacidad (EN)
aviso-legal.html    Aviso legal (ES) · en/legal-notice.html (EN)
privacidad.html     Política de privacidad (ES)
404.html            Página de error
img/                Imágenes optimizadas (WebP, 640/1200/1920 px)
fonts/              Fuente Inter alojada en el propio sitio
build-en.py         Genera en/index.html a partir de index.html
sitemap.xml, robots.txt, site.webmanifest, CNAME
```

## Editar textos

1. Edita `index.html`. Cada texto en español lleva su traducción en `data-en="..."`
   (y `data-en-alt`, `data-en-placeholder`, `data-en-content`… para atributos).
2. Regenera la versión inglesa:

   ```bash
   pip install beautifulsoup4   # solo la primera vez
   python3 build-en.py
   ```
3. Sube los cambios (index.html **y** en/index.html).

## Añadir un proyecto

1. Exporta las imágenes a WebP en 640 y 1200 px de ancho (y 1920 si es para portada),
   con nombres descriptivos: `img/tipo-de-trabajo-producto-01-1200.webp`.
2. Copia una tarjeta `<a class="card" …>` en la sección `#proyectos` y un `<dialog id="proyecto-…">`
   con el mismo id en `data-open`.
3. Cada proyecto tiene URL propia para compartir: `https://antonprods.com/#proyecto-tous`.

## Pendiente de completar

- Datos del titular en `aviso-legal.html` y `en/legal-notice.html` (generados con tools/legal2.py en la sesión; edítalos directamente si cambian).
- Dar de alta el sitio en Google Search Console y enviar `sitemap.xml`.
