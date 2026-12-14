#!/usr/bin/env python3
"""Genera las imágenes de la web a partir de las capturas de la app.

Uso: python3 tools/build_images.py RUTA/AL/REPO/pulse5g

Lee las capturas de App Store de `artifacts/appstore-<versión>/` y el icono de
`Pulse5G/Assets.xcassets/AppIcon.appiconset/`, y escribe WebP y PNG en
`assets/img/`. Requiere Pillow.
"""
import sys
from pathlib import Path

from PIL import Image

VERSION = "1.7.0"
OUT = Path(__file__).resolve().parent.parent / "assets" / "img"

# (origen relativo a artifacts/appstore-VERSION, nombre de salida, anchos)
SHOTS = [
    ("iphone-6.9/01-inicio.png", "iphone-inicio", (420, 840)),
    ("iphone-6.9/02-senal-alineacion.png", "iphone-senal", (360, 720)),
    ("iphone-6.9/03-calidad.png", "iphone-calidad", (360, 720)),
    ("iphone-6.9/04-pruebas.png", "iphone-pruebas", (360, 720)),
    ("iphone-6.9/05-red-movil-bandas.png", "iphone-red-movil", (360, 720)),
    ("iphone-6.9/06-router.png", "iphone-router", (360, 720)),
    ("ipad-13/01-inicio.png", "ipad-inicio", (640, 1280)),
    ("mac/01-inicio.png", "mac-inicio", (1080, 1800)),
    ("mac/02-senal.png", "mac-senal", (1080, 1800)),
]


def resized(im: Image.Image, width: int) -> Image.Image:
    height = round(im.height * width / im.width)
    return im.resize((width, height), Image.LANCZOS)


def main(app_repo: Path) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    shots = app_repo / "artifacts" / f"appstore-{VERSION}"
    for src, name, widths in SHOTS:
        im = Image.open(shots / src).convert("RGB")
        for w in widths:
            dest = OUT / f"{name}-{w}.webp"
            resized(im, w).save(dest, "WEBP", quality=82, method=6)
            print(dest.relative_to(OUT.parent.parent), dest.stat().st_size // 1024, "KB")

    icons = app_repo / "Pulse5G" / "Assets.xcassets" / "AppIcon.appiconset"
    for variant in ("Light", "Dark"):
        icon = Image.open(icons / f"AppIcon-{variant}.png").convert("RGBA")
        resized(icon, 256).save(OUT / f"icon-{variant.lower()}-256.webp", "WEBP", quality=90)
    light = Image.open(icons / "AppIcon-Light.png").convert("RGBA")
    # Los PNG cuadrados son para el navegador y la pantalla de inicio de iOS,
    # que redondean por su cuenta.
    resized(light, 180).save(OUT.parent / "apple-touch-icon.png", optimize=True)
    resized(light, 512).save(OUT.parent / "icon-512.png", optimize=True)
    resized(light, 32).save(OUT.parent / "favicon-32.png", optimize=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
