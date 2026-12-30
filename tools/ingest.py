#!/usr/bin/env python3
"""Usage: python tools/ingest.py file [file ...]
Prints the text of .docx .pptx .xlsx .pdf .csv .txt .md files, with page, slide or sheet markers
so that facts can be cited. Only .pdf needs an extra package (pip install pypdf)."""
import pathlib, re, sys, zipfile
import xml.etree.ElementTree as ET
def local(tag): return tag.rsplit("}", 1)[-1]
def paragraphs(xml):
    for p in ET.fromstring(xml).iter():
        if local(p.tag) == "p":
            t = "".join(e.text or "" for e in p.iter() if local(e.tag) == "t")
            if t.strip(): yield t
def number(name): return int(re.findall(r"\d+", name)[-1])
def read(path):
    ext = path.suffix.lower()
    if ext in (".txt", ".md", ".csv", ".tsv", ".json"): return path.read_text(encoding="utf-8", errors="replace")
    if ext == ".pdf":
        try: from pypdf import PdfReader
        except ImportError: return "[install pypdf to read PDF files: pip install pypdf]"
        return "\n".join(f"--- page {i} ---\n{p.extract_text() or ''}" for i, p in enumerate(PdfReader(path).pages, 1))
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if ext == ".docx": return "\n".join(paragraphs(z.read("word/document.xml")))
        if ext == ".pptx":
            out = []
            for n in sorted((n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)), key=number):
                out += [f"--- slide part {number(n)} ---", *paragraphs(z.read(n))]
            return "\n".join(out)
        if ext == ".xlsx":
            shared = []
            if "xl/sharedStrings.xml" in names:
                shared = ["".join(e.text or "" for e in si.iter() if local(e.tag) == "t") for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
            out = []
            for n in sorted((n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)), key=number):
                out.append(f"--- sheet part {number(n)} ---")
                for row in (e for e in ET.fromstring(z.read(n)).iter() if local(e.tag) == "row"):
                    cells = []
                    for c in row:
                        v = next((e.text for e in c.iter() if local(e.tag) in ("v", "t")), "") or ""
                        if c.get("t") == "s" and v: v = shared[int(v)]
                        cells.append(f"{c.get('r', '')}={v}")
                    out.append(" | ".join(cells))
            return "\n".join(out)
    return f"[unsupported file type {ext}]"
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    for name in sys.argv[1:]:
        print(f"===== {name} =====")
        try: print(read(pathlib.Path(name)))
        except Exception as e: print(f"[could not read: {e}]")
