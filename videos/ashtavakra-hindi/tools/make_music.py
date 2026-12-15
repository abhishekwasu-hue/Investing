#!/usr/bin/env python3
"""Original meditative background music, synthesised in code (no samples, no third-party recordings,
so no licence or YouTube Content-ID risk). Owner: "स्पिरिच्युअल बॅकग्राऊंड म्युझिक … मेडिटेशन करण्यासाठी
उपयुक्त … मंद आवाजामध्ये".

Layers:
- tanpura: Karplus-Strong plucked strings, classic cycle Pa - Sa - Sa - low Sa, with a bright "jawari" buzz
- singing bowl: inharmonic partials with slow beating, struck every ~25-40 s
- pad: soft sustained Sa + Pa sine chord with slow swell
usage: make_music.py OUT.wav MINUTES [--tonic 130.81] [--seed 1]
"""
import argparse
import numpy as np
import soundfile as sf

SR = 44100


def ks_pluck(freq, dur, rng, bright=0.996):
    n = int(SR * dur); p = int(round(SR / freq))
    buf = rng.uniform(-1, 1, p)
    out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        j = (i + 1) % p
        buf[i % p] = bright * 0.5 * (buf[i % p] + buf[j])
    out = np.tanh(2.2 * out) / np.tanh(2.2)      # jawari-like buzz (soft saturation adds overtones)
    env = np.minimum(1, np.arange(n) / (0.01 * SR))
    return out * env


def bowl(freq, dur):
    t = np.arange(int(SR * dur)) / SR
    parts = [(1.0, 1.0, 0.0), (2.71, 0.5, 0.9), (5.12, 0.25, 1.7), (8.33, 0.12, 2.3)]
    s = np.zeros_like(t)
    for ratio, amp, beat in parts:
        s += amp * np.sin(2 * np.pi * freq * ratio * t) * (1 + 0.3 * np.sin(2 * np.pi * beat * 0.5 * t))
    return s * np.exp(-t / (dur / 4.5)) * np.minimum(1, t / 0.005)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("minutes", type=float)
    ap.add_argument("--tonic", type=float, default=130.81)   # Sa = C3
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    N = int(SR * 60 * a.minutes) + SR * 10
    L = np.zeros(N); R = np.zeros(N)
    sa, pa = a.tonic, a.tonic * 1.5
    notes = [pa / 2, sa, sa, sa / 2]                          # Pa(lower) Sa Sa Sa(lower)
    plucks = {f: [ks_pluck(f, 7.0, rng) for _ in range(3)] for f in set(notes)}
    t, k = 0.0, 0
    cycle = 4.8
    while t < N / SR - 8:
        f = notes[k % 4]
        w = plucks[f][rng.integers(3)] * rng.uniform(0.8, 1.0)
        i = int(t * SR); m = min(len(w), N - i)
        pan = [0.35, 0.6, 0.45, 0.5][k % 4]
        L[i:i + m] += w[:m] * (1 - pan); R[i:i + m] += w[:m] * pan
        t += cycle / 4 * rng.uniform(0.97, 1.03); k += 1
    tb = rng.uniform(5, 15)
    while tb < N / SR - 20:
        b = bowl(sa * 2 * rng.choice([1.0, 1.5]), 18.0) * 0.35
        i = int(tb * SR); m = min(len(b), N - i)
        L[i:i + m] += b[:m] * 0.55; R[i:i + m] += b[:m] * 0.45
        tb += rng.uniform(25, 40)
    tt = np.arange(N) / SR
    swell = 0.5 + 0.5 * np.sin(2 * np.pi * tt / 45.0)
    pad = (np.sin(2 * np.pi * sa / 2 * tt) + 0.6 * np.sin(2 * np.pi * pa / 2 * tt) + 0.3 * np.sin(2 * np.pi * sa * tt)) * (0.06 + 0.05 * swell)
    L += pad; R += pad
    x = np.stack([L, R], 1)
    x /= np.max(np.abs(x)) + 1e-9
    fade = int(SR * 5)
    x[:fade] *= np.linspace(0, 1, fade)[:, None]; x[-fade:] *= np.linspace(1, 0, fade)[:, None]
    sf.write(a.out, (x * 0.89).astype(np.float32), SR)
    print(a.out, round(len(x) / SR / 60, 1), "min")


if __name__ == "__main__":
    main()
