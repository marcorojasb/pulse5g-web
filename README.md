# Pulse5G web

Sitio estático de [pulse5g.patagua.dev](https://pulse5g.patagua.dev): portada,
`/soporte` y `/privacidad`. HTML, CSS y JS sin dependencias ni recursos de
terceros, con modo claro y oscuro automático.

- Vercel publica `main` en producción; cada rama tiene su vista previa.
- `vercel.json` da URLs limpias (`/soporte`, `/privacidad`) y redirige las
  antiguas (`/privacy.html` y todo `pulse5g.vercel.app`) al dominio nuevo.
- Las capturas salen de las de App Store de la app:
  `python3 tools/build_images.py RUTA/AL/REPO/pulse5g` (requiere Pillow).
  Para una versión nueva, cambia `VERSION` en el script.
