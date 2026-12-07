#!/usr/bin/env python3
"""Cut a small web font out of a big TrueType CJK font, using only the Python standard library.

  python3 tools/subset_cjk.py path/to/LXGWWenKai-Regular.ttf  [extra characters]

Keeps the glyphs for every Chinese character found in src/i18n.js and in the titles / captions of data.js (plus ASCII and common
punctuation), and writes fonts/GardenKai-Regular.ttf. Run it again after adding Chinese titles or captions.
The source font used here is LXGW WenKai (SIL Open Font License 1.1): https://github.com/lxgw/LxgwWenKai
"""
import json, os, re, struct, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_tables(b):
    n = struct.unpack(">H", b[4:6])[0]
    t = {}
    for i in range(n):
        tag, _, off, ln = struct.unpack(">4sIII", b[12 + 16 * i: 28 + 16 * i])
        t[tag.decode()] = b[off:off + ln]
    return t


def parse_cmap(cm):
    """unicode -> glyph id from a (3,1) format 4 or (3,10) format 12 subtable."""
    n = struct.unpack(">H", cm[2:4])[0]
    subs = {}
    for i in range(n):
        p, e, off = struct.unpack(">HHI", cm[4 + 8 * i: 12 + 8 * i]); subs[(p, e)] = off
    out = {}
    if (3, 10) in subs:
        o = subs[(3, 10)]; ng = struct.unpack(">I", cm[o + 12:o + 16])[0]
        for k in range(ng):
            s, e, g = struct.unpack(">III", cm[o + 16 + 12 * k: o + 28 + 12 * k])
            for c in range(s, e + 1): out[c] = g + (c - s)
    elif (3, 1) in subs or (0, 3) in subs:
        o = subs.get((3, 1), subs.get((0, 3)))
        sc = struct.unpack(">H", cm[o + 6:o + 8])[0] // 2
        ends = struct.unpack(">%dH" % sc, cm[o + 14: o + 14 + 2 * sc]); p = o + 16 + 2 * sc
        starts = struct.unpack(">%dH" % sc, cm[p: p + 2 * sc]); p += 2 * sc
        deltas = struct.unpack(">%dh" % sc, cm[p: p + 2 * sc]); p += 2 * sc
        ro_at = p; ros = struct.unpack(">%dH" % sc, cm[p: p + 2 * sc])
        for s in range(sc):
            for c in range(starts[s], ends[s] + 1):
                if c == 0xFFFF: continue
                if ros[s] == 0: g = (c + deltas[s]) & 0xFFFF
                else:
                    q = ro_at + 2 * s + ros[s] + 2 * (c - starts[s]); g = struct.unpack(">H", cm[q:q + 2])[0]
                    if g: g = (g + deltas[s]) & 0xFFFF
                if g: out[c] = g
    else:
        raise SystemExit("no usable Unicode cmap")
    return out


def main(src, extra=""):
    b = open(src, "rb").read(); T = read_tables(b)
    for need in ("glyf", "loca", "head", "hhea", "hmtx", "maxp", "cmap"):
        if need not in T: raise SystemExit("not a TrueType-outline font (missing %s)" % need)
    loca_fmt = struct.unpack(">h", T["head"][50:52])[0]
    ng = struct.unpack(">H", T["maxp"][4:6])[0]
    nhm = struct.unpack(">H", T["hhea"][34:36])[0]
    if loca_fmt == 0: loca = [2 * v for v in struct.unpack(">%dH" % (ng + 1), T["loca"][:2 * (ng + 1)])]
    else: loca = list(struct.unpack(">%dI" % (ng + 1), T["loca"][:4 * (ng + 1)]))
    cmap = parse_cmap(T["cmap"])

    text = open(os.path.join(ROOT, "src/i18n.js"), encoding="utf8").read() + extra
    dp = os.path.join(ROOT, "data.js")
    if os.path.exists(dp):
        for m in re.finditer(r'"(?:title|caption)": "((?:[^"\\]|\\.)*)"', open(dp, encoding="utf8").read()):
            text += json.loads('"' + m.group(1) + '"')
    chars = {ord(c) for c in text if ord(c) > 0x7F and ord(c) < 0x10000}
    chars |= set(range(0x20, 0x7F)) | set(map(ord, "，。、；：？！“”‘’（）—…·《》「」『』～　"))
    chars = sorted(c for c in chars if c in cmap)
    miss = sorted(c for c in {ord(x) for x in text if ord(x) > 0x7F} if c not in cmap and c < 0x10000)
    if miss: print("not in the font:", "".join(map(chr, miss)))

    # glyph closure (composites pull in their parts)
    keep = {0} | {cmap[c] for c in chars}
    def gdata(g): return T["glyf"][loca[g]:loca[g + 1]]
    todo = list(keep)
    while todo:
        g = todo.pop(); d = gdata(g)
        if len(d) >= 10 and struct.unpack(">h", d[:2])[0] < 0:
            p = 10
            while True:
                fl, gi = struct.unpack(">HH", d[p:p + 4]); p += 4
                if gi not in keep: keep.add(gi); todo.append(gi)
                p += 4 if fl & 1 else 2
                p += 8 if fl & 0x80 else 4 if fl & 0x40 else 2 if fl & 0x08 else 0
                if not fl & 0x20: break
    order = sorted(keep); new = {g: i for i, g in enumerate(order)}

    glyf = bytearray(); newloca = []
    for g in order:
        d = bytearray(gdata(g))
        if len(d) >= 10 and struct.unpack(">h", d[:2])[0] < 0:
            p = 10
            while True:
                fl, gi = struct.unpack(">HH", d[p:p + 4]); d[p + 2:p + 4] = struct.pack(">H", new[gi]); p += 4
                p += 4 if fl & 1 else 2
                p += 8 if fl & 0x80 else 4 if fl & 0x40 else 2 if fl & 0x08 else 0
                if not fl & 0x20: break
        newloca.append(len(glyf)); glyf += d
        while len(glyf) % 4: glyf.append(0)
    newloca.append(len(glyf))

    hm = T["hmtx"]; hmtx = bytearray()
    for g in order:
        if g < nhm: adv, lsb = struct.unpack(">Hh", hm[4 * g:4 * g + 4])
        else:
            adv = struct.unpack(">H", hm[4 * (nhm - 1):4 * nhm])[0]; lsb = struct.unpack(">h", hm[4 * nhm + 2 * (g - nhm):4 * nhm + 2 * (g - nhm) + 2])[0]
        hmtx += struct.pack(">Hh", adv, lsb)

    # cmap: one format-4 segment per character
    segs = sorted((c, new[cmap[c]]) for c in chars)
    sc = len(segs) + 1; sr = 2 * (1 << (sc.bit_length() - 1)); es = (sc.bit_length() - 1)
    f4 = struct.pack(">HHHHHHH", 4, 16 + 8 * sc, 0, sc * 2, sr, es, sc * 2 - sr)
    f4 += b"".join(struct.pack(">H", c) for c, _ in segs) + struct.pack(">H", 0xFFFF) + b"\0\0"
    f4 += b"".join(struct.pack(">H", c) for c, _ in segs) + struct.pack(">H", 0xFFFF)
    f4 += b"".join(struct.pack(">h", ((g - c + 0x8000) & 0xFFFF) - 0x8000) for c, g in segs) + struct.pack(">h", 1)
    f4 += b"\0\0" * sc
    cm = struct.pack(">HHHHI", 0, 1, 3, 1, 12) + f4

    head = bytearray(T["head"]); head[8:12] = b"\0\0\0\0"; head[50:52] = struct.pack(">h", 1)
    hhea = bytearray(T["hhea"]); hhea[34:36] = struct.pack(">H", len(order))
    maxp = bytearray(T["maxp"]); maxp[4:6] = struct.pack(">H", len(order))
    post = bytearray(T["post"][:32]) if "post" in T else bytearray(32); post[0:4] = struct.pack(">I", 0x00030000)

    out = {"cmap": cm, "glyf": bytes(glyf), "head": bytes(head), "hhea": bytes(hhea), "hmtx": bytes(hmtx),
           "loca": struct.pack(">%dI" % len(newloca), *newloca), "maxp": bytes(maxp), "post": bytes(post)}
    for k in ("OS/2", "name", "cvt ", "fpgm", "prep", "gasp"):
        if k in T: out[k] = T[k]
    tags = sorted(out); n = len(tags)
    es2 = n.bit_length() - 1; sr2 = 16 * (1 << es2)
    hdr = struct.pack(">IHHHH", 0x00010000, n, sr2, es2, n * 16 - sr2)
    off = 12 + 16 * n; recs = b""; body = b""
    def csum(d):
        d = d + b"\0" * (-len(d) % 4); return sum(struct.unpack(">%dI" % (len(d) // 4), d)) & 0xFFFFFFFF
    for tg in tags:
        d = out[tg]; recs += struct.pack(">4sIII", tg.encode(), csum(d), off + len(body), len(d)); body += d + b"\0" * (-len(d) % 4)
    font = bytearray(hdr + recs + body)
    adj = (0xB1B0AFBA - csum(bytes(font))) & 0xFFFFFFFF
    hp = 12 + 16 * n + sum(len(out[t]) + (-len(out[t]) % 4) for t in tags[:tags.index("head")])
    font[hp + 8:hp + 12] = struct.pack(">I", adj)
    dst = os.path.join(ROOT, "fonts", "GardenKai-Regular.ttf"); open(dst, "wb").write(font)
    print(f"{len(chars)} characters, {len(order)} glyphs, {len(font) / 1024:.0f} KB -> {dst}")


if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    main(sys.argv[1], "".join(sys.argv[2:]))
