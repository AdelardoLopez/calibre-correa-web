#!/usr/bin/env python3
"""Genera guia-orient-bambino-v5-vs-hamilton-khaki-field.html (idempotente) y la enlaza en sitemap, guías y footer."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = "https://calibre-correa.adelardo.workers.dev"
SLUG = "guia-orient-bambino-v5-vs-hamilton-khaki-field.html"
URL = f"{BASE}/{SLUG[:-5]}"
PREV = "guia-seiko-5-sports-vs-seiko-presage-srpb41"
PREV_LABEL = "Guía: Seiko 5 vs Presage"
TITLE = "Orient Bambino V5 vs Hamilton Khaki Field Mechanical"
DESC = "Orient Bambino V5 (220 €, automático, 30 m) frente a Hamilton Khaki Field Mechanical (575 €, cuerda manual, 80 h, zafiro). Datos del catálogo."
ROWS = [
 ("Precio","220 €","575 €"),
 ("Movimiento","Automático Orient Calibre F6724 (con cuerda manual y parada de segundero)","Manual (cuerda a mano) Hamilton Calibre H-50"),
 ("Reserva de marcha","40 horas aprox.","80 horas"),
 ("Diámetro de caja","40,5 mm","38 mm"),
 ("Grosor","12 mm","9,5 mm"),
 ("Resistencia al agua","30 m","50 m"),
 ("Cristal","Mineral abombado","Zafiro"),
 ("Correa","Piel marrón","NATO de tela verde"),
 ("Fondo","Transparente (visible el movimiento)","Cerrado"),
]
FAQ = [
 ("¿Cuál es más barato, el Orient Bambino V5 o el Hamilton Khaki Field Mechanical?",
  "El Orient Bambino V5: 220 € frente a 575 € del Hamilton en nuestro catálogo, 355 € menos."),
 ("¿Cuál es automático?",
  "El Orient Bambino V5 es automático (calibre F6724, que además admite cuerda manual). El Hamilton Khaki Field Mechanical es de cuerda manual: hay que darle cuerda a mano."),
 ("¿Cuál tiene más reserva de marcha?",
  "El Hamilton, con 80 horas frente a unas 40 horas del Orient."),
 ("¿Cuál tiene cristal de zafiro?",
  "El Hamilton Khaki Field Mechanical lleva zafiro. El Orient Bambino V5 lleva cristal mineral abombado."),
 ("¿Cuál es más fino y pequeño?",
  "El Hamilton: 38 mm de caja y 9,5 mm de grosor, frente a 40,5 mm y 12 mm del Bambino."),
 ("¿Cuál resiste más el agua?",
  "El Hamilton, con 50 m frente a 30 m del Orient. Ninguno de los dos está pensado para nadar."),
 ("¿Cuál recomendáis?",
  "Para un reloj de vestir automático, con cristal abombado de aire vintage y por poco dinero: Orient Bambino V5. Para un reloj de campo suizo, fino, con zafiro y 80 horas de reserva, aceptando la cuerda manual y pagar 355 € más: Hamilton Khaki Field Mechanical."),
]
def build():
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in ROWS)
    faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in FAQ)
    ld = [
     {"@context":"https://schema.org","@type":"Article","headline":TITLE,"description":DESC,"inLanguage":"es","mainEntityOfPage":URL,"author":{"@type":"Organization","name":"Calibre & Correa"}},
     {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
    ]
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>\n' for x in ld)
    t = (ROOT/"guia-relojes-muneca-pequena.html").read_text(encoding="utf-8")
    head, rest = t.split('<article class="guide">')
    head = re.sub(r"<title>[^<]*</title>", f"<title>{TITLE}</title>", head)
    for pat in ('name="description"','property="og:description"','name="twitter:description"'):
        head = re.sub(rf'(<meta {pat} content=")[^"]*(")', lambda m: m.group(1)+DESC+m.group(2), head)
    for pat in ('property="og:title"','name="twitter:title"'):
        head = re.sub(rf'(<meta {pat} content=")[^"]*(")', lambda m: m.group(1)+TITLE+" | Calibre &amp; Correa"+m.group(2), head)
    head = head.replace("guia-relojes-muneca-pequena.html", SLUG).replace("guia-relojes-muneca-pequena", SLUG[:-5])
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", head, flags=re.S)
    head = head.replace("</head>", ld_html+"</head>")
    tail = rest.split("</article>",1)[1]
    body = f'''<article class="guide">
  <h1 style="font-size:2rem;">Orient Bambino V5 vs Hamilton Khaki Field Mechanical</h1>
  <p>Un reloj de vestir japonés automático y un reloj de campo suizo de cuerda manual: dos formas muy distintas de gastar entre 220 y 575 €. Los comparamos con los datos de nuestro catálogo, sin pruebas propias en la muñeca: las fichas se basan en las especificaciones de cada marca y en reseñas publicadas.</p>
  <h2>1. Comparativa directa</h2>
  <div style="overflow-x:auto;"><table class="guide-table"><thead><tr><th></th><th><a href="/reloj-orient-bambino-v5.html">Orient Bambino V5</a></th><th><a href="/reloj-hamilton-khaki-field-mechanical.html">Hamilton Khaki Field Mechanical</a></th></tr></thead><tbody>{rows}</tbody></table></div>
  <h2>2. Dónde gana el Orient Bambino V5</h2>
  <p>Es mucho más barato (220 €) y es automático, así que no hay que darle cuerda a diario. Tiene cristal abombado de aire vintage, parada de segundero para ajustar la hora con precisión y fondo transparente que deja ver el movimiento. Como contrapartida, solo resiste 30 m, su cristal es mineral y no zafiro, y la correa de piel de fábrica no es la de mayor calidad, según apunta la ficha.</p>
  <h2>3. Dónde gana el Hamilton Khaki Field Mechanical</h2>
  <p>Es más fino y compacto (38 mm y 9,5 mm), con cristal de zafiro, 80 horas de reserva de marcha y el respaldo de una marca suiza del grupo Swatch. Como contrapartida, cuesta 355 € más, es de cuerda manual (hay que darle cuerda cada día o cada dos), su fondo es cerrado y solo ofrece 50 m de resistencia al agua.</p>
  <h2>4. Lo que comparten</h2>
  <p>Ambos son relojes mecánicos de tamaño contenido, pensados para el uso diario y no para el agua. Si te interesa el zafiro, mira la <a href="/guia-relojes-con-cristal-de-zafiro.html">guía de relojes con cristal de zafiro</a>; para entender la diferencia entre automático y manual, la <a href="/guia-tipos-de-movimiento.html">guía de tipos de movimiento</a>.</p>
  <h2>5. Nuestra recomendación</h2>
  <p>Si quieres un vestir automático, con encanto vintage y barato: Orient Bambino V5. Si prefieres un reloj de campo suizo, fino y con zafiro, y no te importa dar cuerda: Hamilton Khaki Field Mechanical. También puedes ver el Bambino frente al <a href="/guia-orient-bambino-vs-citizen-tsuyosa.html">Citizen Tsuyosa</a> o el Hamilton frente al <a href="/guia-hamilton-khaki-field-vs-seiko-alpinist.html">Seiko Alpinist</a>, o ponerlos lado a lado en el <a href="/comparador.html">comparador</a>.</p>
  <h2>Preguntas frecuentes</h2>
  {faq_html}
</article>'''
    return head + body + tail

def main():
    (ROOT/SLUG).write_text(build(), encoding="utf-8"); print("✓", SLUG)
    sm = ROOT/"sitemap.xml"; t = sm.read_text(encoding="utf-8")
    if URL not in t:
        m = re.search(rf"<url><loc>{re.escape(BASE)}/{PREV}</loc>.*?</url>\n", t)
        assert m
        sm.write_text(t[:m.end()] + f'  <url><loc>{URL}</loc></url>\n' + t[m.end():], encoding="utf-8"); print("✓ sitemap")
    add = f'<p>¿Orient Bambino V5 o Hamilton Khaki Field? Lee la <a href="/{SLUG}">comparativa Orient Bambino V5 vs Hamilton Khaki Field Mechanical</a>.</p>\n'
    for n in ["guia-orient-bambino-vs-citizen-tsuyosa.html","guia-hamilton-khaki-field-vs-seiko-alpinist.html","reloj-orient-bambino-v5.html","reloj-hamilton-khaki-field-mechanical.html"]:
        p = ROOT/n; t = p.read_text(encoding="utf-8")
        if SLUG in t: continue
        p.write_text(t.replace("</article>", add+"</article>",1), encoding="utf-8"); print("✓ enlace en", n)
    old = f'<a href="/{PREV}.html">{PREV_LABEL}</a>'
    newf = old + f'\n      <a href="/{SLUG}">Guía: Bambino vs Hamilton</a>'
    for p in ROOT.glob("*.html"):
        t = p.read_text(encoding="utf-8")
        if old in t and SLUG+'">Guía' not in t:
            p.write_text(t.replace(old,newf),encoding="utf-8")
if __name__ == "__main__": main()
