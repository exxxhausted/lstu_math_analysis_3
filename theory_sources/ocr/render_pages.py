"""Рендер страниц PDF в PNG для последующего OCR.

Использование:
    python render_pages.py <pdf> <каталог> [dpi]

Пример:
    python render_pages.py theory_sources/Ильин_том2.pdf build/ocr_pages 200
"""

import os
import sys

import pymupdf


def main() -> None:
    if len(sys.argv) < 3:
        print(__doc__)
        raise SystemExit(1)
    pdf_path, out_dir = sys.argv[1], sys.argv[2]
    dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 200

    os.makedirs(out_dir, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    for i in range(doc.page_count):
        target = os.path.join(out_dir, "p%03d.png" % (i + 1))
        if not os.path.exists(target):
            doc[i].get_pixmap(dpi=dpi).save(target)
    print("rendered %d pages at %d dpi" % (doc.page_count, dpi))


if __name__ == "__main__":
    main()
