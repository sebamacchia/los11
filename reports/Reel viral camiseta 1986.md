# Reel viral: la camiseta azul de 1986 (Shorts, Reels y TikTok)

Investigación del 28/11 para el primer reel de LOS 11, sacado del video de Argentina 86.

## Qué premian las tres plataformas

| Plataforma | Señal principal | Qué hacer |
|---|---|---|
| YouTube Shorts | "Viewed vs swiped away" (en Studio: "cuántos eligieron verlo"). Se habla de un 70 % o más visto para que se vuelva viral; 50/50 es lo normal. Después, el % promedio visto, que puede superar el 100 % con loop | Que el primer cuadro y la primera frase frenen el pulgar. Se decide en menos de un segundo |
| Instagram Reels | Tiempo visto, **envíos por alcance** (cuánta gente lo manda por DM) y likes por alcance. Mosseri, enero 2025. Contenido original, sin marca de agua de TikTok | Un dato que la gente quiera mandarle a un amigo ("mirá esto") |
| TikTok | Tasa de finalización y re-vistas (loop). Primero lo prueba con los seguidores | Que el final empalme con el principio y se vea dos veces sin darse cuenta |

Los números exactos salen de blogs de herramientas y no coinciden entre sí. Lo que sí coincide en todos: **hook en el primer segundo, finalización, loop, subtítulos quemados (alrededor del 70 % lo ve sin sonido) y cambio visual cada 2-4 s**.

**Duración.** No hay una ganadora clara: un estudio da 11-20 s y otro 50-60 s para historias. La duración explica casi nada (R² 0,028); lo que importa es la estructura. Para una historia con remate: **45-55 s**, debajo del minuto.

## Riesgos propios de LOS 11

- **Content ID:** los Shorts de 1 a 3 min con un reclamo activo se bloquean siempre. Por eso el reel va **sin video de la transmisión FIFA y por debajo de 60 s**: estilo CARPETA con fotos recortadas, que ya es nuestro.
- **El tema "camisetas" rinde poco solo** (ver `Ideas virales próximo video.md`: 64 mil vistas un video de camisetas). Hay que contarlo como **plata + improvisación + Maradona**: "la camiseta más cara de la historia se compró en un negocio de ropa".
- **Datos que no coinciden entre fuentes:** cuántas compraron (2, 22 o 38) y la frase exacta de Diego ("con esta le ganamos" / "le vamos a ganar"). En el reel no se dice el número de camisetas. La subasta sí es firme: US$ 9,3 millones, Sotheby's, mayo de 2022, récord de un objeto deportivo.

## Guion propuesto (unos 130 palabras, unos 50 s, con loop)

El final termina en "...por una camiseta que" y el principio arranca en "la compraron en un negocio de ropa". Al repetirse, la frase se lee de corrido.

| # | Narración | Pantalla |
|---|---|---|
| 1 (0-3 s) | La compraron en un negocio de ropa. Tres días antes del partido más famoso de la historia. | Camiseta azul con el 10 plateado sobre la carpeta, texto grande: **"¿Cuánto vale hoy?"** |
| 2 | México, mil novecientos ochenta y seis. Cuartos de final contra Inglaterra, que juega de blanco. Argentina tiene que ir de azul. | Sello 1986, Inglaterra vs Argentina |
| 3 | Pero la azul era de algodón grueso. Con el calor de México pesaba una tonelada. | Camiseta empapada, gotas, termómetro |
| 4 | La marca dice que no llega. Bilardo manda a Rubén Moschella a recorrer los negocios del DF. | Mapa del DF con la línea punteada, vidriera |
| 5 | Vuelve con dos modelos. Diego agarra una y dice: "Con esta le ganamos a Inglaterra." | Las dos camisetas, mano que elige |
| 6 | Les cosen el escudo a mano. Y les planchan números plateados... de fútbol americano. | Plancha, números que brillan |
| 7 | Con esa camiseta hizo la mano de Dios. Y cuatro minutos después, el gol del siglo. | Fotos recortadas de los dos goles, sin video |
| 8 | Al final se la cambió a un inglés, Steve Hodge. Hodge la guardó treinta y seis años. | `hodge_camiseta.jpg` |
| 9 | En dos mil veintidós la subastó. *(silencio)* Nueve millones trescientos mil dólares. | `sothebys.jpg`, martillo, cifra que sube |
| 10 | Por una camiseta que... | Vuelve al primer cuadro → loop |

**Otros hooks para probar** (uno distinto por plataforma, o subirlo de nuevo a la semana):

- B: "La camiseta más cara de la historia del deporte... costó casi nada."
- C: "Argentina casi juega contra Inglaterra con la camiseta equivocada."

## Producción

- 1080×1920, 30 fps, estilo CARPETA (`carpeta.py`) con la misma voz del narrador. Texto grande palabra por palabra en el tercio central: abajo y a la derecha tapan los botones de la app.
- Música propia y baja. Silencio antes de la cifra. Sin canciones de moda (TikTok deja sumarlas desde la app al publicar, muy bajas, si se quiere).
- Cambio de imagen cada 2-3 s.

## Publicación

- Subirlo **nativo** a cada plataforma, el mismo archivo limpio, sin la marca de agua de TikTok en Instagram.
- YouTube: "video relacionado" → el video completo de Argentina 86. El short funciona como puerta al video largo.
- Texto que invite a comentar o mandar: "¿Sabías que se compró en un negocio? Mandáselo al que dice que sabe de Mundiales."
- Revisar en Studio a las 48 h el "viewed vs swiped". Si está por debajo del 60 %, subir el hook B.

## Fuentes

- [OutlierKit: Shorts algorithm en palabras de YouTube](https://outlierkit.com/resources/youtube-shorts-algorithm/) · [ContentMatch: viewed vs swiped](https://contentmatch.io/youtube-shorts-algorithm-viewed-vs-swiped-ratio-2026/) · [Gyre: conteo de vistas 2025](https://gyre.pro/blog/youtube-shorts-view-count-update-impact-strategy-what-to-do-next)
- [Buffer: algoritmo de Instagram](https://buffer.com/resources/instagram-algorithms/) · [SocialPilot: Reels 2026](https://www.socialpilot.co/blog/instagram-reels-algorithm)
- [Hootsuite: algoritmo de TikTok](https://blog.hootsuite.com/tikTok-algorithm/) · [Darkroom: TikTok 2026](https://www.darkroomagency.com/observatory/how-tiktok’s-algorithm-works-in-2026-and-15-tactics-to-go-viral)
- Duración: [quso.ai (108 mil Shorts)](https://quso.ai/research/youtube-shorts-length) · [Adobe Express](https://www.adobe.com/express/learn/blog/youtube-shorts-length-study) · [Toptal](https://www.toptal.com/creator/post/youtube-shorts-length)
- Historia: [El Gráfico](https://www.elgrafico.com.ar/articulo/1088/4944/1986-la-historia-de-la-camiseta-azul-contra-los-ingleses) · [beIN Sports](https://www.beinsports.com/es-us/football/copa-mundial-de-la-fifa-2026/articles/la-historia-de-las-playeras-improvisadas-de-argentina-en-m%C3%A9xico-86-que-se-convirtieron-en-leyenda-2026-06-03) · [iProfesional](https://www.iprofesional.com/recreo/294505-Historia-de-la-camiseta-Argentina-vs-Inglaterra-y-donde-esta-la-10-de-Maradona) · [NPR: subasta US$ 9,3 M](https://www.npr.org/2022/05/04/1096725190/maradona-hand-of-god-world-cup-shirt-auction) · [ESPN](https://www.espn.com/soccer/story/37628109/)
