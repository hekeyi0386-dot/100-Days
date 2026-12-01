#!/usr/bin/env python3
"""Suggest, for every day, which square part of the photograph its sketch shows.

A sketch is a square drawing of some part of the original photo (zoomed, cropped, shifted). We look for the square window
(position + size) of the photo whose structure (edges and darkness) best matches the ink of the sketch.
Writes suggestions to tools/framing_auto.json as {day: [cx, cy, size]} (all as fractions of the photo's width / height / short side).
These are only a starting point: every day is then checked by eye and corrected in tools/framing.json.

  python3 tools/find_framing.py [day ...]
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = 44                                                        # feature grid for the comparison


def blur(a, r):
    k = int(max(1, round(r * 3))); x = np.arange(-k, k + 1); g = np.exp(-(x * x) / (2 * r * r)); g /= g.sum()
    a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, k, mode="edge"), g, mode="valid"), 0, a.astype(np.float32))
    return np.apply_along_axis(lambda v: np.convolve(np.pad(v, k, mode="edge"), g, mode="valid"), 1, a)


def photo_maps(day):
    im = Image.open(os.path.join(ROOT, f"assets/day{day:02d}-photo.webp")).convert("L")
    k = 220 / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    L = np.asarray(im, dtype=np.float32) / 255
    gy, gx = np.gradient(blur(L, 1.0)); G = np.hypot(gx, gy)
    return L, G / (G.max() + 1e-6)


def sketch_ink(day):
    s = Image.open(os.path.join(ROOT, f"assets/day{day:02d}-sketch.webp")).convert("RGBA")
    a = np.asarray(s.split()[3], dtype=np.float32) / 255
    a = np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8), "L").resize((N, N), Image.BOX), dtype=np.float32) / 255
    return blur(a, 1.1)


def ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9
    return float((a * b).sum() / d)


def crop(arr, x, y, w):
    im = Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8), "L")
    return np.asarray(im.crop((x, y, x + w, y + w)).resize((N, N), Image.BOX), dtype=np.float32) / 255


def search(day):
    L, G = photo_maps(day); ink = sketch_ink(day); H, W = L.shape; m = min(H, W)
    best = []
    for sc in np.linspace(0.5, 1.0, 14):
        w = max(8, int(round(m * sc)))
        sx = max(1, int((W - w) / 14)) if W > w else 1; sy = max(1, int((H - w) / 14)) if H > w else 1
        for y in range(0, H - w + 1, sy):
            for x in range(0, W - w + 1, sx):
                g = blur(crop(G, x, y, w), 1.1); d = blur(1 - crop(L, x, y, w), 1.1)
                s = 0.65 * ncc(ink, g) + 0.35 * ncc(ink, d)
                if s != s: s = -1.0
                best.append((s, x, y, w))
    best.sort(reverse=True)
    picks = []
    for sc, x, y, w in best:                                    # the best few windows that differ clearly from one another
        if all(iou((x, y, w), (px, py, pw)) < 0.45 for _, px, py, pw in picks):
            picks.append((sc, x, y, w))
        if len(picks) == 3: break
    return [{"score": round(sc, 3), "cx": (x + w / 2) / W, "cy": (y + w / 2) / H, "size": w / m} for sc, x, y, w in picks]


def iou(a, b):
    ax, ay, aw = a; bx, by, bw = b
    iw = max(0, min(ax + aw, bx + bw) - max(ax, bx)); ih = max(0, min(ay + aw, by + bw) - max(ay, by)); i = iw * ih
    return i / (aw * aw + bw * bw - i)


if __name__ == "__main__":
    days = [int(a) for a in sys.argv[1:]] or list(range(1, 81))
    out = {}
    p = os.path.join(ROOT, os.environ.get("OUT", "tools/framing_auto.json"))
    if os.path.exists(p): out = json.load(open(p))
    for d in days:
        r = search(d); out[str(d)] = [[round(c["cx"], 4), round(c["cy"], 4), round(c["size"], 4), c["score"]] for c in r]
        print(d, out[str(d)], flush=True)
    json.dump(out, open(p, "w"), indent=0)
