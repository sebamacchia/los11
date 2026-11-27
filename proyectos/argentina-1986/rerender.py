import sys
sys.path.insert(0, "/Users/mac/dev/los11/herramientas")
from concurrent.futures import ProcessPoolExecutor
import carpeta_doc as cd

def uno(args):
    cap, n = args
    lista = {"": cd.ESCENAS, "--cap2": cd.CAPITULO2, "--cap3": cd.CAPITULO3, "--cap4": cd.CAPITULO4,
             "--cap5": cd.CAPITULO5, "--cap6": cd.CAPITULO6, "--cap7": cd.CAPITULO7, "--cap8": cd.CAPITULO8,
             "--cap9": cd.CAPITULO9}[cap]
    s, cam = lista[n - 1]()
    return s.render(capas=False, camara=cam)

if __name__ == "__main__":
    trabajos = []
    for arg in sys.argv[1:]:          # "cap:1,2,3"  ("" = capítulo 1)
        cap, ns = arg.split(":")
        trabajos += [(cap, int(n)) for n in ns.split(",")]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(uno, trabajos):
            print(r, flush=True)
