"""Pone la tapa y la contratapa del catálogo diseñado ("Catalogo perifericos GTC 2026.pdf")
en el PDF A5 que genera revista.html, reemplazando su primera y su última página.

tapa-contratapa-origen.pdf tiene 2 páginas A4 sacadas de ese catálogo:
  1 = tapa, 2 = contratapa. Se reducen a A5 (misma proporción, sin recorte).
  A la contratapa se le quita el contacto de GTC Chile.

Uso: python tapas.py GTC-Catalogo-2026-paginas-A5.pdf
(se modifica el archivo en el lugar; correr antes de imponer.py)
"""
import os
import sys
import pymupdf

a5_path = sys.argv[1]
src = pymupdf.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tapa-contratapa-origen.pdf"))

# Contratapa: se quita el bloque de contacto de GTC Chile (texto + viñeta), sin tocar el resto.
back = src[1]
back.add_redact_annot(pymupdf.Rect(250, 688, 412, 778), fill=False)
back.apply_redactions(images=0,    # imágenes: no tocar
                      graphics=1,  # trazos: quitar solo los que quedan cubiertos por el rectángulo (la viñeta)
                      text=0)      # texto: quitar

doc = pymupdf.open(a5_path)
n = doc.page_count
W, H = doc[0].rect.width, doc[0].rect.height

for pos, sp in ((0, 0), (n - 1, 1)):
    doc.delete_page(pos)
    pg = doc.new_page(pno=pos, width=W, height=H)
    pg.show_pdf_page(pg.rect, src, sp)

tmp = a5_path + ".tmp"
doc.save(tmp, garbage=3, deflate=True)
doc.close()
os.replace(tmp, a5_path)
print(f"Tapa y contratapa reemplazadas en {a5_path} ({n} páginas)")
