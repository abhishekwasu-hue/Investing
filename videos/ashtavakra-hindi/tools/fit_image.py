#!/usr/bin/env python3
"""Fit a free-licence artwork into a 1920x1080 frame without cropping the art.

The artwork is shown whole (scaled to fit) over a blurred, darkened copy of itself.
Optional --crop x0,y0,x1,y1 (fractions 0..1) first cuts out a detail of the artwork.
Optional --trim f trims a border fraction (museum mounts) from every side first.
Usage: fit_image.py SRC OUT.png [--crop 0.1,0.2,0.9,0.8] [--trim 0.05]
"""
import argparse
from PIL import Image, ImageFilter, ImageEnhance

W, H = 1920, 1080
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--crop"); ap.add_argument("--trim", type=float, default=0.0)
a = ap.parse_args()
im = Image.open(a.src).convert("RGB")
if a.trim:
    t = a.trim; w, h = im.size
    im = im.crop((int(w*t), int(h*t), int(w*(1-t)), int(h*(1-t))))
if a.crop:
    x0, y0, x1, y1 = map(float, a.crop.split(",")); w, h = im.size
    im = im.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1)))
# background: cover-scaled, blurred, darkened copy
s = max(W/im.width, H/im.height)
bg = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS)
bg = bg.crop(((bg.width-W)//2, (bg.height-H)//2, (bg.width-W)//2+W, (bg.height-H)//2+H))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.45)
# foreground: contain-scaled with a small margin
m = 0.94
s = min(W*m/im.width, H*m/im.height)
fg = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
bg.paste(fg, ((W-fg.width)//2, (H-fg.height)//2))
bg.save(a.out)
