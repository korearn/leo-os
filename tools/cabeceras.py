"""Cabeceras pixeladas de las subpáginas.

Cada subpágina abre con una franja de imagen (en vez de una ventana con texto):
una tira de 440x56 con paleta reducida y tramado, que el CSS escala a 2x con
`image-rendering: pixelated` (880x112). Es el mismo tratamiento que los banners
de la 3DS de la portada (tools/ds_banners.py), pero en formato panorámico.

Uso (desde la carpeta del sitio):
    python tools/cabeceras.py            # todas
    python tools/cabeceras.py juegos     # solo una

Para cambiar la imagen de una página, edita CABECERAS y vuelve a correrlo.
Necesita Pillow: pip install pillow
"""
import sys
from pathlib import Path
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "img" / "cabeceras"

# página -> (imagen de origen relativa a la carpeta del sitio, centro vertical del recorte 0..1)
# La franja es muy panorámica (55:7): el segundo número elige qué altura de la foto se queda.
CABECERAS = {
    "juegos": ("img/shots/ffx.webp", 0.37),
    "musica": ("covers_src/glass-ecosystem.png", 0.50),
    "cine": ("img/shots/nms-saturn.webp", 0.36),
    "galeria": ("img/shots/cyber2077-cars.webp", 0.20),
    "contactos": ("img/shots/nms.webp", 0.50),
    "libro": ("img/shots/hollow-night.webp", 0.78),
}
# Anime no está aquí a propósito: su cabecera es la estática de la tele (img/3ds/anime.gif repetida por CSS).
ANCHO, ALTO = 440, 56
COLORES = 40


def franja(im, centro):
    """Recorte a todo lo ancho con la proporción ANCHO:ALTO, centrado en `centro` (0 arriba, 1 abajo)."""
    iw, ih = im.size
    nh = round(iw * ALTO / ANCHO)
    y = round(ih * centro - nh / 2)
    y = max(0, min(ih - nh, y))
    return im.crop((0, y, iw, y + nh))


def main():
    pedidas = sys.argv[1:]
    DESTINO.mkdir(parents=True, exist_ok=True)
    for pagina, (origen, centro) in CABECERAS.items():
        if pedidas and pagina not in pedidas:
            continue
        ruta = RAIZ / origen
        if not ruta.exists():
            print(f"  ! falta {origen} (cabecera de {pagina})")
            continue
        im = Image.open(ruta).convert("RGB")
        im = franja(im, centro).resize((ANCHO, ALTO), Image.LANCZOS)
        im = im.quantize(colors=COLORES, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
        salida = DESTINO / f"{pagina}.png"
        im.save(salida, optimize=True)
        print(f"  ✓ {salida.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
