"""Records the visual adjudication of a book's short pages against the CURRENT PDF hash.
usage: python3 tools/record_adjudication.py EB001 --exclude 111 [--note "text"]
Every short page not listed in --exclude is recorded as confirmed. Run only after viewing the rendered pages."""
import sys, json, os, datetime, argparse
sys.path.insert(0, os.path.dirname(__file__))
import page_ledger
ap = argparse.ArgumentParser(); ap.add_argument("book"); ap.add_argument("--exclude", type=int, nargs="*", default=[]); ap.add_argument("--note", default="")
a = ap.parse_args()
data = json.load(open(page_ledger.ADJ_FILE)) if os.path.exists(page_ledger.ADJ_FILE) else {}
data.pop(a.book, None)
json.dump(data, open(page_ledger.ADJ_FILE, "w"), indent=1)
f, sha, n, rows, inc = page_ledger.classify(a.book)
short = [int(r.split("|")[1]) for r in rows if "provisional" in r]
data[a.book] = {"pdf": os.path.basename(f), "sha256": sha, "reviewed": datetime.date.today().isoformat(),
                "method": "rendered contact sheets at 40-45 dpi, each page inspected",
                "exclude": [p for p in short if p in a.exclude], "confirmed": [p for p in short if p not in a.exclude],
                "notes": a.note}
json.dump(data, open(page_ledger.ADJ_FILE, "w"), indent=1)
print(a.book, "short pages", len(short), "excluded", data[a.book]["exclude"])
