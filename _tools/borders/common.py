"""Shared data for the border tools: vanilla's state regions, province centroids and hubs.

Run the border tools with the venv's Python (they need numpy and Pillow), e.g.
  _tools/.venv/Scripts/python.exe _tools/borders/locate.py where Carthage 36.85 10.32
The game folder is vanilla's default Steam path, or the V3_GAME environment variable."""
import glob
import os
import re

G = os.environ.get("V3_GAME", "C:/Program Files (x86)/Steam/steamapps/common/Victoria 3/game")
HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(os.path.dirname(HERE))
CENTROIDS = os.path.join(HERE, "centroids.csv")   # derived from provinces.png; git-ignored


def pid(p):
    """a province id as vanilla writes it, normalised to x1A2B3C"""
    return "x" + p.strip('"')[1:].upper()


def build_centroids():
    """each province's pixel centre and size in provinces.png, cached in centroids.csv"""
    import numpy as np
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    im = np.asarray(Image.open(G + "/map_data/provinces.png").convert("RGB")).astype(np.int64)
    h, w, _ = im.shape
    key = ((im[:, :, 0] << 16) | (im[:, :, 1] << 8) | im[:, :, 2]).ravel()
    uniq, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
    ys, xs = np.divmod(np.arange(key.size), w)
    sx = np.bincount(inv, weights=xs)
    sy = np.bincount(inv, weights=ys)
    with open(CENTROIDS, "w") as f:
        for u, c, a, b in zip(uniq, cnt, sx, sy):
            f.write("x%06X,%d,%d,%d\n" % (u, round(a / c), round(b / c), c))


def load_centroids():
    """province -> (x, y)"""
    if not os.path.exists(CENTROIDS):
        build_centroids()
    cent = {}
    for line in open(CENTROIDS):
        p, x, y, _ = line.strip().split(",")
        cent[p] = (int(x), int(y))
    return cent


def load_regions():
    """state region -> its provinces"""
    reg = {}
    for f in glob.glob(G + "/map_data/state_regions/*.txt"):
        t = open(f, encoding="utf-8-sig").read()
        for m in re.finditer(r"^(STATE_\w+)\s*=\s*\{(.*?)^\}", t, re.S | re.M):
            pm = re.search(r"provinces\s*=\s*\{([^}]*)\}", m.group(2))
            reg[m.group(1)] = [pid(p) for p in pm.group(1).split()] if pm else []
    return reg


def load_hubs():
    """(state, hub kind) -> province, and (state, hub kind) -> its English town name"""
    hubs, names = {}, {}
    for f in glob.glob(G + "/map_data/state_regions/*.txt"):
        t = open(f, encoding="utf-8-sig").read()
        for m in re.finditer(r"^(STATE_\w+)\s*=\s*\{(.*?)^\}", t, re.S | re.M):
            for k in ("city", "port", "farm", "mine", "wood"):
                h = re.search(r"\b%s\s*=\s*\"?(x[0-9A-Fa-f]{6})" % k, m.group(2))
                if h:
                    hubs[(m.group(1), k)] = pid(h.group(1))
    for f in glob.glob(G + "/localization/english/**/*.yml", recursive=True):
        for line in open(f, encoding="utf-8-sig"):
            m = re.match(r'\s*HUB_NAME_(STATE_\w+?)_(city|port|farm|mine|wood):\d*\s*"([^"]*)"', line)
            if m:
                names[(m.group(1), m.group(2))] = m.group(3)
    return hubs, names


def load_owners():
    """province -> its 1836 owner's tag"""
    owner = {}
    for f in glob.glob(G + "/common/history/states/*.txt"):
        t = re.sub(r"#[^\n]*", "", open(f, encoding="utf-8-sig").read())
        for m in re.finditer(r"country\s*=\s*c:(\w+)\s*owned_provinces\s*=\s*\{([^}]*)\}", t):
            for p in m.group(2).split():
                owner[pid(p)] = m.group(1)
    return owner
