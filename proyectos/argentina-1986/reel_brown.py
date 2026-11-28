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
CORRIGE = {**R.CORRIGE, "Pasarela": "Passarella", "Pasarela,": "Passarella,", "pasarela.": "Passarella.",
           "86": "86"}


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
    BROWN = M / "brown_camiseta.jpg"                     # 458x669: la mano y el agujero a la altura de la panza
    AGUJERO = (240, 405)

    def gancho(t, hasta, con_tira=True):
        pon(D.foto(BROWN, 980, seed=7), 540, 640, t, 0, hasta=hasta, rot=-1.2, entrada="corte", nombre="gancho")
        if con_tira:
            pon(tira("JOSÉ LUIS «TATA» BROWN", 46, fondo=ROJO), 540, 130, t, 0, hasta=hasta, rot=-1.5,
                entrada="corte", nombre="nombre")

    # 0 · Este es José Luis Brown. Llegó al Mundial 86 sin club... y terminó jugando la final con el hombro dislocado.
    gancho(0.0, ini[1])
    pon(C.sello("SIN CLUB", 130, rot=-7, seed=3), 760, 300, T(0, "sin"), 0, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="sin_club")
    pon(tira("HOMBRO DISLOCADO", 54, fondo=ROJO), 540, 1150, T(0, "hombro"), 0, rot=1.5, nombre="dislocado")

    # 1 · Una lesión en la rodilla lo había dejado sin equipo. Pero Bilardo lo llevó igual: de suplente de Passarella.
    f_bil = T(1, "Bilardo")
    pon(D.foto(M / "brown.jpg", 820, seed=11), 540, 640, ini[1], 1, hasta=f_bil, rot=1.5, sonido=PAPEL,
        nombre="brown_italia")
    pon(tira("LESIÓN DE RODILLA", 50, fondo=ROJO), 540, 1110, T(1, "rodilla") - 0.1, 1, hasta=f_bil, rot=-1.5,
        nombre="rodilla")
    pon(D.foto(M / "eg_bilardo86.jpg", 640, caja=(4, 0, 546, 729), seed=12), 320, 560, f_bil, 1, rot=-2,
        sonido=PAPEL, nombre="bilardo")
    pon(tira("CARLOS BILARDO · DT", 34), 320, 920, f_bil + 0.2, 1, rot=1, nombre="bilardo_tira")
    pon(D.diario("Suplente de\nPassarella", 420, 58, resaltar=True, arriba="BROWN EN LA LISTA", seed=13), 790, 700,
        T(1, "suplente"), 1, rot=3, sonido=PAPEL, nombre="suplente")

    # 2 · En México, Passarella se enfermó y no jugó ni un minuto. Y Brown jugó todos los partidos.
    f_br = T(2, "Brown")
    pon(D.foto(M / "passarella_medicos86.jpg", 640, seed=14), 540, 620, ini[2], 2, hasta=f_br, rot=-1.5,
        sonido=PAPEL, nombre="passarella_medicos")
    pon(tira("PASSARELLA: ENFERMO", 50, fondo=ROJO), 540, 1080, T(2, "enfermó") - 0.1, 2, hasta=f_br, rot=1.5,
        nombre="enfermo")
    pon(C.sello("0 MINUTOS", 120, rot=-6, seed=4), 540, 250, T(2, "minuto"), 2, hasta=f_br, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="cero_min")
    pon(D.foto(M / "eg_brown.jpg", 640, caja=(150, 0, 1140, 852), seed=15), 540, 620, f_br, 2, rot=1,
        sonido=PAPEL, nombre="brown_juega")
    pon(C.sello("7 DE 7 PARTIDOS", 100, rot=-5, seed=5), 540, 1090, T(2, "todos"), 2, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="siete")

    # 3 · Final contra Alemania, en el Azteca. Minuto 23: tiro libre, sale Schumacher... y Brown la mete de cabeza.
    f_sch = T(3, "Schumacher")
    pon(D.foto(M / "azteca_1986.jpg", 560, caja=(600, 0, 2900, 2198), seed=16), 540, 660, ini[3], 3, hasta=f_sch,
        rot=1, sonido=PAPEL, nombre="azteca")
    pon(tira("FINAL · ARGENTINA vs ALEMANIA", 42, fondo=ROJO), 540, 230, ini[3] + 0.1, 3, hasta=f_sch, rot=-1.5,
        nombre="final")
    pon(C.sello("MINUTO 23", 110, rot=-6, seed=6), 540, 1080, T(3, "Minuto"), 3, hasta=f_sch, entrada="golpe",
        dura=0.12, sonido=SELLO, nombre="min23")
    f_cab = T(3, "cabeza") - 0.35
    pon(D.foto(M / "schumacher86.jpg", 640, caja=(150, 0, 1152, 768), seed=17), 540, 640, f_sch, 3, hasta=f_cab,
        rot=-1.5, sonido=PAPEL, nombre="schumacher")
    pon(tira("SCHUMACHER · ARQUERO DE ALEMANIA", 38), 540, 1060, f_sch + 0.2, 3, hasta=f_cab, rot=1,
        nombre="schumacher_tira")
    pon(D.foto(M / "brown_cabezazo_final.jpg", 700, caja=(250, 0, 1350, 957), seed=18), 540, 640, f_cab, 3,
        hasta=ini[5], rot=1.5, entrada="golpe", dura=0.12, sonido=SELLO, nombre="cabezazo")
    sacudones.append((f_cab + 0.12, 3.5))

    # 4 · El único gol de su vida en la selección. En una final del mundo.
    pon(D.titulo("1 - 0", 170), 540, 1080, ini[4], 4, entrada="golpe", dura=0.12, sonido=SELLO, nombre="uno_cero")
    pon(tira("SU ÚNICO GOL EN LA SELECCIÓN", 44, fondo=ROJO), 540, 200, T(4, "único"), 4, rot=-1.5, nombre="unico")

    # 5 · Pero en un choque con un alemán, se disloca el hombro. No podía estirar el brazo.
    caja = (0, 150, 458, 520)                                     # torso: el hombro derecho (a la izquierda)
    pon(D.foto(BROWN, 760, caja=caja, seed=19), 540, 640, ini[5], 5, hasta=ini[7], rot=-1, sonido=PAPEL,
        nombre="torso")
    hx, hy = D.en_foto(540, 640, caja, 760, 150, 312)
    pon(D.circulo(260, 260, seed=3), hx, hy, T(5, "hombro"), 5, hasta=ini[7], entrada="trazo", dura=0.35,
        nombre="circulo_hombro")
    pon(C.sello("HOMBRO DISLOCADO", 90, rot=-6, seed=7), 540, 230, T(5, "disloca"), 5, hasta=ini[6],
        entrada="golpe", dura=0.12, sonido=SELLO, nombre="sello_hombro")
    sacudones.append((T(5, "disloca") + 0.12, 2.5))

    # 6 · Cualquiera pedía el cambio. Él no.   (silencio)
    pon(tira("CUALQUIERA PEDÍA EL CAMBIO", 46), 540, 200, ini[6], 6, rot=1.5, nombre="cambio")
    pon(C.sello("ÉL NO", 200, rot=-8, seed=8), 540, 990, T(6, "no"), 6, entrada="golpe", dura=0.12,
        sonido=SELLO, nombre="el_no")

    # 7 · Con los dientes le hizo un agujero a la camiseta, metió el dedo para sostener el brazo... y siguió jugando.
    gancho(ini[7], ini[8], con_tira=False)
    ax, ay = D.en_foto(540, 640, (0, 0, 458, 669), 980, *AGUJERO)
    pon(D.circulo(150, 150, grosor=8, seed=4), ax, ay, T(7, "agujero"), 7, entrada="trazo", dura=0.35,
        nombre="circulo_agujero")
    pon(tira("EL DEDO EN LA CAMISETA", 50, fondo=ROJO), 540, 1150, T(7, "dedo"), 7, rot=-1.5, nombre="dedo")
    pon(C.sello("SIGUIÓ JUGANDO", 100, rot=-6, seed=9), 540, 200, T(7, "siguió"), 7, entrada="golpe", dura=0.12,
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
