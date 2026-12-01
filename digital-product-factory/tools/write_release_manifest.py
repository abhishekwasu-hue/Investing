"""Writes <final>/RELEASE_MANIFEST.sha256 listing every release file in a book's v2/final folder
(all files except the manifest itself). usage: python3 tools/write_release_manifest.py EB002 [EB003 ...]"""
import hashlib, os, sys
for b in sys.argv[1:]:
    fin = f"ebooks/{b}/v2/final"
    files = sorted(f for f in os.listdir(fin) if f != "RELEASE_MANIFEST.sha256" and os.path.isfile(os.path.join(fin, f)))
    lines = [f"{hashlib.sha256(open(os.path.join(fin, f), 'rb').read()).hexdigest()}  {f}" for f in files]
    open(f"{fin}/RELEASE_MANIFEST.sha256", "w").write("\n".join(lines) + "\n")
    print(b, len(files), "files")
