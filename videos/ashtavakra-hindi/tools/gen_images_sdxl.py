#!/usr/bin/env python3
"""Generate scene images with SDXL base 1.0 + SDXL-Lightning 8-step LoRA (both openrail++), CPU.

Prompts are expanded from tools/visual_bible.json ({ASHTAVAKRA}, {HALL}, ...) so every character and
setting looks the same in every scene. Long prompts go through compel (no 77-token truncation).

usage: gen_images_sdxl.py EPISODE.json OUTDIR [--only 3,5,7] [--seed 7]
       gen_images_sdxl.py --prompts JOBS.json OUTDIR     (JOBS = [[name, prompt], ...])
Model dirs: env SDXL_DIR (base, fp16 variant) and SDXL_LORA (lightning 8-step lora file).
"""
import argparse, json, os, re, time
import torch
from diffusers import StableDiffusionXLPipeline, EulerDiscreteScheduler
from compel import Compel, ReturnedEmbeddingsType

HERE = os.path.dirname(os.path.abspath(__file__))
VB = json.load(open(os.path.join(HERE, "visual_bible.json"), encoding="utf-8"))


def expand(p):
    return re.sub(r"\{([A-Z]+)\}", lambda m: VB["chars"][m.group(1)], p) + VB["style"]


def load():
    torch.set_num_threads(os.cpu_count())
    pipe = StableDiffusionXLPipeline.from_pretrained(os.environ["SDXL_DIR"], variant="fp16", torch_dtype=torch.bfloat16)
    pipe.load_lora_weights(os.environ["SDXL_LORA"])
    pipe.fuse_lora()
    pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing="trailing")
    comp = Compel(tokenizer=[pipe.tokenizer, pipe.tokenizer_2], text_encoder=[pipe.text_encoder, pipe.text_encoder_2],
                  returned_embeddings_type=ReturnedEmbeddingsType.PENULTIMATE_HIDDEN_STATES_NON_NORMALIZED,
                  requires_pooled=[False, True], truncate_long_prompts=False)
    return pipe, comp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--prompts", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--cfg", type=float, default=2.0)
    ap.add_argument("--w", type=int, default=1216); ap.add_argument("--h", type=int, default=688)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    data = json.load(open(a.src, encoding="utf-8"))
    if a.prompts:
        jobs = [(n, p) for n, p in data]
    else:
        jobs = [(f"i{i:03d}", s["img"]) for i, s in enumerate(data["scenes"]) if s["img"] != "title"]
    if a.only:
        keep = {f"i{int(x):03d}" for x in a.only.split(",")}
        jobs = [j for j in jobs if j[0] in keep]
    pipe, comp = load()
    for name, p in jobs:
        dst = os.path.join(a.out, name + ".png")
        if os.path.exists(dst):
            continue
        t = time.time()
        if a.cfg > 1:
            pe, pp = comp(expand(p)); ne, npool = comp(VB["negative"]); ez, _ = comp("")
            while ne.shape[1] < pe.shape[1]: ne = torch.cat([ne, ez], 1)     # pad with empty-prompt chunks (77 tokens)
            while pe.shape[1] < ne.shape[1]: pe = torch.cat([pe, ez], 1)
            im = pipe(prompt_embeds=pe, pooled_prompt_embeds=pp, negative_prompt_embeds=ne,
                      negative_pooled_prompt_embeds=npool, num_inference_steps=8, guidance_scale=a.cfg,
                      width=a.w, height=a.h, generator=torch.Generator().manual_seed(a.seed)).images[0]
        else:
            pe, pooled = comp(expand(p))
            im = pipe(prompt_embeds=pe, pooled_prompt_embeds=pooled, num_inference_steps=8, guidance_scale=0,
                      width=a.w, height=a.h, generator=torch.Generator().manual_seed(a.seed)).images[0]
        im.save(dst)
        print(name, round(time.time() - t), "s", flush=True)


if __name__ == "__main__":
    main()
