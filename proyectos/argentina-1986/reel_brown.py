"""REEL vertical (Shorts / Reels / TikTok): Brown, el agujero en la camiseta (28/11).
Mismo formato que reel_camiseta.py (contexto claro al principio, sorpresa, loop): llegó sin club, suplente de
Passarella, gol de cabeza en la final (el único con la selección), hombro dislocado, agujero en la camiseta con los
dientes y el dedo adentro para sostener el brazo. Datos: batimes.com.ar, thesefootballtimes.co, El Gráfico.

  herramientas/.venv/bin/python proyectos/argentina-1986/reel_brown.py voz
  herramientas/.venv/bin/python proyectos/argentina-1986/reel_brown.py render   # -> salida/reel_brown.mp4
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reel_camiseta as R  # noqa: E402

P = R.P
R.TMP = P / "tmp_reel_brown"
MUSICA = R.RAIZ / "musica/m86_final.mp3"
R.LINEAS = [
    ("Este es José Luis Brown. Llegó al Mundial ochenta y seis sin club... y terminó jugando la final con el hombro "
     "dislocado.", 0.3),
    ("Una lesión en la rodilla lo había dejado sin equipo. Pero Bilardo lo llevó igual: de suplente de Passarella.",
     0.2),
    ("En México, Passarella se enfermó y no jugó ni un minuto. Y Brown jugó todos los partidos.", 0.25),
    ("Final contra Alemania, en el Azteca. Minuto veintitrés: tiro libre, sale Schumacher... y Brown la mete de "
     "cabeza.", 0.3),
    ("El único gol de su vida en la selección. En una final del mundo.", 0.35),
    ("Pero en un choque con un alemán, se disloca el hombro. No podía estirar el brazo.", 0.3),
    ("Cualquiera pedía el cambio. Él no.", 0.8),                       # silencio
    ("Con los dientes le hizo un agujero a la camiseta, metió el dedo para sostener el brazo... y siguió jugando.",
     0.35),
    ("Argentina ganó tres a dos. Campeón del mundo.", 0.3),
    ("El que llegó sin club, se fue campeón. Con el hombro roto... y el dedo en la camiseta.", 0.0),
]
def _rasga():
    import elevenlabs
    return elevenlabs.efecto("short sharp fabric tear, cotton shirt ripped by teeth, close up, no music", 1.0)


CORRIGE = {**R.CORRIGE, "Pasarela": "Passarella", "Pasarela,": "Passarella,", "pasarela.": "Passarella.",
           "86": "86"}


# ─────────── MORDIDA (28/11, idea del usuario): títere de papel recortado — la cabeza de Brown (rembg sobre
# brown_camiseta.jpg, mandíbula separada a la altura de los dientes) muerde una camiseta celeste y blanca recortada;
# el agujero crece con cada mordida. Dibuja en coordenadas finales (1080x1400, centrado en y=700).
CANVAS = (1080, 1400)
BOCA_Y = 394                                   # en cabeza.png: debajo de los dientes de arriba
BOCA_X = 360


def _cabeza():
    from PIL import Image, ImageEnhance
    ruta = R.TMP / "cabeza.png"
    if not ruta.exists():
        from rembg import remove
        src = Image.open(P / "material/brown_camiseta.jpg").convert("RGB")
        k = 3.4
        cab = src.crop((120, 95, 300, 262)).resize((int(180 * k), int(167 * k)), Image.LANCZOS)
        remove(ImageEnhance.Sharpness(cab).enhance(1.8)).save(ruta)
    return Image.open(ruta).convert("RGBA").crop((150, 70, 470, 458))      # corte en el mentón (sin cuello)


def _camiseta_papel(alto=760):
    """camiseta_lisa.png (dibujo) con bastones celeste y blanco, sombreado del dibujo, recortada en papel."""
    import numpy as np
    from PIL import Image
    C, D = R._motor()
    t = Image.open(D.COL / "camiseta_lisa.png").convert("RGB")
    a = np.asarray(t).astype("float32")
    al = (a.min(axis=2) <= 236).astype("uint8") * 255
    lum = a.mean(axis=2)
    som = np.clip(lum / np.percentile(lum[al > 0], 90), 0.35, 1.15)[..., None]
    x = np.arange(a.shape[1])[None, :]
    banda = ((x - a.shape[1] / 2 + 55) // 110) % 2 == 0
    cel, bla = np.array([126, 178, 224]), np.array([246, 244, 238])
    col = np.where(banda[..., None], cel, bla) * som
    blanco_cuello = (lum > 200)[..., None]                          # el cuello en V queda blanco
    col = np.where(blanco_cuello, a, col)
    im = Image.fromarray(np.clip(col, 0, 255).astype("uint8")).convert("RGBA")
    im.putalpha(Image.fromarray(al).filter(__import__("PIL.ImageFilter", fromlist=["x"]).MedianFilter(5)))
    im = im.crop(im.split()[3].getbbox())
    im = im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)
    return C.figurita(im, g=6, seed=31)


def _agujero(r, seed=3):
    """Agujero rasgado: borde dentado oscuro con hilos claros."""
    import numpy as np
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (int(r * 3) + 20, int(r * 3) + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    c = im.width / 2
    ang = np.linspace(0, 2 * np.pi, 22, endpoint=False)
    rad = r * (0.75 + 0.5 * rng.random(len(ang)))
    pts = [(c + rr * np.cos(a) * 0.8, c + rr * np.sin(a) * 1.15) for a, rr in zip(ang, rad)]
    d.polygon(pts, fill=(250, 246, 236, 255))                       # hilos/borde claro
    pts2 = [(c + (x - c) * 0.8, c + (y - c) * 0.8) for x, y in pts]
    d.polygon(pts2, fill=(38, 30, 28, 255))
    for a in ang[::3]:
        d.line([(c + r * 0.8 * np.cos(a), c + r * np.sin(a)), (c + r * 1.15 * np.cos(a), c + r * 1.35 * np.sin(a))],
               fill=(245, 240, 228, 255), width=3)
    return im


def mordida(t0, mordidas, salir):
    """Elemento "fn" para la pila: camiseta + cabeza que muerde en los tiempos `mordidas` (absolutos)."""
    from PIL import Image
    C, D = R._motor()
    cab = _cabeza()
    arriba = C.figurita(cab.crop((0, 0, cab.width, BOCA_Y - 70 + 4)), g=5, seed=41)
    abajo = C.figurita(cab.crop((0, BOCA_Y - 70 - 2, cab.width, cab.height)), g=5, seed=42)
    esc = 1.45
    arriba = arriba.resize((int(arriba.width * esc), int(arriba.height * esc)), Image.LANCZOS)
    abajo = abajo.resize((int(abajo.width * esc), int(abajo.height * esc)), Image.LANCZOS)
    cam = _camiseta_papel(860)
    cx, cy = 540, 900                                               # camiseta
    hx, hy = cx + 30, cy + 40                                       # donde está el agujero real: la panza, al centro
    huecos = [_agujero(r, seed=50 + i) for i, r in enumerate((34, 50, 66))]
    m = [x - t0 for x in mordidas]
    sal = salir - t0

    def suave(u):
        u = min(1, max(0, u))
        return u * u * (3 - 2 * u)

    def fn(tt):
        f = Image.new("RGBA", CANVAS, (0, 0, 0, 0))
        n = sum(1 for b in m if tt >= b)
        tirón = sum(max(0, 1 - abs(tt - b) / 0.12) for b in m)       # la tela se estira hacia la boca
        cam_y = cy - 18 * tirón
        C.pegar(f, cam, cx, cam_y, rot=-2 + 1.5 * tirón)
        if n:
            C.pegar(f, huecos[min(n, 3) - 1], hx, hy + 40 - 18 * tirón)
        # cabeza: baja desde arriba, muerde (mandíbula abre y cierra), y se va
        ent = suave(tt / 0.45)
        fuera = suave((tt - sal) / 0.35)
        boca_x, boca_y = hx + 10, hy + 10
        y_boca = boca_y - 900 * (1 - ent) - 900 * fuera
        abre = 0.0
        for b in m:
            if b - 0.2 <= tt < b:
                abre = max(abre, suave((tt - (b - 0.2)) / 0.12))
            elif b <= tt < b + 0.06:
                abre = max(abre, 0.0)
        empuje = sum(max(0, 1 - abs(tt - b) / 0.1) for b in m)
        y_boca += 22 * empuje
        gx = boca_x - (BOCA_X - 150) * esc                         # esquina izq. de la cabeza en pantalla
        y_arr = y_boca - arriba.height / 2 + 10
        C.pegar(f, abajo, gx + abajo.width / 2, y_boca + abajo.height / 2 - 4 + 46 * abre)
        C.pegar(f, arriba, gx + arriba.width / 2, y_boca - arriba.height / 2 + 4)
        return f
    return fn


def render():
    from PIL import Image
    C, D = R._motor()
    M, COL = D.M, D.COL
    L = json.load(open(R.TMP / "linea.json"))
    lin = L["lineas"]
    DUR = L["duracion"]
    ini = [l["inicio"] for l in lin] + [DUR]
    E, sacudones = [], []

    def T(n, palabra, k=0):
        hits = [p["a"] for p in lin[n]["palabras"] if p["p"].lower().strip(".,;:«»").startswith(palabra.lower())]
        return hits[k]

    def pon(img, x, y, t, n, hasta=None, rot=0.0, entrada="aparece", dura=0.35, sonido=False, **kw):
        E.append(dict(img=img, x=x, y=y, t=t, rot=rot, entrada=entrada, dura=dura, sonido=sonido,
                      hasta=hasta if hasta is not None else ini[n + 1], **kw))

    PAPEL, SELLO, ROJO, tira = D.PAPEL, D.SELLO, D.ROJO, D.etiqueta
    RASGA = _rasga()
    BROWN = M / "brown_camiseta.jpg"                     # 458x669: la mano y el agujero a la altura de la panza
    AGUJERO = (240, 405)

    def gancho(t, hasta, con_tira=True):
        pon(D.foto(BROWN, 980, seed=7), 540, 640, t, 0, hasta=hasta, rot=-1.2, entrada="corte", nombre="gancho")
        if con_tira:
            pon(tira("JOSÉ LUIS «TATA» BROWN", 46, fondo=ROJO), 540, 130, t, 0, hasta=hasta, rot=-1.5,
                entrada="corte", nombre="nombre")

    # 28/11 (usuario): las fotos tienen que ser de los jugadores que se nombran. passarella_medicos86.jpg NO es
    # Passarella y eg_brown.jpg no muestra a Brown: fuera. Passarella = passarella_copa78.jpg; Brown = brown.jpg
    # (Commons "Jose luis brown vs italy"), brown_camiseta.jpg y el cabezazo (el 5).
    # 0 · Este es José Luis Brown. Llegó al Mundial 86 sin club... y terminó jugando la final con el hombro dislocado.
    f_bil = T(1, "Bilardo")
    gancho(0.0, f_bil)
    pon(C.sello("SIN CLUB", 130, rot=-7, seed=3), 760, 300, T(0, "sin"), 0, hasta=ini[1], entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="sin_club")
    pon(tira("HOMBRO DISLOCADO", 54, fondo=ROJO), 540, 1150, T(0, "hombro"), 0, hasta=ini[1], rot=1.5,
        nombre="dislocado")

    # 1 · Una lesión en la rodilla lo había dejado sin equipo. Pero Bilardo lo llevó igual: de suplente de Passarella.
    pon(tira("LESIÓN DE RODILLA", 54, fondo=ROJO), 540, 1150, T(1, "rodilla") - 0.1, 1, hasta=f_bil, rot=-1.5,
        nombre="rodilla")
    pon(C.sello("SIN EQUIPO", 120, rot=-6, seed=2), 760, 300, T(1, "equipo") - 0.1, 1, hasta=f_bil, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="sin_equipo")
    pon(D.foto(M / "eg_bilardo86.jpg", 640, caja=(4, 0, 546, 729), seed=12), 320, 560, f_bil, 1, rot=-2,
        sonido=PAPEL, nombre="bilardo")
    pon(tira("CARLOS BILARDO · DT", 34), 320, 920, f_bil + 0.2, 1, rot=1, nombre="bilardo_tira")
    pon(D.diario("Suplente de\nPassarella", 420, 58, resaltar=True, arriba="BROWN EN LA LISTA", seed=13), 790, 700,
        T(1, "suplente"), 1, rot=3, sonido=PAPEL, nombre="suplente")

    # 2 · En México, Passarella se enfermó y no jugó ni un minuto. Y Brown jugó todos los partidos.
    f_br = T(2, "Brown")
    pon(D.foto(M / "passarella_copa78.jpg", 680, caja=(100, 150, 1300, 1199), seed=14), 540, 620, ini[2], 2, hasta=f_br,
        rot=-1.5, sonido=PAPEL, nombre="passarella")
    pon(tira("DANIEL PASSARELLA · CAPITÁN DEL 78", 38), 540, 230, ini[2] + 0.1, 2, hasta=T(2, "minuto"), rot=1,
        nombre="passarella_tira")
    pon(tira("SE ENFERMÓ EN MÉXICO", 50, fondo=ROJO), 540, 1080, T(2, "enfermó") - 0.1, 2, hasta=f_br, rot=1.5,
        nombre="enfermo")
    pon(C.sello("0 MINUTOS", 120, rot=-6, seed=4), 540, 250, T(2, "minuto"), 2, hasta=f_br, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="cero_min")
    pon(D.foto(M / "brown.jpg", 820, seed=15), 540, 620, f_br, 2, rot=1, sonido=PAPEL, nombre="brown_juega")
    pon(C.sello("7 DE 7 PARTIDOS", 100, rot=-5, seed=5), 540, 1090, T(2, "todos"), 2, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="siete")

    # 3 · Final contra Alemania, en el Azteca. Minuto 23: tiro libre, sale Schumacher... y Brown la mete de cabeza.
    f_sch = T(3, "Schumacher")
    pon(D.foto(M / "azteca_1986.jpg", 560, caja=(600, 0, 2900, 2198), seed=16), 540, 660, ini[3], 3, hasta=T(3, "Tiro"),
        rot=1, sonido=PAPEL, nombre="azteca")
    pon(tira("FINAL · ARGENTINA vs ALEMANIA", 42, fondo=ROJO), 540, 230, ini[3] + 0.1, 3, hasta=T(3, "Tiro"), rot=-1.5,
        nombre="final")
    pon(C.sello("MINUTO 23", 110, rot=-6, seed=6), 540, 1080, T(3, "Minuto"), 3, hasta=T(3, "Tiro"), entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="min23")
    # 28/11 (usuario: "poné el gol, el video"): final.mp4 (Football Flashback), recortado sin logo ni marcador como
    # en el capítulo 8 (FREC). Hasta "de cabeza" a velocidad normal; después la repetición lenta y la foto.
    FIN, FREC, GOL = M / "fuentes/final.mp4", (520, 150, 1920, 960), 120.9      # cabezazo 120.4-120.6, red 121.3
    t_a, t_b = T(3, "Tiro"), T(3, "cabeza") + 0.15
    vid = dict(img=None, x=540, y=700, rot=0.0, entrada="corte", dura=0.01, sonido=False, fijo=True)
    E.append(dict(vid, t=t_a, hasta=t_b, video=(FIN, GOL - (t_b - t_a), 1.0, FREC, 1040), vdur=t_b - t_a + 0.3,
                  nombre="clip_tiro_libre"))
    pon(tira("SALE SCHUMACHER", 44), 540, 250, T(3, "Sale"), 3, hasta=t_b, rot=1, nombre="sale_schumacher")
    f_lento = t_b + 2.2
    E.append(dict(vid, t=t_b, hasta=f_lento, video=(FIN, 120.05, 0.5, FREC, 1040), vdur=f_lento - t_b + 0.3,
                  nombre="clip_cabezazo_lento"))
    pon(tira("BROWN · DE CABEZA", 50, fondo=ROJO), 540, 250, t_b, 3, hasta=ini[4], rot=-1.5, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="brown_cabeza_tira")
    sacudones.append((t_b, 3.5))
    pon(D.foto(M / "brown_cabezazo_final.jpg", 700, caja=(250, 0, 1350, 957), seed=18), 540, 640, f_lento, 3,
        hasta=ini[5], rot=1.5, entrada="golpe", dura=0.12, sonido=SELLO, nombre="cabezazo")

    # 4 · El único gol de su vida en la selección. En una final del mundo.
    pon(D.titulo("1 - 0", 170), 540, 1080, ini[4], 4, entrada="golpe", dura=0.12, sonido=SELLO, nombre="uno_cero")
    pon(tira("SU ÚNICO GOL EN LA SELECCIÓN", 44, fondo=ROJO), 540, 200, T(4, "único"), 4, rot=-1.5, nombre="unico")

    # 5 · Pero en un choque con un alemán, se disloca el hombro. No podía estirar el brazo.
    # 28/11 (usuario): nada de la foto con el agujero acá (pasa DESPUÉS). Video real de la final completa: el choque no
    # se ve (la TV enfocaba al árbitro), pero sí Brown en el piso y después con el médico agarrándose el hombro.
    FC, FCR = M / "fuentes/final_completo.mp4", (262, 205, 1658, 1080)     # sin columnas, reloj ni logo de FIFA TV
    f_no, f_el = T(5, "No"), T(6, "él")
    E.append(dict(vid, t=ini[5], hasta=f_no, video=(FC, 3235.0, 1.0, FCR, 1040), vdur=f_no - ini[5] + 0.3,
                  nombre="clip_brown_piso"))
    E.append(dict(vid, t=f_no, hasta=f_el, video=(FC, 3296.0, 1.0, FCR, 1040), vdur=f_el - f_no + 0.3,
                  nombre="clip_brown_hombro"))
    E.append(dict(vid, t=f_el, hasta=ini[7], video=(FC, 3310.0, 0.8, FCR, 1040), vdur=ini[7] - f_el + 0.3,
                  nombre="clip_brown_primerplano"))
    pon(C.sello("HOMBRO DISLOCADO", 90, rot=-6, seed=7), 540, 230, T(5, "disloca"), 5, hasta=ini[6],
        entrada="golpe", dura=0.12, sonido=SELLO, nombre="sello_hombro")
    sacudones.append((T(5, "disloca") + 0.12, 2.5))

    # 6 · Cualquiera pedía el cambio. Él no.   (silencio)
    pon(tira("CUALQUIERA PEDÍA EL CAMBIO", 46), 540, 200, ini[6], 6, rot=1.5, nombre="cambio")
    pon(C.sello("ÉL NO", 200, rot=-8, seed=8), 540, 990, T(6, "no"), 6, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="el_no")

    # 7 · Con los dientes le hizo un agujero a la camiseta, metió el dedo para sostener el brazo... y siguió jugando.
    #     animación de papel (mordida) -> foto real ampliada: el dedo en el agujero -> foto completa
    f_met, f_sig = T(7, "metió"), T(7, "siguió")
    bites = [T(7, "dientes") + 0.05, T(7, "agujero"), T(7, "camiseta") + 0.1]
    E.append(dict(img=None, fn=mordida(ini[7], bites, bites[-1] + 0.2), x=540, y=700, t=ini[7], hasta=f_met + 0.05,
                  entrada="corte", dura=0.01, sonido=False, nombre="mordida"))
    for k, b in enumerate(bites):
        E.append(dict(img=Image.new("RGBA", (2, 2)), x=0, y=0, t=b - 0.05, hasta=b, entrada="corte", dura=0.01,
                      sonido={"archivo": str(RASGA), "vol": 0.55, "dur": 0.7}, nombre=f"rasga{k}", fijo=True))
    caja = (150, 330, 340, 500)                                  # la mano y el dedo en el agujero (foto real)
    pon(D.foto(BROWN, 760, caja=caja, seed=43), 540, 620, f_met, 7, hasta=f_sig, rot=-1, entrada="golpe",
        dura=0.12, sonido=PAPEL, nombre="dedo_foto")
    ax, ay = D.en_foto(540, 620, caja, 760, *AGUJERO)
    pon(D.circulo(200, 240, seed=4), ax, ay - 30, T(7, "dedo"), 7, hasta=f_sig, entrada="trazo", dura=0.35,
        nombre="circulo_agujero")
    pon(tira("EL DEDO EN LA CAMISETA", 50, fondo=ROJO), 540, 1100, T(7, "dedo"), 7, hasta=f_sig, rot=-1.5,
        nombre="dedo")
    gancho(f_sig, ini[8], con_tira=False)
    pon(C.sello("SIGUIÓ JUGANDO", 100, rot=-6, seed=9), 540, 200, f_sig, 7, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="siguio")

    # 8 · Argentina ganó tres a dos. Campeón del mundo.
    pon(D.foto(M / "maradona_copa.jpg", 900, caja=(0, 0, 1550, 2000), seed=20), 540, 640, ini[8], 8, rot=1,
        sonido=PAPEL, nombre="copa")
    pon(D.titulo("3 - 2", 150), 540, 1080, ini[8] + 0.1, 8, entrada="golpe", dura=0.12, sonido=SELLO,
        nombre="tres_dos")
    pon(tira("CAMPEÓN DEL MUNDO", 54, fondo=ROJO), 540, 160, T(8, "Campeón"), 8, rot=-1.5, nombre="campeon")

    # 9 · El que llegó sin club, se fue campeón. Con el hombro roto... y el dedo en la camiseta.  -> loop al principio
    gancho(ini[9], DUR + 1, con_tira=False)
    ax, ay = D.en_foto(540, 640, (0, 0, 458, 669), 980, *AGUJERO)
    pon(D.circulo(150, 150, grosor=8, seed=5), ax, ay, T(9, "dedo"), 9, hasta=DUR + 1, entrada="trazo", dura=0.35,
        nombre="circulo_final")

    for e in E:                                                   # más grande (igual que el reel de la camiseta)
        if e.get("fn") or e.get("fijo"):
            continue
        k = min(R.ESCALA, 1040 / e["img"].width) if e["img"].width * R.ESCALA > 1040 else R.ESCALA
        e["img"] = e["img"].resize((int(e["img"].width * k), int(e["img"].height * k)), Image.LANCZOS)
        e["x"] = 540 + (e["x"] - 540) * R.ESCALA
        e["y"] = 700 + (e["y"] - 640) * R.ESCALA
        e["x"] = min(max(e["x"], e["img"].width / 2 + 12), R.ANCHO - e["img"].width / 2 - 12)
        e["mov"] = [(m[0], m[1], m[2] * R.ESCALA, m[3] * R.ESCALA, *m[4:]) for m in e.get("mov", ())]
    R.subtitulos(E, lin, CORRIGE)

    muda = P / "salida/reel_brown_mudo.mp4"
    base = Image.open(C.TEX / "papel_vox.png").convert("RGB").rotate(90, expand=True).resize((R.ANCHO, R.ALTO),
                                                                                            Image.LANCZOS)
    C.pila(muda, E, DUR, base=base.convert("RGBA"), sacudones=sacudones)
    cues = C.sonidos_de(E)
    R.mezcla(muda, cues, lin, DUR, P / "salida/reel_brown.mp4", corte=lin[6]["inicio"] + lin[6]["dur"] + 0.05,
             vuelve=lin[7]["inicio"], musica=MUSICA, vol=0.15)


if __name__ == "__main__":
    {"voz": R.voz, "render": render}[sys.argv[1]]()
