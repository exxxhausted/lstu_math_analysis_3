"""Сборка постраничных OCR-файлов в один текст с маркерами страниц.

Использование:
    python make_combined.py <каталог с pNNN.txt> <выходной файл>

Пример:
    python make_combined.py build/ocr_text theory_sources/ocr/Ильин_том2_ocr.txt
"""

import os
import sys

HEADER = """# OCR: Ильин В. А., Позняк Э. Г. Основы математического анализа. Часть 2.
# Источник: theory_sources/Ильин_том2.pdf (скан без текстового слоя).
# Маркеры "=== СТРАНИЦА N ===" соответствуют физическому порядку страниц PDF.
# Формулы распознаны ненадёжно: сверяйтесь с PDF.
"""


def main() -> None:
    if len(sys.argv) < 3:
        print(__doc__)
        raise SystemExit(1)
    src_dir, dst = sys.argv[1], sys.argv[2]

    pages = sorted(f for f in os.listdir(src_dir) if f.endswith(".txt"))
    with open(dst, "w", encoding="utf-8", newline="\n") as out:
        out.write(HEADER)
        for name in pages:
            number = int(name[1:4]) if name[0] == "p" else name
            out.write("\n=== СТРАНИЦА %s ===\n" % number)
            with open(os.path.join(src_dir, name), encoding="utf-8") as page:
                out.write(page.read().rstrip() + "\n")
    print("combined %d pages -> %s" % (len(pages), dst))


if __name__ == "__main__":
    main()
