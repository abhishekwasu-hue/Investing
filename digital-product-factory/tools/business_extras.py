"""Generates per-book extras for EB002-EB010 final folders:
  <ID>_V2_Workbook_Print.pdf (LibreOffice render of templates/*.xlsx) and
  <ID>_V2_Prompt_Library.md (prompt blocks extracted from manuscript; all UNTESTED).
usage: python3 tools/business_extras.py"""
import glob, os, re, subprocess
from pypdf import PdfWriter
for b in [f"EB{n:03d}" for n in range(2, 11)]:
    fin = f"ebooks/{b}/v2/final"; os.makedirs(fin, exist_ok=True)
    tmp = f"/tmp/wbpdf_{b}"; os.makedirs(tmp, exist_ok=True)
    for x in glob.glob(f"ebooks/{b}/templates/*.xlsx"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, x], capture_output=True, timeout=180)
    pdfs = sorted(glob.glob(tmp + "/*.pdf"))
    if pdfs:
        w = PdfWriter()
        for f in pdfs: w.append(f)
        w.write(f"{fin}/{b}_V2_Workbook_Print.pdf")
    import json
    title = json.load(open(f"ebooks/{b}/book.json"))["title"]
    out = [f"# {title}: Prompt Library\n\nEvery prompt below is copied from the book, with the chapter it comes from. None was tested against a live AI service before publication, so record your own results as you use them. Before pasting any prompt, follow its input-safety line.\n"]
    n = 0
    for f in sorted(glob.glob(f"ebooks/{b}/manuscript/*.md")):
        for m in re.finditer(r"```\n(.*?)```", open(f).read(), re.S):
            body = m.group(1).strip()
            if re.search(r"\[(paste|describe|enter|list)|Policy:|Enquiry:|Rate card:|Synthetic", body) or len(body) > 80:
                n += 1
                src = next((l[2:].strip() for l in open(f) if l.startswith("# ")), os.path.basename(f))
                out.append(f"## Prompt {n} ({src})\n\n```\n{body}\n```\n\nStatus: untested; record your own results.\n")
    open(f"{fin}/{b}_V2_Prompt_Library.md", "w").write("\n".join(out))
    print(b, "workbook PDF" if pdfs else "NO workbook", "prompts", n)
