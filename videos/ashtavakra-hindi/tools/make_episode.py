"""Builds one Hindi episode video from episodes/epNNN.json.
usage: python3 tools/make_episode.py 1 [--tts parler --speaker Divya | --tts kokoro --voice hf_alpha --speed 0.88]
Steps: TTS per scene (Indic Parler-TTS with per-scene emotion, or Kokoro; both Apache-2.0) ->
images per scene (SDXL + Lightning, openrail++, via tools/gen_images_sdxl.py and VISUAL_BIBLE.md; or a title card) ->
Ken Burns clips -> crossfades -> narration + original meditative music (tools/make_music.py: tanpura, singing bowl, pad; soft, ducked under the voice) -> burned Hindi subtitles + .srt -> MP4 1080p."""
import argparse, json, os, subprocess, textwrap
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument("ep", type=int); ap.add_argument("--voice", default="hf_alpha"); ap.add_argument("--speed", type=float, default=0.88)
ap.add_argument("--tts", default="parler"); ap.add_argument("--speaker", default=""); ap.add_argument("--music-vol", type=float, default=0.10, help="music gain (0.10 = about 20 dB under the voice)"); ap.add_argument("--burn-subs", action="store_true", help="burn subtitles (needs libass with Devanagari shaping)"); A = ap.parse_args()
A.speaker = A.speaker or ("Divya" if A.ep % 2 else "Rani")   # owner: some episodes Divya, some Rani (odd/even split)
E = json.load(open(R / f"episodes/ep{A.ep:03d}.json")); W = R / f"work/ep{A.ep:03d}"; W.mkdir(parents=True, exist_ok=True)
OUT = R / "output"; OUT.mkdir(exist_ok=True)
def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 1 narration
import soundfile as sf, numpy as np
need_tts = any(not (W / f"n{i:03d}.wav").exists() for i in range(len(E["scenes"])))   # skip loading the model when all exist
if A.tts == "parler" and need_tts:
    subprocess.run([os.environ["PARLER_PY"], str(R / "tools/tts_parler.py"), str(R / f"episodes/ep{A.ep:03d}.json"), str(W), "--speaker", A.speaker], check=True)
elif A.tts != "parler":
    from kokoro_onnx import Kokoro
    k = Kokoro(str(R / "voices/model.onnx"), str(R / "voices/voices-hi.npz"))
durs = []
for i, s in enumerate(E["scenes"]):
    wav = W / f"n{i:03d}.wav"
    if not wav.exists():
        a, sr = k.create(s["text"], voice=A.voice, speed=A.speed, lang="hi")
        pad = np.zeros(int(sr * 0.7), dtype=a.dtype)
        sf.write(wav, np.concatenate([pad[: int(sr*0.3)], a, pad]), sr)
    durs.append(sf.info(wav).duration)

# 2 images
def title_card(path):
    html = W / "title.html"
    html.write_text(f"""<!doctype html><html><head><meta charset=utf-8><style>body{{margin:0;width:1920px;height:1080px;background:radial-gradient(circle at 50% 35%,#FFE27A,#F7A93B 35%,#B8501A 75%,#5A2A00);font-family:'Noto Sans Devanagari';color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.om{{font-family:'Noto Serif Devanagari';font-size:200px;line-height:1}}.t{{font-size:110px;font-weight:700;text-shadow:0 6px 24px #0008}}.s{{font-size:52px;margin-top:20px;max-width:1500px;text-shadow:0 4px 16px #0008}}</style></head>
<body><div class=om>ॐ</div><div class=t>अष्टावक्र गीता</div><div class=s>{E['title'].split('|')[-1].strip()}</div></body></html>""")
    run(["node", "/home/user/Investing/digital-product-factory/tools/render.js", "png", str(html), str(path), "1920", "1080"])
if any(not (W / f"i{i:03d}.png").exists() for i, s in enumerate(E["scenes"]) if s["img"] != "title"):
  # images now come from free-licence artworks (owner decision): build them from episodes/epNNN_images.json
  subprocess.run(["python3", str(R / "tools/place_images.py"), str(A.ep)], check=True)
for i, s in enumerate(E["scenes"]):
    p = W / f"i{i:03d}.png"
    if not p.exists() and s["img"] == "title":
        title_card(p)

# 3 clips with slow zoom (Ken Burns), 1920x1080, 30 fps
FPS = 30
for i, d in enumerate(durs):
    c = W / f"c{i:03d}.mp4"
    if c.exists(): continue
    n = int((d + 1.0) * FPS); m = i % 4
    z, x, y = [(f"1.0+0.15*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
               (f"1.15-0.15*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
               ("1.12", f"(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"),
               ("1.12", f"(iw-iw/zoom)*(1-on/{n})", "ih/2-(ih/zoom/2)")][m]
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(W / f"i{i:03d}.png"), "-vf",
         f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=1920x1080:fps={FPS},format=yuv420p",
         "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(c)])

# 4 join clips with 1 s crossfades
# one ffmpeg pass (chained per-pair re-encoding was O(n^2) and took ~1 h per episode)
XF = 1.0; cur = W / "joined.mp4"
if not cur.exists():
    ins = sum((["-i", str(W / f"c{i:03d}.mp4")] for i in range(len(durs))), [])
    g, prev, off = [], "[0:v]", durs[0] + 1.0 - XF
    for i in range(1, len(durs)):
        lab = f"[x{i}]"
        g.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}")
        prev = lab; off += durs[i] + 1.0 - XF
    g.append(f"{prev}format=yuv420p[v]")
    run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(g), "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(cur)])

# 5 narration track aligned with the scene starts, plus subtitles
starts = []; t = 0.0
for d in durs: starts.append(t); t += d + 1.0 - XF
total = t + XF
narr = W / "narration.wav"
inputs = sum((["-i", str(W / f"n{i:03d}.wav")] for i in range(len(durs))), [])
delays = "".join(f"[{i}]adelay={int(s*1000)}|{int(s*1000)}[a{i}];" for i, s in enumerate(starts))
mix = "".join(f"[a{i}]" for i in range(len(durs))) + f"amix=inputs={len(durs)}:normalize=0[out]"
run(["ffmpeg", "-y", *inputs, "-filter_complex", delays + mix, "-map", "[out]", "-ar", "44100", str(narr)])
def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")
srt = []; n = 1
for i, s in enumerate(E["scenes"]):
    parts = [p.strip() for p in s["text"].replace("।", "।|").replace("?", "?|").split("|") if p.strip()]
    tot = sum(len(p) for p in parts); t0 = starts[i] + 0.3
    for p in parts:
        dur = durs[i] * len(p) / tot * 0.95
        for chunk in textwrap.wrap(p, 70) or [p]:
            cd = dur * len(chunk) / max(1, len(p)); srt.append(f"{n}\n{ts(t0)} --> {ts(t0+cd)}\n{chunk}\n"); n += 1; t0 += cd
(OUT / f"ep{A.ep:03d}.srt").write_text("\n".join(srt))
# 6 final mux: video + narration + meditative background music (owner: soft, useful for meditation)
music = W / "music.wav"
if not music.exists():
    subprocess.run(["python3", str(R / "tools/make_music.py"), str(music), f"{total/60 + 0.5:.2f}", "--seed", str(A.ep)], check=True)
final = OUT / f"ep{A.ep:03d}_hi.mp4"
sub = f"subtitles={OUT / f'ep{A.ep:03d}.srt'}:force_style='FontName=Noto Sans Devanagari,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=3,Outline=2,MarginV=40'"
run(["ffmpeg", "-y", "-i", str(cur), "-i", str(narr), "-i", str(music), "-filter_complex",
     # narration is normalised alone; music added afterwards at a fixed low level (~20 dB under the voice) so
     # a dynamic normaliser cannot lift the music in the pauses; a limiter only guards the peaks
     f"[0:v]{sub if A.burn_subs else 'null'}[v];[1]loudnorm=I=-16:TP=-2:LRA=11,aresample=44100,asplit[n1][n2];"
     f"[2]atrim=0:{total:.2f},volume={A.music_vol},afade=t=in:d=3,afade=t=out:st={total-5:.2f}:d=5[m];"
     f"[m][n1]sidechaincompress=threshold=0.02:ratio=3:attack=80:release=900[bg];"
     f"[n2][bg]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-shortest", str(final)])
print(final, f"{total/60:.1f} min")
