"""Draw part of vanilla's province map to check a border.

  map.py OUT.png STATE ... [--hl x1A2B3C ...]   the states, shaded by state, highlighted provinces red
  map.py OUT.png --entry ID                     an entry's land in red over every state it touches,
                                                read from the generated spawn event (regenerate first)
Each province is labelled with its id; small crops are scaled up."""
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw

from common import G, MOD, load_centroids, load_regions

Image.MAX_IMAGE_PIXELS = None


def entry_provinces(eid):
    ev = open(os.path.join(MOD, "events/anp_panel_spawn_events.txt"), encoding="utf-8-sig").read()
    i = ev.index("set_variable = anp_nation_%s" % eid.lower())
    j = ev.rfind("\nanp_panel.", 0, i)
    k = ev.find("\nanp_panel.", i)
    return sorted({"x" + p[1:].upper() for p in re.findall(r"\bx[0-9A-Fa-f]{6}\b", ev[j:k if k > 0 else None])})


def draw(out, states, hl, reg, cent):
    ps = [p for s in states for p in reg[s]]
    xs = [cent[p][0] for p in ps]
    ys = [cent[p][1] for p in ps]
    x0, x1, y0, y1 = min(xs) - 80, max(xs) + 80, min(ys) - 80, max(ys) + 80
    im = np.asarray(Image.open(G + "/map_data/provinces.png").convert("RGB"))[y0:y1, x0:x1].astype(np.int64)
    key = (im[:, :, 0] << 16) | (im[:, :, 1] << 8) | im[:, :, 2]
    out_im = np.full(im.shape, 60, dtype=np.uint8)
    pal = {}
    for i, s in enumerate(states):
        for p in reg[s]:
            pal[int(p[1:], 16)] = (90 + 40 * (i % 4), 90 + 30 * (i % 3), 120)
    for p in hl:
        pal[int(p[1:], 16)] = (220, 60, 60)
    for k, c in pal.items():
        out_im[key == k] = c
    out_im[1:, :][key[1:, :] != key[:-1, :]] = (20, 20, 20)     # borders
    out_im[:, 1:][key[:, 1:] != key[:, :-1]] = (20, 20, 20)
    img = Image.fromarray(out_im)
    sc = max(1, int(900 / max(img.size)))
    img = img.resize((img.width * sc, img.height * sc))
    d = ImageDraw.Draw(img)
    for p in ps:
        x, y = cent[p]
        d.text(((x - x0) * sc - 18, (y - y0) * sc - 5), p[1:], fill=(255, 255, 255))
    img.save(out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, rest = sys.argv[1], sys.argv[2:]
    reg, cent = load_regions(), load_centroids()
    if rest[0] == "--entry":
        hl = entry_provinces(rest[1])
        st = {p: s for s, ps in reg.items() for p in ps}
        states = sorted({st[p] for p in hl if p in st})
        print(len(hl), "provinces in", len(states), "states")
    else:
        hl = rest[rest.index("--hl") + 1:] if "--hl" in rest else []
        states = rest[:rest.index("--hl")] if "--hl" in rest else rest
    draw(out, states, hl, reg, cent)
    print("wrote", out)
