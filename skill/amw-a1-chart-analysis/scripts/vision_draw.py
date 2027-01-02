"""Vision workflow, step 3: draw the analyst's marking exactly as given (plumbing only, no analysis).

    python3 vision_draw.py DRAW.json BARS.csv OUT.png [--calib CALIB.json]

With --calib the marks go on the original screenshot (calib from vision_extract.py). Without it a clean dark candle chart
is rendered from BARS.csv (OHLC input) and the marks go on that.

DRAW.json (one timeframe, the "draw" block of the vision method, bar numbers = BARS.csv "bar"):
{
 "title": "NIFTY 15m",
 "labels": [{"bar": 12, "at": "high"|"low", "text": "3", "degree": "larger"|"current"|"forming"}],
 "lines":  [{"from_bar": 5, "from_at": "low", "to_bar": 40, "to_at": "low", "extend_to_bar": 80,
             "family": "elliott"|"trendline"|"channel_upper"|"channel_lower", "valid": true, "tag": "Channel low"}],
 "zones":  [{"kind": "plan_area"|"rez"|"demand"|"supply", "proximal": 25840, "distal": 25826, "from_bar": 30, "tag": "REZ"}],
 "levels": [{"kind": "invalidation"|"deciding"|"projection"|"sl"|"t1"|"t2"|"t3"|"support"|"resistance"|"exp_open",
             "price": 25802.65, "text": "SL 25,802"}],
 "panel": "WAIT · Buy 25,803-25,905 · SL 25,802 · T1 26,048"
}
Style = the overseer reference charts: bold coloured text without boxes, colours by degree, short tags right of the last bar.
"""
import csv
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DEGREE = {"larger": (255, 213, 79), "current": (206, 147, 216), "forming": (129, 212, 250)}
GREEN, RED, ORANGE, BLUE, GREY = (102, 187, 106), (239, 83, 80), (255, 167, 38), (100, 181, 246), (200, 200, 200)
BG = (13, 17, 23)


def font(size):
    for name in ("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def read_bars(path):
    with open(path) as f:
        return [{k: float(v) for k, v in row.items() if v != ""} for row in csv.DictReader(f)]


class Frame:
    """Maps bar -> x and price -> y, either on the screenshot (calib) or on a rendered chart."""

    def __init__(self, bars, calib=None, size=(1600, 900)):
        self.bars = bars
        if calib:
            self.image = Image.open(calib["source"]).convert("RGB")
            self.plot = calib["plot"]
            pts = sorted((float(p), float(y)) for p, y in calib["price_axis"])
            self.log = calib.get("scale") == "log"
            xs = [math.log(p) if self.log else p for p, _ in pts]
            ys = [y for _, y in pts]
            n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
            self.a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
            self.b = my - self.a * mx
            self.pitch = calib.get("pitch") or ((bars[-1]["x"] - bars[0]["x"]) / max(1, len(bars) - 1))
        else:
            w, h = size
            self.image = Image.new("RGB", (w, h), BG)
            self.plot = [20, 40, int(w * 0.84), h - 70]
            lo = min(b["low"] for b in bars)
            hi = max(b["high"] for b in bars)
            pad = (hi - lo) * 0.06 or 1
            lo, hi = lo - pad, hi + pad
            self.log = False
            self.a = -(self.plot[3] - self.plot[1]) / (hi - lo)
            self.b = self.plot[3] - self.a * lo
            span = self.plot[2] - self.plot[0]
            self.pitch = span / (len(bars) + 3)
            for i, b in enumerate(bars):
                b["x"] = self.plot[0] + self.pitch * (i + 0.5)
            self._candles()
        self.draw = ImageDraw.Draw(self.image)
        self.boxes = []
        self.k = max(1.0, (self.plot[3] - self.plot[1]) / 520)   # text scale for large screenshots

    def y(self, price):
        v = math.log(price) if self.log else price
        return self.a * v + self.b

    def x(self, bar):
        bar = float(bar)
        last = len(self.bars) - 1
        if 0 <= bar <= last and float(bar).is_integer():
            return self.bars[int(bar)]["x"]
        return self.bars[last]["x"] + (bar - last) * self.pitch

    def _candles(self):
        d = ImageDraw.Draw(self.image)
        half = max(1, int(self.pitch * 0.35))
        for b in self.bars:
            col = (38, 166, 154) if b["close"] >= b["open"] else RED
            x = b["x"]
            d.line([(x, self.y(b["high"])), (x, self.y(b["low"]))], fill=col, width=1)
            top, bot = sorted((self.y(b["open"]), self.y(b["close"])))
            d.rectangle([x - half, top, x + half, max(bot, top + 1)], fill=col)
        for i in range(6):
            yy = self.plot[1] + i * (self.plot[3] - self.plot[1]) / 5
            price = (yy - self.b) / self.a
            d.text((self.plot[2] + 8, yy - 8), f"{price:,.2f}", fill=GREY, font=font(15))

    def text(self, x, y, s, colour, size=22, anchor="ms", avoid=True):
        f = font(int(size * self.k))
        for k in range(6):
            box = self.draw.textbbox((x, y), s, font=f, anchor=anchor)
            if not avoid or not any(_hit(box, b) for b in self.boxes):
                break
            y += (-1 if anchor.endswith("s") else 1) * (box[3] - box[1] + 3)
        self.draw.text((x + 2, y + 2), s, fill=(0, 0, 0), font=f, anchor=anchor)   # shadow for contrast
        self.draw.text((x, y), s, fill=colour, font=f, anchor=anchor)
        self.boxes.append(self.draw.textbbox((x, y), s, font=f, anchor=anchor))


def _hit(a, b):
    return not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])


def _dash(d, p0, p1, colour, width=2, on=10, off=7):
    (x0, y0), (x1, y1) = p0, p1
    length = math.hypot(x1 - x0, y1 - y0) or 1
    t = 0.0
    while t < length:
        s, e = t / length, min(t + on, length) / length
        d.line([(x0 + (x1 - x0) * s, y0 + (y1 - y0) * s), (x0 + (x1 - x0) * e, y0 + (y1 - y0) * e)], fill=colour,
               width=width)
        t += on + off


def level_colour(kind, price, last):
    if kind in ("invalidation", "sl"):
        return RED
    if kind == "deciding":
        return ORANGE
    if kind == "exp_open":
        return BLUE
    if kind == "support":
        return GREEN
    if kind == "resistance":
        return RED
    return GREEN if price >= last else RED


def render(draw_spec, bars, calib=None):
    fr = Frame(bars, calib)
    d = fr.draw
    last = bars[-1]["close"]
    last_x = fr.x(len(bars) - 1)
    right = fr.image.width - 6
    tag_x = min(right, max(last_x + fr.pitch * 3, fr.plot[2] - 260)) if calib else fr.plot[2] - 4
    # zones first (under everything)
    overlay = Image.new("RGBA", fr.image.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for z in draw_spec.get("zones", []):
        col = {"supply": RED, "plan_area": GREEN, "rez": GREEN, "demand": GREEN}.get(z.get("kind"), GREEN)
        if z.get("kind") in ("plan_area", "rez") and z.get("side") == "sell":
            col = RED
        y0, y1 = sorted((fr.y(z["proximal"]), fr.y(z["distal"])))
        x0 = fr.x(z.get("from_bar", 0))
        od.rectangle([x0, y0, tag_x, y1], fill=col + (48,), outline=col + (170,), width=2)
    fr.image.paste(Image.alpha_composite(fr.image.convert("RGBA"), overlay).convert("RGB"))
    fr.draw = d = ImageDraw.Draw(fr.image)
    for z in draw_spec.get("zones", []):
        col = RED if z.get("kind") == "supply" or z.get("side") == "sell" else GREEN
        hi = max(z["proximal"], z["distal"])
        lo = min(z["proximal"], z["distal"])
        fr.text(tag_x - 4, fr.y(hi) - 4, z.get("tag") or f"{z.get('kind', 'zone')} {lo:,.0f}-{hi:,.0f}", col, 18, "rs")
    # lines
    for ln in draw_spec.get("lines", []):
        b0, b1 = bars[int(ln["from_bar"])], bars[int(ln["to_bar"])]
        p0 = (fr.x(ln["from_bar"]), fr.y(b0[ln.get("from_at", "low")]))
        p1 = (fr.x(ln["to_bar"]), fr.y(b1[ln.get("to_at", "low")]))
        end = float(ln.get("extend_to_bar", ln["to_bar"]))
        slope = (p1[1] - p0[1]) / ((p1[0] - p0[0]) or 1)
        xe = min(fr.x(end), tag_x)
        pe = (xe, p0[1] + slope * (xe - p0[0]))
        fam = ln.get("family", "elliott")
        col = {"channel_upper": RED, "channel_lower": GREEN, "trendline": GREY}.get(fam, (230, 230, 230))
        if ln.get("valid", True):
            d.line([p0, pe], fill=col, width=3)
        else:
            _dash(d, p0, pe, col, 3)
        if ln.get("tag"):
            fr.text(pe[0] - 4, pe[1] - 6, ln["tag"], col, 17, "rs")
    # levels
    for lv in draw_spec.get("levels", []):
        y = fr.y(lv["price"])
        col = level_colour(lv.get("kind", ""), lv["price"], last)
        _dash(d, (last_x + fr.pitch, y), (tag_x, y), col, 2)
        fr.text(tag_x - 4, y - 4, lv.get("text") or f"{lv['price']:,.2f}", col, 18, "rs")
    # wave labels last (on top)
    for lb in draw_spec.get("labels", []):
        b = bars[int(lb["bar"])]
        col = DEGREE.get(lb.get("degree", "current"), DEGREE["current"])
        size = {"larger": 28, "current": 25, "forming": 21}.get(lb.get("degree"), 24)
        if lb.get("at") == "high":
            fr.text(fr.x(lb["bar"]), fr.y(b["high"]) - 8, lb["text"], col, size, "ms")
        else:
            fr.text(fr.x(lb["bar"]), fr.y(b["low"]) + 8, lb["text"], col, size, "mt")
    # title + panel strip
    img = fr.image
    panel = draw_spec.get("panel", "")
    out = Image.new("RGB", (img.width, img.height + (int(46 * fr.k) if panel else 0)), BG)
    out.paste(img, (0, 0))
    od = ImageDraw.Draw(out)
    if draw_spec.get("title") and not calib:
        od.text((22, 10), draw_spec["title"], fill=(220, 220, 220), font=font(24))
    if panel:
        od.text((18, img.height + 10), panel, fill=(230, 230, 230), font=font(int(22 * fr.k)))
    return out


def main(argv):
    args = list(argv)
    calib = None
    if "--calib" in args:
        i = args.index("--calib")
        calib = json.loads(Path(args[i + 1]).read_text())
        del args[i:i + 2]
    spec = json.loads(Path(args[0]).read_text())
    bars = read_bars(args[1])
    out = render(spec, bars, calib)
    out.save(args[2])
    print(f"saved {args[2]} {out.size[0]}x{out.size[1]}")


if __name__ == "__main__":
    main(sys.argv[1:])
