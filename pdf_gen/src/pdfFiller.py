import os
from datetime import datetime
from pathlib import Path

import fitz  # PyMuPDF

from .PdfMerger import YpdfMerger

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)
TEMPLATES_PATH = os.path.join(PARENT_DIR, "templates")
FONTS_PATH = os.path.join(PARENT_DIR, "Fonts")
SAVE_DIR = str(Path.home() / "Documents" / "pdfOutput")
os.makedirs(SAVE_DIR, exist_ok=True)

TEMPLATE_NAME = "template02.pdf"
ARCHIVE = fitz.Archive(FONTS_PATH)
merger = YpdfMerger()

CSS = '@font-face { font-family: "timesbd"; src: url("timesbd.ttf"); }'


def _load_template():
    doc = fitz.open(os.path.join(TEMPLATES_PATH, TEMPLATE_NAME))
    page = doc[0]
    widgets = list(page.widgets())              # copy: we delete while looping
    info = [(w.field_name, fitz.Rect(w.rect)) for w in widgets]
    for w in widgets:
        page.delete_widget(w)
    data = doc.tobytes(garbage=3, deflate=True)
    doc.close()
    return info, data


# done once at import
WIDGETS, TEMPLATE_BYTES = _load_template()


def _html(text):
    return (
        '<p dir="rtl" style="font-family: timesbd; background-color: transparent;'
        ' text-align: left; font-size: 15px; width: 100%; height: 120%;">'
        f"<b>{text}</b></p>"
    )


def _fill(page, data):
    for name, rect in WIDGETS:
        value = data.get(name)
        if value is None or value == "":
            continue
        page.insert_htmlbox(rect, _html(value), css=CSS, archive=ARCHIVE)


def open_new_file():
    """Kept so existing callers don't break; no longer needed."""
    pass


def generate_certeficates(grouped_data, output_path=SAVE_DIR, callback=None):
    try:
        year = datetime.today().year

        # 1) one base page per group with the shared fields already filled
        jobs = []  # (base_bytes, candidate_data)
        for general, candidates in grouped_data:
            base = fitz.open("pdf", TEMPLATE_BYTES)
            _fill(base[0], general)
            base_bytes = base.tobytes()
            base.close()

            for item in candidates:
                cand = dict(item)  # don't mutate the caller's data
                cand["num"] = f"الرقم:{item['num']}م.و.ح.م/م.ت.ت/{year}"
                jobs.append((base_bytes, cand))

        if not jobs:
            return

        # 2) fill only the per-candidate fields, 4 certificates per sheet
        out = fitz.open()
        for i in range(0, len(jobs), 4):
            sheet = merger.new_sheet(out)
            for slot, (base_bytes, cand) in enumerate(jobs[i:i + 4]):
                cert = fitz.open("pdf", base_bytes)
                _fill(cert[0], cand)
                merger.place(sheet, slot, cert)
                cert.close()

        stamp = datetime.today().strftime("%Y-%m-%d_%H-%M-%S")
        path = os.path.join(output_path, stamp + ".pdf")
        out.save(path, garbage=4, deflate=True, use_objstms=1)
        out.close()
        os.startfile(path)
    finally:
        if callback:
            callback()