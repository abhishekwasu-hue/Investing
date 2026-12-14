"""Builds one Hindi episode video from episodes/epNNN.json.
usage: python3 tools/make_episode.py 1 [--voice hf_alpha] [--speed 0.88]
Steps: TTS per scene (Kokoro, Apache-2.0) -> images per scene (SD1.5+LCM on CPU, or a title card) ->
Ken Burns clips -> crossfades -> narration + soft generated drone -> burned Hindi subtitles + .srt -> MP4 1080p."""
import argparse, json, os, subprocess, textwrap
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument("ep", type=int); ap.add_argument("--voice", default="hf_alpha"); ap.add_argument("--speed", type=float, default=0.88)
ap.add_argument("--steps", type=int, default=6); ap.add_argument("--burn-subs", action="store_true", help="burn subtitles (needs libass with Devanagari shaping)"); A = ap.parse_args()
E = json.load(open(R / f"episodes/ep{A.ep:03d}.json")); W = R / f"work/ep{A.ep:03d}"; W.mkdir(parents=True, exist_ok=True)
OUT = R / "output"; OUT.mkdir(exist_ok=True)
def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 1 narration
import soundfile as sf, numpy as np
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
pipe = None
def gen(prompt, path, seed):
    global pipe
    import torch
    if pipe is None:
        from diffusers import StableDiffusionPipeline, LCMScheduler
        torch.set_num_threads(os.cpu_count())
        pipe = StableDiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", torch_dtype=torch.float32, safety_checker=None)
        pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
        pipe.load_lora_weights("latent-consistency/lcm-lora-sdv1-5"); pipe.fuse_lora()
    neg = "border, frame, picture frame, text, watermark, deformed, ugly, blurry, extra limbs, modern clothes"
    img = pipe(prompt, negative_prompt=neg, num_inference_steps=A.steps, guidance_scale=1.5, width=768, height=432, generator=torch.manual_seed(seed)).images[0]
    img.save(path)
def title_card(path):
    html = W / "title.html"
    html.write_text(f"""<!doctype html><html><head><meta charset=utf-8><style>body{{margin:0;width:1920px;height:1080px;background:radial-gradient(circle at 50% 35%,#FFE27A,#F7A93B 35%,#B8501A 75%,#5A2A00);font-family:'Noto Sans Devanagari';color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.om{{font-family:'Noto Serif Devanagari';font-size:200px;line-height:1}}.t{{font-size:110px;font-weight:700;text-shadow:0 6px 24px #0008}}.s{{font-size:52px;margin-top:20px;max-width:1500px;text-shadow:0 4px 16px #0008}}</style></head>
<body><div class=om>ॐ</div><div class=t>अष्टावक्र गीता</div><div class=s>{E['title'].split('|')[-1].strip()}</div></body></html>""")
    run(["node", "/home/user/Investing/digital-product-factory/tools/render.js", "png", str(html), str(path), "1920", "1080"])
for i, s in enumerate(E["scenes"]):
    p = W / f"i{i:03d}.png"
    if not p.exists():
        title_card(p) if s["img"] == "title" else gen(s["img"] + ", cinematic composition, 16:9", p, 1000 * A.ep + i)

# 3 clips with slow zoom (Ken Burns), 1920x1080, 30 fps
FPS = 30
for i, d in enumerate(durs):
    c = W / f"c{i:03d}.mp4"
    if c.exists(): continue
    n = int((d + 1.0) * FPS); z = "1.0+0.0006*on" if i % 2 == 0 else "1.15-0.0006*on"
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(W / f"i{i:03d}.png"), "-vf",
         f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},format=yuv420p",
         "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(c)])

# 4 join clips with 1 s crossfades
XF = 1.0; cur = W / "c000.mp4"; off = durs[0] + 1.0 - XF
for i in range(1, len(durs)):
    nxt = W / f"j{i:03d}.mp4"
    if not nxt.exists():
        run(["ffmpeg", "-y", "-i", str(cur), "-i", str(W / f"c{i:03d}.mp4"), "-filter_complex",
             f"[0][1]xfade=transition=fade:duration={XF}:offset={off:.3f},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(nxt)])
    cur = nxt; off += durs[i] + 1.0 - XF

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
# 6 final mux: video + narration + soft drone (generated), burned subtitles
drone = "aevalsrc='0.05*sin(2*PI*110*t)+0.03*sin(2*PI*165*t)+0.02*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.08*t))':s=44100:d=" + f"{total:.2f}"
final = OUT / f"ep{A.ep:03d}_hi.mp4"
sub = f"subtitles={OUT / f'ep{A.ep:03d}.srt'}:force_style='FontName=Noto Sans Devanagari,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=3,Outline=2,MarginV=40'"
run(["ffmpeg", "-y", "-i", str(cur), "-i", str(narr), "-f", "lavfi", "-i", drone, "-filter_complex",
     f"[0:v]{sub if A.burn_subs else 'null'}[v];[2]volume=0.35,afade=t=in:d=3,afade=t=out:st={total-4:.2f}:d=4[bg];[1][bg]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-shortest", str(final)])
print(final, f"{total/60:.1f} min")
