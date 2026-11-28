"""REEL vertical (Shorts / Reels / TikTok): la camiseta azul de 1986 (28/11).
Investigación: reports/Reel viral camiseta 1986.md. Hook + loop: termina en "...dólares. Por eso..." y vuelve a
"esta es la camiseta más cara de la historia del deporte" (28/11, pedido del usuario: intro clara, que se sepa de
qué camiseta se habla). 1080x1920, estilo CARPETA (motor de herramientas/carpeta.py y carpeta_doc.py),
subtítulos grandes quemados (casi todos lo ven sin sonido), sin video de la transmisión (Content ID en Shorts).

  herramientas/.venv/bin/python proyectos/argentina-1986/reel_camiseta.py voz      # voz + tiempos de palabra
  herramientas/.venv/bin/python proyectos/argentina-1986/reel_camiseta.py render   # -> salida/reel_camiseta.mp4
"""
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "herramientas"))
P = RAIZ / "proyectos/argentina-1986"
TMP = P / "tmp_reel_camiseta"
WHISPER = RAIZ / ".cache/whisper/ggml-large-v3-turbo-q5_0.bin"

# (texto para la voz, pausa después en segundos). Números en letras.
LINEAS = [
    ("Esta es la camiseta más cara de la historia del deporte. La usó Maradona contra Inglaterra, en el Mundial "
     "ochenta y seis. Y la compraron... en un negocio de ropa.", 0.3),
    # 28/11 (usuario: "no se entiende... aclará"): de dónde sale la azul (Uruguay también fue de blanco) y por qué
    # hacía falta otra
    ("Contra Uruguay, que jugó de blanco, Argentina había usado su camiseta suplente: una azul, de algodón grueso. "
     "Con el calor de México... pesaba una tonelada.", 0.2),
    ("Y en cuartos venía Inglaterra, que también juega de blanco. Otra vez de azul... y no había tiempo de hacer "
     "camisetas nuevas.", 0.2),
    ("Entonces Bilardo manda a Rubén Moschella a recorrer los negocios de la Ciudad de México.", 0.2),
    ("Vuelve con dos modelos. Diego elige uno: «con esta le ganamos a Inglaterra».", 0.2),
    ("Les cosen el escudo. Y les planchan números plateados... de fútbol americano.", 0.2),
    ("Con esa camiseta, Diego hizo la mano de Dios. Y cuatro minutos después... el gol del siglo.", 0.25),
    ("Al final, se la cambió a un inglés: Steve Hodge. Que la guardó treinta y seis años.", 0.2),
    ("En dos mil veintidós, la subastó.", 0.95),          # silencio antes de la cifra
    ("Nueve millones trescientos mil dólares.", 0.45),
    ("Por eso...", 0.0),
]
INICIO = 0.15      # la voz arranca casi en el cuadro 0 (hook)
VEL = 1.08         # voz un poco más rápida (ritmo de short)


def dur(ruta):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(ruta)], capture_output=True, text=True).stdout)


def palabras(mp3, clave):
    """Tiempos por palabra con whisper local (cacheados)."""
    cache = RAIZ / ".cache/whisper_palabras" / f"reel_{clave}.json"
    if cache.exists():
        return json.load(open(cache))
    wav = TMP / f"{clave}_16k.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ar", "16000", "-ac", "1", str(wav)], check=True)
    subprocess.run(["whisper-cli", "-m", str(WHISPER), "-l", "es", "-ml", "1", "-oj", "-of", str(TMP / clave),
                    str(wav)], check=True, capture_output=True)
    j = json.load(open(TMP / f"{clave}.json"))
    out = []
    for s in j["transcription"]:                 # whisper corta en pedazos: sin espacio adelante = sigue la palabra
        t = s["text"]
        if not t.strip():
            continue
        a, b = s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000
        if out and not t.startswith(" ") and t.strip() not in ".,;:?!":
            out[-1]["p"] += t.strip()
            out[-1]["b"] = b
        elif out and t.strip() in ".,;:?!...":
            out[-1]["p"] += t.strip()
        else:
            out.append({"p": t.strip(), "a": a, "b": b})
    cache.parent.mkdir(exist_ok=True)
    json.dump(out, open(cache, "w"), ensure_ascii=False, indent=1)
    return out


def voz():
    import elevenlabs
    from armar import VOZ_POR_DEFECTO as V
    TMP.mkdir(exist_ok=True)
    t, linea = INICIO, []
    for i, (texto, pausa) in enumerate(LINEAS):
        orig = elevenlabs.voz(texto, V["voice_id"], V["model_id"], V["ajustes"])
        mp3 = TMP / f"{orig.stem}_x{VEL}.wav"
        if not mp3.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(orig), "-af", f"atempo={VEL}", "-ar", "44100",
                            str(mp3)], check=True)
        d = dur(mp3)
        ps = [{**p, "a": round(p["a"] + t, 3), "b": round(p["b"] + t, 3)} for p in palabras(mp3, mp3.stem)]
        linea.append({"n": i, "texto": texto, "archivo": str(mp3), "inicio": round(t, 3), "dur": round(d, 3),
                      "palabras": ps})
        print(f"{i:2d}  {t:6.2f}  {d:5.2f}  {texto[:60]}")
        t += d + pausa
    json.dump({"duracion": round(t + 0.2, 3), "lineas": linea}, open(TMP / "linea.json", "w"), ensure_ascii=False,
              indent=1)
    print(f"total {t:.2f} s")


# ─────────────────────────────── imagen ───────────────────────────────
ANCHO, ALTO = 1080, 1920
SUB_Y = 1475                       # subtítulos: abajo, pero arriba de los botones de la app (~1570)
ESCALA = 1.22                      # todo lo de arriba más grande (la primera versión dejaba media pantalla de papel)
MUSICA = RAIZ / "musica/m86_cap3_80s.mp3"
CORRIGE = {"Mochela": "Moschella", "9,300,000": "US$ 9.300.000", "86.": "86."}


def _motor():
    """carpeta.py / carpeta_doc.py en vertical (W y H se leen al dibujar)."""
    import carpeta as C
    C.W, C.H = ANCHO, ALTO
    import carpeta_doc as D
    D.W, D.H = ANCHO, ALTO
    D.usar_tema("crema")
    return C, D


def subtitulo(palabras, activa, tam=76):
    """Renglón de subtítulo: blanco con borde negro, la palabra que se dice en amarillo."""
    from PIL import Image, ImageDraw
    _, D = _motor()
    f = D.plex(tam, 800)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    esp = d0.textlength(" ", font=f) + 16           # el borde negro se come el espacio
    anchos = [d0.textlength(p, font=f) for p in palabras]
    renglones, r, w = [], [], 0
    for i, a in enumerate(anchos):                 # corta en renglones de hasta 960 px
        if r and w + esp + a > 960:
            renglones.append(r)
            r, w = [], 0
        w += (esp if r else 0) + a
        r.append(i)
    renglones.append(r)
    lh = int(tam * 1.18)
    im = Image.new("RGBA", (1000, lh * len(renglones) + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, r in enumerate(renglones):
        wr = sum(anchos[i] for i in r) + esp * (len(r) - 1)
        x = (im.width - wr) / 2
        for i in r:
            col = D.AMARILLO if i == activa else (255, 255, 255)
            d.text((x, 12 + k * lh), palabras[i], font=f, fill=col + (255,), stroke_width=9,
                   stroke_fill=(20, 18, 16, 255))
            x += anchos[i] + esp
    return im


def render():
    from PIL import Image
    C, D = _motor()
    M, COL = D.M, D.COL
    L = json.load(open(TMP / "linea.json"))
    lin = L["lineas"]
    DUR = L["duracion"]
    ini = [l["inicio"] for l in lin] + [DUR]
    E, sacudones = [], []

    def T(n, palabra, k=0):
        """Segundo en que el narrador dice `palabra` (k-ésima vez) en la línea n."""
        hits = [p["a"] for p in lin[n]["palabras"] if p["p"].lower().strip(".,;:«»").startswith(palabra.lower())]
        return hits[k]

    def pon(img, x, y, t, n, hasta=None, rot=0.0, entrada="aparece", dura=0.35, sonido=False, **kw):
        x = min(max(x, img.width / 2 + 16), ANCHO - img.width / 2 - 16) if img.width < ANCHO - 32 else x
        E.append(dict(img=img, x=x, y=y, t=t, rot=rot, entrada=entrada, dura=dura, sonido=sonido,
                      hasta=hasta if hasta is not None else ini[n + 1], **kw))

    PAPEL, SELLO = D.PAPEL, D.SELLO
    tira = D.etiqueta
    ROJO = D.ROJO

    def gancho(t, hasta):          # el cuadro del principio (y del final, para el loop)
        pon(D.foto(M / "camiseta_10_plateado.jpg", 860, caja=(300, 0, 1000, 800), seed=7), 540, 660, t, 0,
            hasta=hasta, rot=-1.5, entrada="corte", nombre="gancho")
        pon(tira("¿CUÁNTO VALE HOY?", 50, fondo=ROJO), 540, 150, t, 0, hasta=hasta, rot=-1.5, entrada="corte",
            nombre="pregunta")

    # 0 · Esta es la camiseta más cara de la historia del deporte. La usó Maradona contra Inglaterra, en el
    #     Mundial 86. Y la compraron... en un negocio de ropa.
    f_neg = T(0, "compraron")
    gancho(0.0, f_neg)
    pon(tira("DIEGO MARADONA · ARGENTINA vs INGLATERRA", 34), 540, 1150, T(0, "Maradona"), 0, hasta=f_neg, rot=1.5,
        nombre="diego_tira")
    pon(C.sello("MÉXICO 86", 120, rot=-6, seed=6), 780, 960, T(0, "Mundial"), 0, hasta=f_neg, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="mexico86")
    pon(D.sin_blanco(COL / "tienda.png", 640, seed=11), 540, 640, f_neg, 0, sonido=PAPEL, nombre="tienda")
    pon(tira("UN NEGOCIO DE ROPA", 54, fondo=ROJO), 540, 1080, T(0, "negocio"), 0, rot=-1.5, nombre="negocio_tira")

    # 1 · Contra Uruguay, que jugó de blanco, Argentina había usado su camiseta suplente: una azul, de algodón
    #     grueso. Con el calor de México... pesaba una tonelada.
    f_sup = T(1, "suplente")
    pon(D.foto(M / "gol_uruguay.jpg", 640, caja=(0, 60, 845, 546), seed=12), 540, 620, ini[1], 1, hasta=f_sup,
        rot=1, sonido=PAPEL, nombre="gol_uruguay")
    pon(tira("OCTAVOS · ARGENTINA vs URUGUAY", 40), 540, 250, ini[1] + 0.1, 1, hasta=f_sup, rot=-1.5,
        nombre="octavos")
    pon(tira("URUGUAY: DE BLANCO", 50, fondo=ROJO), 540, 1060, T(1, "blanco") - 0.1, 1, hasta=f_sup, rot=1.5,
        nombre="uruguay_blanco")
    f_cal = T(1, "calor")
    pon(D.foto(M / "congelados/uru_camiseta.png", 760, caja=(250, 110, 1150, 920), seed=15), 540, 620, f_sup, 1,
        hasta=f_cal, rot=1, sonido=PAPEL, nombre="camiseta_uruguay")
    pon(tira("SUPLENTE: AZUL", 50, fondo=ROJO), 540, 1060, f_sup + 0.1, 1, hasta=T(1, "algodón"), rot=-2,
        nombre="suplente")
    pon(tira("100 % ALGODÓN", 54, fondo=ROJO), 540, 1060, T(1, "algodón"), 1, hasta=f_cal, rot=-2, sonido=PAPEL,
        nombre="algodon")
    pon(D.sin_blanco(COL / "termometro.png", 860, seed=16), 280, 640, f_cal, 1, rot=-3, sonido=PAPEL,
        nombre="termometro")
    pon(tira("EL CALOR DE MÉXICO", 40, fondo=ROJO), 700, 240, f_cal + 0.2, 1, rot=2, nombre="calor")
    tp = T(1, "pesaba")
    pon(D.sin_blanco(COL / "pesa_ton.png", 420, seed=17), 720, -300, tp, 1, rot=-4, entrada="corte", dura=0.1,
        mov=[(tp, tp + 0.28, 0, 1080, "in", 0)], sonido=D.PESA, nombre="pesa")
    sacudones.append((tp + 0.28, 3.0))

    # 2 · Y en cuartos venía Inglaterra, que también juega de blanco. Otra vez de azul... y no había tiempo de
    #     hacer camisetas nuevas.
    f_otra = T(2, "Otra")
    pon(D.foto(COL / "ing_323.png", 760, caja=(733, 150, 1566, 960), seed=13), 540, 620, ini[2], 2, hasta=f_otra,
        rot=-1.5, sonido=PAPEL, nombre="ingles_blanco")
    pon(tira("CUARTOS DE FINAL · INGLATERRA", 40), 540, 250, ini[2] + 0.1, 2, hasta=f_otra, rot=1.5,
        nombre="cuartos")
    pon(tira("INGLATERRA: TAMBIÉN DE BLANCO", 44, fondo=ROJO), 540, 1060, T(2, "blanco") - 0.1, 2, hasta=f_otra,
        rot=-1, nombre="de_blanco")
    f_tiempo = T(2, "había")
    pon(D.sin_blanco(COL / "camiseta_lisa.png", 700, seed=14), 540, 640, f_otra, 2, hasta=f_tiempo,
        entrada="golpe", dura=0.15, sonido=PAPEL, nombre="otra_vez_azul")
    pon(tira("OTRA VEZ DE AZUL", 50, fondo=ROJO), 540, 1060, f_otra + 0.1, 2, hasta=f_tiempo, rot=1.5,
        nombre="tira_azul")
    pon(D.diario("«No llegamos\na tiempo»", 640, 64, resaltar=True, arriba="LA MARCA", seed=18), 540, 640,
        f_tiempo, 2, rot=-2, sonido=PAPEL, nombre="no_llega")
    pon(C.sello("SIN CAMISETAS", 110, rot=-6, seed=5), 540, 1000, T(2, "camisetas"), 2, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="sin_camisetas")

    # 3 · Entonces Bilardo manda a Rubén Moschella a recorrer los negocios de la Ciudad de México.
    f_rec = T(3, "recorrer")
    pon(D.foto(M / "eg_bilardo86.jpg", 700, caja=(4, 0, 546, 729), seed=19), 330, 540, ini[3], 3, hasta=f_rec,
        rot=-1.5, sonido=PAPEL, nombre="bilardo")
    pon(tira("CARLOS BILARDO · DT", 34), 330, 930, ini[3] + 0.2, 3, hasta=f_rec, rot=1, nombre="bilardo_tira")
    pon(D.diario("Rubén\nMoschella", 420, 58, resaltar=True, arriba="COLABORADOR DE BILARDO", seed=20), 790, 700,
        T(3, "Rubén"), 3, hasta=f_rec, rot=3, sonido=PAPEL, nombre="moschella")
    pon(tira("MISIÓN: CONSEGUIR CAMISETAS", 38, fondo=ROJO), 540, 1090, T(3, "Rubén") + 0.5, 3, hasta=f_rec,
        rot=-1.5, nombre="mision")
    calles = [("df86_calle1.jpg", (0, 16, 529, 721), 300, 560, 600, 0.0, -2),
              ("df86_calle3.jpg", (0, 8, 823, 528), 770, 380, 330, 0.45, 2),
              ("df86_calle2.jpg", (0, 3, 817, 539), 770, 820, 330, 0.9, -1.5)]
    for k, (f, caja, x, y, al, dt, r) in enumerate(calles):
        pon(D.foto(M / f, al, caja=caja, seed=21 + k), x, y, f_rec + dt, 3, rot=r, sonido=PAPEL, nombre=f"calle{k}")
    pon(tira("CIUDAD DE MÉXICO · 1986", 40), 540, 1110, T(3, "Ciudad"), 3, rot=1, nombre="cdmx")

    # 4 · Vuelve con dos modelos. Diego agarra uno y dice: «con esta le ganamos a Inglaterra».
    f_cita = T(4, "con", 1)
    pon(D.sin_blanco(COL / "camiseta_modelo1.png", 430, seed=22), 290, 520, T(4, "dos"), 4, rot=-4, sonido=PAPEL,
        nombre="modelo1")
    pon(tira("MODELO 1", 34), 290, 800, T(4, "dos") + 0.1, 4, rot=1, nombre="modelo1_tira")
    pon(D.sin_blanco(COL / "camiseta_lisa.png", 430, seed=23), 790, 540, T(4, "modelos"), 4, rot=3, sonido=PAPEL,
        nombre="modelo2")
    pon(tira("MODELO 2", 34), 790, 820, T(4, "modelos") + 0.1, 4, rot=-1, nombre="modelo2_tira")
    pon(D.circulo(470, 500, seed=9), 790, 540, T(4, "elige"), 4, entrada="trazo", dura=0.4, nombre="elige")
    pon(D.diario("«Con esta le ganamos\na Inglaterra»", 820, 58, resaltar=True, arriba="MARADONA", seed=24), 540,
        1040, f_cita - 0.1, 4, rot=-1.5, sonido=PAPEL, nombre="cita_diego")

    # 5 · Les cosen el escudo. Y les planchan números plateados... de los de fútbol americano.
    f_num = T(5, "planchan")
    pon(D.foto(COL / "ing_229.5.png", 640, caja=(700, 120, 1500, 760), seed=25), 540, 600, ini[5], 5, hasta=f_num,
        rot=-1, nombre="escudo_foto")
    pon(D.circulo(170, 170, grosor=8, seed=10), 600, 510, T(5, "escudo"), 5, hasta=f_num, entrada="trazo", dura=0.3,
        nombre="circulo_escudo")
    pon(D.sin_blanco(COL / "aguja.png", 380, seed=26), 860, 960, T(5, "cosen"), 5, hasta=f_num, rot=-8,
        sonido=PAPEL, nombre="aguja")
    f_fa = T(5, "fútbol")
    pon(D.foto(COL / "ing_365.5.png", 640, caja=(250, 130, 1150, 780), seed=27), 540, 620, f_num, 5, hasta=f_fa,
        rot=1, nombre="numero_foto")
    pon(D.sin_blanco(COL / "plancha.png", 300, seed=28), 780, 250, f_num, 5, hasta=f_fa, rot=-4, sonido=D.VAPOR,
        mov=[(f_num + 0.1, f_num + 0.6, -160, 40, "s", 0), (f_num + 0.6, f_num + 1.1, 160, -40, "s", 0)],
        nombre="plancha")
    pon(tira("NÚMEROS PLATEADOS", 48, fondo=ROJO), 540, 1080, T(5, "plateados"), 5, hasta=f_fa, rot=-1.5,
        nombre="plateados")
    pon(D.foto(COL / "ing_365.5.png", 380, caja=(250, 130, 1150, 780), seed=29), 290, 620, f_fa, 5, rot=-2,
        nombre="numero_chico")
    pon(D.titulo("=", 160, resaltar=False), 545, 600, f_fa + 0.15, 5, nombre="igual")
    pon(D.sin_blanco(COL / "futbol_americano.png", 760, seed=30), 820, 640, f_fa + 0.25, 5, rot=2, sonido=PAPEL,
        nombre="futbol_americano")

    # 6 · Con esa camiseta, Diego hizo la mano de Dios. Y cuatro minutos después... el gol del siglo.
    f_gol = T(6, "el")
    pon(D.foto(M / "mano_dios.jpg", 980, caja=(0, 0, 2964, 3400), seed=31), 540, 640, ini[6], 6, hasta=f_gol,
        rot=-1, sonido=PAPEL, nombre="mano_de_dios")
    pon(tira("LA MANO DE DIOS", 54, fondo=ROJO), 540, 1150, T(6, "mano"), 6, hasta=f_gol, rot=1.5,
        nombre="mano_tira")
    pon(C.sello("4 MINUTOS DESPUÉS", 74, rot=-5, seed=8), 540, 230, T(6, "cuatro"), 6, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="cuatro_min")
    pon(D.foto(M / "eludiendo_shilton.jpg", 600, caja=(120, 0, 1140, 741), seed=32), 540, 680, f_gol, 6, rot=1.5,
        sonido=PAPEL, nombre="gol_del_siglo")
    pon(tira("EL GOL DEL SIGLO", 54, fondo=ROJO), 540, 1080, T(6, "siglo") - 0.2, 6, rot=-1.5, nombre="siglo_tira")

    # 7 · Al final, se la cambió a un inglés: Steve Hodge. Que la guardó treinta y seis años.
    f_st = T(7, "Steve")
    pon(D.foto(M / "diego_festejo_inglaterra.png", 620, seed=33), 540, 620, ini[7], 7, hasta=f_st, rot=-1,
        sonido=PAPEL, nombre="festejo")
    pon(tira("ARGENTINA 2 · INGLATERRA 1", 44), 540, 1040, ini[7] + 0.2, 7, hasta=f_st, rot=1.5, nombre="resultado")
    f_gu = T(7, "guardó")
    pon(D.foto(M / "hodge_camiseta.jpg", 900, seed=34), 540, 640, f_st, 7, hasta=f_gu, rot=1.5, sonido=PAPEL,
        nombre="hodge")
    pon(tira("STEVE HODGE · INGLATERRA", 44, fondo=ROJO), 540, 1150, f_st + 0.15, 7, hasta=f_gu, rot=-1,
        nombre="hodge_tira")
    pon(D.foto(M / "hodge_camiseta2.jpg", 900, caja=(0, 120, 803, 1170), seed=35), 540, 660, f_gu, 7, rot=-1,
        sonido=PAPEL, nombre="hodge_guarda")
    pon(C.sello("36 AÑOS", 140, rot=-7, seed=9), 760, 260, T(7, "36"), 7, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="treinta_y_seis")

    # 8 · En dos mil veintidós, la subastó.   (silencio)
    pon(D.foto(M / "sothebys.jpg", 900, caja=(23, 300, 1944, 2592), seed=36), 540, 640, ini[8], 8, rot=1,
        sonido=PAPEL, nombre="sothebys")
    pon(tira("SOTHEBY'S · 2022", 50, fondo=ROJO), 540, 1150, T(8, "2022"), 8, rot=-1.5, nombre="sothebys_tira")
    pon(C.sello("SUBASTA", 150, rot=-6, seed=10), 540, 280, T(8, "subastó"), 8, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="subasta")

    # 9 · Nueve millones trescientos mil dólares.
    pon(D.foto(M / "camiseta_10_plateado.jpg", 560, caja=(300, 0, 1000, 800), seed=37), 540, 440, ini[9], 9,
        rot=2, sonido=PAPEL, nombre="camiseta_cara")
    pon(D.titulo("US$ 9.300.000", 128), 540, 860, ini[9] + 0.05, 9, entrada="golpe", dura=0.12, sonido=SELLO,
        nombre="cifra")
    sacudones.append((ini[9] + 0.15, 4.0))
    pon(tira("RÉCORD: LA CAMISETA MÁS CARA DEL DEPORTE", 34, fondo=ROJO), 540, 1080, ini[9] + 1.1, 9, rot=1,
        nombre="record")

    # 10 · Por eso...   -> vuelve al cuadro del principio (loop: "...esta es la camiseta más cara")
    gancho(ini[10], DUR + 1)

    # todo más grande, alrededor del centro de la zona de imagen (sin salirse de los costados)
    for e in E:
        k = min(ESCALA, 1040 / e["img"].width) if e["img"].width * ESCALA > 1040 else ESCALA
        e["img"] = e["img"].resize((int(e["img"].width * k), int(e["img"].height * k)), Image.LANCZOS)
        e["x"] = 540 + (e["x"] - 540) * ESCALA
        e["y"] = 700 + (e["y"] - 640) * ESCALA
        e["x"] = min(max(e["x"], e["img"].width / 2 + 12), ANCHO - e["img"].width / 2 - 12)
        e["mov"] = [(m[0], m[1], m[2] * ESCALA, m[3] * ESCALA, *m[4:]) for m in e.get("mov", ())]

    # subtítulos: de a 3 palabras (corta en el punto), la que se dice en amarillo
    for l in lin:
        ps = [dict(p, p=CORRIGE.get(p["p"], p["p"])) for p in l["palabras"]]
        grupos, g = [], []
        for p in ps:
            g.append(p)
            if len(g) == 3 or p["p"][-1] in ".,:?" or p["p"].endswith("..."):
                grupos.append(g)
                g = []
        if g:
            grupos.append(g)
        for gi, g in enumerate(grupos):
            fin_g = grupos[gi + 1][0]["a"] if gi + 1 < len(grupos) else g[-1]["b"] + 0.35
            for k, p in enumerate(g):
                fin = g[k + 1]["a"] if k + 1 < len(g) else fin_g
                E.append(dict(img=subtitulo([q["p"] for q in g], k), x=540, y=SUB_Y, t=p["a"], hasta=fin,
                              entrada="corte", dura=0.01, sonido=False, nombre="sub"))

    muda = P / "salida/reel_camiseta_mudo.mp4"
    base = Image.open(C.TEX / "papel_vox.png").convert("RGB").rotate(90, expand=True).resize((ANCHO, ALTO),
                                                                                            Image.LANCZOS)
    C.pila(muda, E, DUR, base=base.convert("RGBA"), sacudones=sacudones)
    cues = C.sonidos_de(E)
    json.dump(cues, open(TMP / "sonidos.json", "w"), indent=1)
    mezcla(muda, cues, lin, DUR)


def mezcla(muda, cues, lin, DUR):
    """Voz + efectos + música (baja, se corta antes de la cifra y vuelve con el golpe), a -14 LUFS."""
    salida = P / "salida/reel_camiseta.mp4"
    corte, vuelve = lin[8]["inicio"] + lin[8]["dur"] + 0.05, lin[9]["inicio"]
    ins, fil = ["-i", str(muda)], []
    pistas = [(l["archivo"], l["inicio"], 0, 30, 1.0) for l in lin]
    pistas += [(c["archivo"], c["en"], c["desde"], c["dur"], c["vol"]) for c in cues]
    pistas += [(str(MUSICA), 0.0, 0.0, corte, 0.16), (str(MUSICA), vuelve, vuelve, DUR - vuelve + 1, 0.2)]
    for i, (ruta, en, desde, d, vol) in enumerate(pistas, 1):
        ins += ["-i", ruta]
        ms = int(en * 1000)
        fil.append(f"[{i}:a]atrim={desde}:{desde + d},asetpts=PTS-STARTPTS,afade=t=out:st={max(0, d - 0.25)}:d=0.25,"
                   f"volume={vol},adelay={ms}|{ms},aformat=channel_layouts=stereo:sample_rates=48000[a{i}]")
    n = len(pistas)
    fil.append("".join(f"[a{i}]" for i in range(1, n + 1)) +
               f"amix=inputs={n}:normalize=0:duration=longest,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=9[mix]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fil), "-map", "0:v",
                    "-map", "[mix]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    str(salida)], check=True)
    print(salida)


if __name__ == "__main__":
    {"voz": voz, "render": render}[sys.argv[1]]()
