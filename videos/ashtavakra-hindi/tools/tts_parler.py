#!/usr/bin/env python3
"""Expressive Hindi narration with ai4bharat/indic-parler-tts (Apache-2.0), CPU.
Runs inside the Parler venv (env PARLER_PY points to its python).

usage: tts_parler.py EPISODE.json WORKDIR [--speaker Divya]
Writes WORKDIR/nNNN.wav per scene (skips existing). Each scene is split into sentences (Parler is most
reliable on short text); each sentence is generated with the description for the scene's "emo" tag,
then joined with pauses that follow the punctuation.
"""
import argparse, json, os, re
import numpy as np, soundfile as sf, torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer

CLEAR = "very clear audio recorded close to the microphone with no background noise."
EMO = {
    "calm":    "{s} speaks in a soft, calm, warm and loving tone at a slow pace with gentle pauses, " + CLEAR,
    "tender":  "{s} speaks in a tender, affectionate and warm tone, slightly slow pace, " + CLEAR,
    "wonder":  "{s} narrates a story in an expressive, curious and wonder-filled tone with a moderate pace, " + CLEAR,
    "thrill":  "{s} narrates a suspenseful story in an expressive, dramatic and thrilling tone, with a slightly fast pace and rising intensity, " + CLEAR,
    "tense":   "{s} narrates in a serious, tense and dramatic tone with a moderate pace and strong emphasis, " + CLEAR,
    "sad":     "{s} speaks in a sad, emotional and soft tone at a slow pace, " + CLEAR,
    "excite":  "{s} speaks with excitement and joy in a highly expressive, energetic and happy tone, moderate pace, " + CLEAR,
    "reflect": "{s} speaks in a deep, calm, thoughtful and gentle tone at a slow pace with pauses, " + CLEAR,
}
PAUSE = {"।": 0.45, ".": 0.45, "?": 0.5, "!": 0.5, ":": 0.3, "…": 0.6}


def sentences(text):
    parts = re.findall(r"[^।?!:]+(?:\.\.\.|[।?!:])?", text)
    out = []
    for p in (x.strip() for x in parts):
        if not p:
            continue
        if out and len(p) < 18:          # glue very short fragments to the previous one
            out[-1] += " " + p
        else:
            out.append(p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("work"); ap.add_argument("--speaker", default="Divya")
    a = ap.parse_args()
    torch.set_num_threads(os.cpu_count())
    M = "ai4bharat/indic-parler-tts"
    model = ParlerTTSForConditionalGeneration.from_pretrained(M).eval()
    tok = AutoTokenizer.from_pretrained(M)
    dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    sr = model.config.sampling_rate
    scenes = json.load(open(a.ep, encoding="utf-8"))["scenes"]
    for i, s in enumerate(scenes):
        dst = os.path.join(a.work, f"n{i:03d}.wav")
        if os.path.exists(dst):
            continue
        desc = EMO[s.get("emo", "calm")].format(s=a.speaker)
        d = dtok(desc, return_tensors="pt")
        chunks = [np.zeros(int(sr * 0.3), dtype=np.float32)]
        for j, sent in enumerate(sentences(s["text"])):
            p = tok(sent, return_tensors="pt")
            with torch.no_grad():
                audio = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask,
                                       do_sample=True, temperature=1.0,
                                       generator=None).cpu().numpy().squeeze().astype(np.float32)
            # trim leading/trailing near-silence
            nz = np.where(np.abs(audio) > 0.01)[0]
            if len(nz):
                audio = audio[max(0, nz[0] - int(0.05 * sr)): nz[-1] + int(0.08 * sr)]
            chunks.append(audio)
            end = sent.rstrip()[-3:]
            gap = 0.6 if end.endswith("...") else PAUSE.get(end[-1:], 0.3)
            chunks.append(np.zeros(int(sr * gap), dtype=np.float32))
        chunks.append(np.zeros(int(sr * 0.4), dtype=np.float32))
        sf.write(dst, np.concatenate(chunks), sr)
        print(f"n{i:03d}", round(sf.info(dst).duration, 1), "s", flush=True)


if __name__ == "__main__":
    main()
