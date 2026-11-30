"""Arma la revista: toma el PDF de páginas A5 (en orden de lectura) y lo
impone en hojas A4 apaisadas, doble faz, para doblar al medio y abrochar.

Antes: python tapas.py GTC-Catalogo-2026-paginas-A5.pdf  (pone la tapa/contratapa del catálogo diseñado)
Uso: python imponer.py GTC-Catalogo-2026-paginas-A5.pdf GTC-Catalogo-2026-imprimir-A4.pdf
Imprimir a doble faz, "voltear por el borde corto", tamaño real (100 %).
"""
import sys
import pymupdf

src_path, out_path = sys.argv[1], sys.argv[2]
src = pymupdf.open(src_path)
n = src.page_count
assert n % 4 == 0, f"La cantidad de páginas ({n}) tiene que ser múltiplo de 4"

W, H = pymupdf.paper_size("a4-l")  # 842 x 595 pt
out = pymupdf.open()
left = pymupdf.Rect(0, 0, W / 2, H)
right = pymupdf.Rect(W / 2, 0, W, H)

for i in range(n // 4):
    # páginas en numeración 1..n
    front = (n - 2 * i, 2 * i + 1)
    back = (2 * i + 2, n - 2 * i - 1)
    for l, r in (front, back):
        pg = out.new_page(width=W, height=H)
        pg.show_pdf_page(left, src, l - 1)
        pg.show_pdf_page(right, src, r - 1)
    print(f"Hoja {i + 1}: frente {front}  dorso {back}")

out.save(out_path, garbage=3, deflate=True)
print(f"{out.page_count} carillas A4 ({n // 4} hojas) -> {out_path}")
