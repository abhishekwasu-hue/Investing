#!/usr/bin/env python3
"""Build work/epNNN/iNNN.png for every scene from free-licence artworks.

episodes/epNNN_images.json: {"<scene index>": {"id": "<library id>", "crop": "x0,y0,x1,y1"?, "trim": 0.04?}, ...}
The library (tools/image_library.json) maps id -> source file URL, title, licence and credit.
Originals are cached in work/library/<id>.jpg (not in git). Scenes whose img is "title" are skipped.
"""
import json, sys, subprocess, urllib.request, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
ep = int(sys.argv[1])
E = json.load(open(R / f"episodes/ep{ep:03d}.json"))
M = json.load(open(R / f"episodes/ep{ep:03d}_images.json"))
L = json.load(open(R / "tools/image_library.json"))
W = R / f"work/ep{ep:03d}"; W.mkdir(parents=True, exist_ok=True)
C = R / "work/library"; C.mkdir(parents=True, exist_ok=True)
for i, s in enumerate(E["scenes"]):
    out = W / f"i{i:03d}.png"
    if s["img"] == "title" or out.exists():
        continue
    m = M.get(str(i))
    if not m:
        sys.exit(f"scene {i}: no image chosen in ep{ep:03d}_images.json")
    lib = L[m["id"]]
    src = C / f"{m['id']}.jpg"
    if not src.exists():
        req = urllib.request.Request(lib["file"], headers={"User-Agent": "AshtavakraVideoResearch/1.0"})
        src.write_bytes(urllib.request.urlopen(req, timeout=180).read())
    cmd = ["python3", str(R / "tools/fit_image.py"), str(src), str(out)]
    if m.get("crop"): cmd += ["--crop", m["crop"]]
    if m.get("trim"): cmd += ["--trim", str(m["trim"])]
    subprocess.run(cmd, check=True)
    print("placed", i, m["id"])
