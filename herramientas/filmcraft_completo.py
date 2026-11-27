"""FilmCraft del video COMPLETO de Argentina 86 (para tomar notas / editar a mano), desde los manifiestos .sala.json.

    /usr/bin/python3 herramientas/filmcraft_completo.py [--forzar]

V1 una pieza por clip (intro, placas, pNN_x) con su nombre · A1 voz · A2 música · A3 efectos (stems de cada capítulo).
Salida: salida/argentina-1986_completo.fcproj (no pisa sin --forzar).
"""
import json
import sys
from pathlib import Path

import filmcraft as F

P = F.RAIZ / "proyectos/argentina-1986"
G = P / "salida/graficos"
CORTES = ["intro_1986_mezcla_80s_a2"] + [f"parte{n}_carpeta" for n in range(2, 11)]


def main(forzar=False):
    destino = P / "salida/argentina-1986_completo.fcproj"
    if destino.exists() and not forzar:
        sys.exit(f"{destino.name} ya existe: --forzar para rehacerlo")
    planes, medios, t = [], [], 0.0
    for c in CORTES:
        d = json.loads((G / f"{c}.sala.json").read_text())
        for p in d["piezas"]:
            planes.append((str(G / f"{p['nombre']}.mp4"), "V1", t + p["inicio"], p["dur"], True))
        for pista, k in (("A1", "voz"), ("A2", "mus"), ("A3", "sfx")):
            planes.append((str(P / d["stems"][k].split("argentina-1986/")[-1]) if d["stems"][k].startswith("/")
                           else str(P / d["stems"][k]), pista, t, d["dur"], False))
        planes.append(("MARCA", d.get("titulo") or "Intro", t, 0, None))
        t += d["dur"]
    for f, *_ in planes:
        if f != "MARCA" and f not in medios:
            medios.append(f)
    res = F._run([{"id": "file.import", "params": {"paths": medios}},
                  {"id": "file.newSequence", "params": {"name": "Argentina 86 completo", "width": 1920, "height": 1080,
                                                        "fps": 30, "video": 1, "audio": 3}}], guardar=destino)
    if res[0]["errors"]:
        sys.exit(f"no pudo importar: {res[0]['errors']}")
    item = dict(zip(medios, res[0]["items"]))
    pasos = []
    for f, pista, ini, dur, video in planes:
        if f == "MARCA":
            continue
        p = {"item": item[f], "track": pista, "seconds": round(ini, 4), "insert": False,
             "duration": {"seconds": round(dur, 4)}}
        p["audio" if video else "video"] = False
        pasos.append({"id": "timeline.place", "params": p})
    for pista, nombre in (("V1", "Video (piezas)"), ("A1", "Voz"), ("A2", "Música"), ("A3", "Efectos")):
        pasos.append({"id": "timeline.setTrack", "params": {"track": pista, "name": nombre}})
    F._run(pasos, proyecto=destino, guardar=destino)
    print(f"{destino}  ({t:.1f} s, {sum(1 for x in planes if x[4])} piezas)")
    return destino


if __name__ == "__main__":
    main("--forzar" in sys.argv)
