"""Miniaturas de YouTube de Argentina 86 (25/11), con el estilo del video: papel crema, recorte a tijera,
resaltador amarillo. Tres conceptos distintos para Test & Compare (ver reports/Miniaturas de YouTube 2026.md):
  a = "4 MINUTOS" + la mano de Dios (Commons, dominio público)
  b = "LO QUERÍAN ECHAR" + Bilardo (El Gráfico, dominio público)
  c = "LA COMPRARON EN UN NEGOCIO" + la camiseta azul + US$ 9 millones
Uso: herramientas/.venv/bin/python proyectos/argentina-1986/miniaturas.py [a b c]
Salida: salida/youtube/miniatura_<x>.jpg (1920x1080, < 2 MB) + miniatura_<x>_chica.png (168x94, para mirar en celular)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "herramientas"))
import carpeta_doc as D  # noqa: E402
from PIL import Image  # noqa: E402

M = D.M
OUT = Path(__file__).parent / "salida" / "youtube"
COL = M / "collage"


def pegar(base, im, x, y, rot=0.0):
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def izq(base, im, x0, y, rot=0.0):
    """Pega con el borde izquierdo en x0 (el texto no se sale del cuadro)."""
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(im, (int(x0), int(y - im.height / 2)))


def a():
    b = D.fondo()
    ph = D.foto(M / "mano_dios.jpg", 980, caja=(250, 0, 2750, 2700), seed=7)   # Diego, Shilton y la pelota
    pegar(b, ph, 1440, 530, rot=-2.5)
    izq(b, D.titulo("4", 420, resaltar=False), 40, 330, rot=2)
    izq(b, D.titulo("MINUTOS", 168), 20, 700, rot=2)
    return b


def b_():
    b = D.fondo()
    ph = D.foto(M / "bilardo.jpg", 1000, caja=(0, 0, 551, 640), seed=8)
    pegar(b, ph, 1400, 540, rot=2)
    izq(b, D.titulo("LO\nQUERÍAN\nECHAR", 215), 20, 530, rot=-2)
    return b


def c():
    b = D.fondo()
    cam = D.sin_blanco(COL / "camiseta_lisa.png", 760, seed=9)
    pegar(b, cam, 1440, 420, rot=4)
    pegar(b, D.etiqueta("US$ 9.000.000", 118, fondo=D.ROJO, seed=3), 1330, 850, rot=-4)
    izq(b, D.titulo("LA COMPRARON\nEN UN\nNEGOCIO", 150), 20, 540, rot=-1.5)
    return b


HACER = {"a": a, "b": b_, "c": c}

# 25/11 (pedido del usuario, referencia "MUNDIAL MEXICO 86"): estilo cine. Diego recortado con la copa (Commons,
# dominio público, rembg), tribuna argentina del festejo de la final desenfocada y oscura, Anton blanco + línea celeste.
from PIL import ImageDraw, ImageEnhance, ImageFilter, ImageFont  # noqa: E402
import numpy as np  # noqa: E402

TMP = OUT / "tmp"
ANTON = Path(__file__).resolve().parents[2] / "identidad" / "fuentes" / "Anton-Regular.ttf"
CELESTE = (64, 160, 235)


def cine(arriba, abajo, tam=(250, 250)):
    W, H = 1920, 1080
    bg = Image.open(TMP / "tribuna_5908.png").convert("RGB")
    bg = bg.resize((W, int(bg.height * W / bg.width)), Image.LANCZOS).crop((0, 0, W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(6))
    bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.9)).enhance(0.55)
    azul = Image.new("RGB", (W, H), (10, 30, 60))
    bg = Image.blend(bg, azul, 0.22).convert("RGBA")
    vi = Image.new("L", (W, H), 0)                                   # viñeta
    ImageDraw.Draw(vi).ellipse((-300, -250, W + 300, H + 250), fill=255)
    vi = vi.filter(ImageFilter.GaussianBlur(160))
    negro = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    bg = Image.composite(bg, negro, vi)
    d = Image.open(TMP / "diego_copa_recorte.png").convert("RGBA")
    # la cabeza del compañero (abajo a la izq.) se superpone con la camiseta: en esa zona queda solo lo blanco/celeste
    arr = np.asarray(d).astype("int16")
    r, g, bl, al_ = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    camiseta = ((r + g + bl) / 3 > 165) | (bl > r + 12)
    yy, xx = np.mgrid[0:d.height, 0:d.width]
    zona = (yy > 1560) & (xx < 760)
    fuera = zona & ~camiseta
    m = Image.fromarray(np.where(fuera, 0, 255).astype("uint8")).filter(ImageFilter.MinFilter(9))
    m = m.filter(ImageFilter.MedianFilter(15)).filter(ImageFilter.GaussianBlur(3))
    m = np.minimum(np.asarray(m), np.where((yy > 1560) & (xx < 430), 0, 255))
    d.putalpha(Image.fromarray((al_ * (m / 255)).astype("uint8")))
    al = 1175                                                        # se ve hasta el escudo de la AFA
    d = d.resize((int(d.width * al / d.height), al), Image.LANCZOS)
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(d.convert("RGB")).enhance(1.15)).enhance(1.08)
    rgb.putalpha(d.getchannel("A"))
    d = rgb
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))                   # halo detrás de Diego
    sombra = Image.new("RGBA", d.size, (120, 180, 255, 0))
    sombra.putalpha(d.getchannel("A").point(lambda v: 110 if v > 20 else 0))
    glow.alpha_composite(sombra, (20, 25))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    bg.alpha_composite(d, (20, 25))
    dr = ImageDraw.Draw(bg)
    cx, MAX = 1410, 820                                              # el texto entra entero, sin tocar el borde
    def fit(t, t0):
        f = ImageFont.truetype(str(ANTON), t0)
        while dr.textlength(t, font=f) > MAX:
            t0 -= 4
            f = ImageFont.truetype(str(ANTON), t0)
        return f
    f1, f2 = fit(arriba, tam[0]), fit(abajo, tam[1])
    w1, w2 = dr.textlength(arriba, font=f1), dr.textlength(abajo, font=f2)
    ancho = max(w1, w2)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    h1 = f1.getbbox(arriba)[3]
    y1 = 150; yb = y1 + h1 + 30; y2 = yb + 40 - f2.getbbox(abajo)[1]
    for (t, f, w, y) in [(arriba, f1, w1, y1), (abajo, f2, w2, y2)]:
        dc.text((cx - w / 2 + 8, y + 10), t, font=f, fill=(0, 0, 0, 170))
    capa = capa.filter(ImageFilter.GaussianBlur(10))
    bg.alpha_composite(capa)
    for (t, f, w, y) in [(arriba, f1, w1, y1), (abajo, f2, w2, y2)]:
        dr.text((cx - w / 2, y), t, font=f, fill=(245, 245, 240, 255))
    dr.rectangle((cx - ancho / 2, yb, cx + ancho / 2, yb + 16), fill=CELESTE + (255,))
    return bg


HACER["d"] = lambda: cine("MUNDIAL", "MÉXICO 86")
HACER["e"] = lambda: cine("NADIE", "CREÍA")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or list(HACER):
        im = HACER[k]().convert("RGB")
        im.save(OUT / f"miniatura_{k}.jpg", quality=90)
        im.resize((168, 94), Image.LANCZOS).save(OUT / f"miniatura_{k}_chica.png")
        print(OUT / f"miniatura_{k}.jpg", (OUT / f"miniatura_{k}.jpg").stat().st_size // 1024, "KB")
