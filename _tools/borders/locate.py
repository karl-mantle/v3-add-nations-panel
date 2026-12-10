"""Place real towns on vanilla's province map, and estimate each province's latitude and longitude.

  locate.py fit                      how far each hub anchor is from the fit (misplaced hubs are dropped)
  locate.py ll STATE ...             each province of the states, north to south, with its latitude/longitude
  locate.py where NAME LAT LON ...   the province and state holding each real town

Vanilla's map is not a standard projection, so this fits it locally: real towns are anchored at the
hubs named after them (A below, about 250 around the Mediterranean, the Near East and the Caucasus),
anchors more than 2.5 sigma off a global cubic fit are dropped (vanilla places hubs only roughly:
Upper Andalusia's Malaga and Almeria are swapped), and each query fits an affine map to its eight
nearest anchors. It is good to about a fifth of a degree where anchors are dense, worse in empty
deserts (about a degree south in the Egyptian desert). Add anchors for a new region: the hubs'
English names are in vanilla's HUB_NAME_ localisation (common.load_hubs)."""
import sys

import numpy as np

from common import load_centroids, load_hubs, load_regions, G

A = {  # (state, hub kind) -> (lat, lon) of the town the hub is named after
 "LOWER_ANDALUSIA": {"city": (37.39, -5.99), "port": (36.53, -6.29), "farm": (37.88, -4.78), "mine": (37.26, -6.95), "wood": (37.54, -5.08)},
 "UPPER_ANDALUSIA": {"city": (37.18, -3.60), "port": (36.14, -5.35), "farm": (36.84, -2.46), "mine": (36.72, -4.42), "wood": (37.77, -3.79)},
 "MURCIA": {"city": (37.99, -1.13), "port": (37.60, -0.99), "farm": (38.99, -1.86), "mine": (37.60, -1.31), "wood": (38.51, -1.70)},
 "VALENCIA": {"city": (39.47, -0.38), "port": (38.97, -0.18), "farm": (38.35, -0.48)},
 "NEW_CASTILE": {"city": (40.42, -3.70), "farm": (39.86, -4.02), "mine": (38.99, -3.93), "wood": (40.07, -2.13)},
 "EXTREMADURA": {"city": (38.88, -6.97), "farm": (38.92, -6.34), "wood": (39.47, -6.37)},
 "ALENTEJO": {"city": (38.57, -7.91), "port": (37.02, -7.93), "mine": (38.02, -7.86)},
 "TUNISIA": {"city": (36.81, 10.18), "port": (34.74, 10.76), "farm": (33.88, 10.10), "mine": (35.17, 8.84), "wood": (36.73, 9.18)},
 "CONSTANTINE": {"city": (36.36, 6.61), "port": (36.90, 7.76), "farm": (36.75, 5.08), "mine": (35.40, 8.12), "wood": (36.19, 5.41)},
 "ALGIERS": {"city": (36.75, 3.06), "port": (36.61, 2.19), "farm": (36.26, 2.75), "mine": (34.67, 3.26)},
 "TRIPOLI": {"city": (32.89, 13.19), "port": (32.38, 15.09), "farm": (31.21, 16.59), "mine": (30.13, 9.50), "wood": (32.53, 13.02)},
 "LIBYA": {"city": (32.12, 20.07), "port": (32.77, 22.64), "farm": (32.50, 20.83), "mine": (24.20, 23.30), "wood": (32.76, 21.74)},
 "MATRUH": {"city": (31.55, 25.16), "port": (31.35, 27.24), "farm": (31.03, 28.43), "mine": (29.20, 25.52), "wood": (31.61, 25.93)},
 "MIDDLE_EGYPT": {"city": (29.07, 31.10), "port": (29.97, 32.55), "farm": (27.18, 31.18)},
 "UPPER_EGYPT": {"city": (25.69, 32.64), "port": (26.75, 33.94), "farm": (23.13, 35.59), "mine": (24.98, 32.87)},
 "EGYPTIAN_DESERT": {"city": (24.09, 32.90), "farm": (22.34, 31.63), "mine": (25.44, 30.55)},
 "SINAI": {"city": (31.26, 32.30), "port": (29.97, 32.55), "farm": (29.90, 33.75), "mine": (28.24, 33.62), "wood": (31.13, 33.80)},
 "TRANSJORDAN": {"city": (32.04, 35.73), "port": (29.53, 35.00), "farm": (31.18, 35.70), "mine": (30.20, 35.73), "wood": (30.84, 35.60)},
 "SYRIA": {"city": (33.51, 36.29), "farm": (34.73, 36.71), "mine": (35.13, 36.75), "wood": (35.01, 37.05)},
 "PALESTINE": {"city": (31.77, 35.21), "port": (32.05, 34.75), "farm": (31.50, 34.47), "mine": (31.53, 35.10), "wood": (32.93, 35.08)},
 "LEBANON": {"city": (33.89, 35.50), "port": (34.44, 35.83), "wood": (33.56, 35.37)},
 "ALEPPO": {"city": (36.20, 37.16), "port": (34.89, 35.89), "mine": (36.20, 36.16), "wood": (36.59, 36.17)},
 "DEIR_EZ_ZOR": {"city": (35.33, 40.14), "farm": (36.85, 40.07), "mine": (34.45, 40.92), "wood": (35.95, 39.01)},
 "DIYARBAKIR": {"city": (38.35, 38.31), "farm": (37.16, 38.79), "mine": (37.57, 43.74), "wood": (37.91, 40.24)},
 "ERZURUM": {"city": (39.90, 41.27), "farm": (38.50, 43.38), "mine": (39.75, 39.49), "wood": (38.74, 41.49)},
 "KARS": {"city": (40.60, 43.10), "port": (41.64, 41.64), "farm": (41.11, 42.70), "mine": (39.92, 44.04)},
 "TRABZON": {"city": (40.98, 37.88), "port": (40.91, 38.39), "farm": (41.29, 36.33), "mine": (41.02, 40.52)},
 "ADANA": {"city": (37.00, 35.32), "farm": (36.38, 33.93), "mine": (37.45, 35.82), "wood": (37.06, 37.38)},
 "MOSUL": {"city": (36.34, 43.13), "farm": (36.19, 44.01), "mine": (35.47, 44.39), "wood": (35.56, 45.44)},
 "CRIMEA": {"city": (44.95, 34.10), "port": (44.60, 33.52), "farm": (45.20, 33.36), "mine": (45.36, 36.47), "wood": (45.03, 35.38)},
 "TAURIDA": {"city": (47.84, 35.14), "port": (47.10, 37.55), "farm": (46.76, 33.37), "mine": (48.57, 39.31), "wood": (48.59, 38.00)},
 "AL_RIF": {"city": (35.76, -5.83), "port": (35.29, -2.94), "farm": (35.89, -5.32), "mine": (34.21, -4.01)},
 "ORAN": {"city": (35.40, 0.14), "port": (35.70, -0.63), "farm": (35.93, 0.09), "wood": (34.88, -1.32)},
 "EASTERN_THRACE": {"city": (41.01, 28.98), "port": (40.41, 26.67), "farm": (41.68, 26.56), "mine": (41.74, 27.22), "wood": (41.62, 28.10)},
 "ATTICA": {"city": (37.98, 23.73), "port": (38.37, 21.43), "farm": (38.90, 22.43), "mine": (38.46, 23.60)},
 "SICILY": {"city": (38.12, 13.36), "port": (38.19, 15.55), "farm": (37.50, 15.09), "mine": (37.49, 14.06), "wood": (37.98, 12.96)},
 "LAZIO": {"city": (41.90, 12.50), "farm": (41.64, 13.35), "mine": (42.56, 12.65), "wood": (42.42, 12.10)},
 "SARDINIA": {"city": (40.73, 8.56), "port": (39.22, 9.12), "farm": (39.17, 8.52), "mine": (40.32, 9.33), "wood": (39.90, 8.59)},
 "CYPRUS": {"city": (35.17, 33.36), "port": (34.92, 33.63)},
 "CRETE": {"city": (35.34, 25.13)},
 "KONYA": {"city": (37.87, 32.48), "port": (36.90, 30.70), "farm": (37.78, 29.09), "mine": (38.76, 30.54), "wood": (39.78, 30.52)},
 "AYDIN": {"city": (38.42, 27.14), "port": (40.15, 26.41), "farm": (38.61, 27.43), "mine": (37.22, 28.36), "wood": (37.85, 27.85)},
 "ANKARA": {"city": (38.72, 35.49), "farm": (39.75, 37.02), "mine": (39.82, 34.81), "wood": (39.93, 32.86)},
 "HUDAVENDIGAR": {"city": (40.19, 29.06), "port": (40.77, 29.92), "farm": (40.23, 27.24), "mine": (40.14, 29.98), "wood": (39.65, 27.88)},
 "KASTAMONU": {"city": (41.38, 33.78), "port": (42.03, 35.15), "farm": (40.74, 31.61), "mine": (40.60, 33.62), "wood": (41.28, 31.42)},
 "BULGARIA": {"city": (42.70, 23.32), "port": (43.21, 27.92), "farm": (43.27, 26.92), "mine": (43.08, 25.63), "wood": (43.42, 24.62)},
 "PELOPONNESE": {"city": (37.51, 22.38), "port": (37.04, 22.11), "farm": (37.94, 22.93), "wood": (38.25, 21.73)},
 "CAMPANIA": {"city": (40.85, 14.27), "port": (40.68, 14.77), "farm": (41.07, 14.33), "wood": (40.64, 15.80)},
 "APULIA": {"city": (41.12, 16.87), "port": (40.47, 17.24), "farm": (41.46, 15.55), "mine": (41.15, 15.09), "wood": (40.35, 18.17)},
 "VENETIA": {"city": (45.44, 10.99), "port": (45.44, 12.32), "farm": (45.41, 11.88), "mine": (45.07, 11.79), "wood": (45.67, 12.24)},
 "PIEDMONT": {"city": (45.07, 7.69), "port": (44.41, 8.93), "farm": (44.91, 8.61), "mine": (45.45, 8.62), "wood": (44.38, 7.54)},
 "DALMATIA": {"city": (43.51, 16.44), "port": (44.12, 15.23)},
 "CROATIA": {"city": (45.81, 15.98), "port": (45.33, 14.44), "farm": (45.47, 16.37)},
 "BOSNIA": {"city": (43.86, 18.41), "farm": (44.77, 17.19), "mine": (43.34, 17.81), "wood": (44.73, 18.09)},
 "ALBANIA": {"city": (41.33, 19.82), "port": (41.32, 19.45), "farm": (40.72, 19.56), "mine": (42.07, 19.51), "wood": (40.70, 19.95)},
 "MACEDONIA": {"city": (40.52, 22.20), "port": (40.64, 22.94), "mine": (40.78, 21.41)},
 "DOBRUDJA": {"city": (45.18, 28.80), "port": (44.17, 28.63), "mine": (43.57, 27.83), "wood": (44.12, 27.26)},
 "FEZ": {"city": (34.03, -5.00), "port": (34.02, -6.84), "farm": (33.90, -5.55), "wood": (34.26, -6.58)},
 "ELIZAVETPOL": {"city": (40.68, 46.36), "farm": (41.20, 47.17), "mine": (41.09, 45.37), "wood": (39.76, 46.75)},
 "TABRIZ": {"city": (38.08, 46.29), "farm": (37.39, 46.24), "mine": (36.68, 48.48), "wood": (38.25, 48.29)},
 # southern Africa
 "BOTSWANA": {"city": (-24.65, 25.97), "farm": (-21.70, 21.64), "mine": (-22.39, 26.71), "wood": (-19.98, 23.42)},
 "NORTHERN_CAPE": {"city": (-30.59, 23.50), "farm": (-28.74, 24.77), "mine": (-30.65, 24.01), "wood": (-25.85, 25.64)},
 "TRANSVAAL": {"city": (-25.75, 28.19), "farm": (-25.43, 31.95), "mine": (-25.67, 27.24), "wood": (-26.20, 28.05)},
 "HEREROLAND": {"city": (-20.46, 16.65), "port": (-22.68, 14.53), "farm": (-17.91, 15.95), "mine": (-22.56, 17.08), "wood": (-17.92, 19.77)},
 "NAMAQUALAND": {"city": (-23.32, 17.08), "port": (-26.65, 15.16), "farm": (-24.63, 17.96), "mine": (-26.58, 18.13), "wood": (-22.45, 18.97)},
 "ZAMBEZI": {"city": (-17.83, 31.05), "farm": (-20.15, 28.58), "mine": (-19.45, 29.82), "wood": (-18.36, 26.50)},
 "VRYSTAAT": {"city": (-29.12, 26.21), "farm": (-28.23, 28.31), "mine": (-30.42, 26.83), "wood": (-28.27, 29.13)},
 "CAPE_COLONY": {"city": (-33.92, 18.42), "port": (-33.96, 22.46), "farm": (-29.25, 16.87), "mine": (-29.66, 17.89), "wood": (-33.65, 19.45)},
 "ZULULAND": {"city": (-28.33, 31.42), "port": (-29.86, 31.03)},
}


cent = load_centroids()
hubs, _names = load_hubs()


def anchors():
    out = []
    for st, d in A.items():
        for k, (lat, lon) in d.items():
            p = hubs.get(("STATE_" + st, k))
            if p and p in cent:
                out.append((st + ":" + k, lat, lon) + cent[p])
    return out


def terms(u, v):
    return np.stack([np.ones_like(u), u, v, u * u, u * v, v * v, u ** 3, u * u * v, u * v * v, v ** 3], 1)


def fit():
    """drop the anchors a global cubic fit says are misplaced; returns them, their errors and the kept mask"""
    an = anchors()
    lat = np.array([a[1] for a in an]); lon = np.array([a[2] for a in an])
    x = np.array([a[3] for a in an], float); y = np.array([a[4] for a in an], float)
    keep = np.ones(len(an), bool)
    for _ in range(6):
        M = terms(lon[keep] / 10, lat[keep] / 10)
        cx = np.linalg.lstsq(M, x[keep], rcond=None)[0]
        cy = np.linalg.lstsq(M, y[keep], rcond=None)[0]
        Mall = terms(lon / 10, lat / 10)
        r = np.hypot(Mall @ cx - x, Mall @ cy - y)
        s = np.sqrt(np.mean(r[keep] ** 2))
        keep = r < max(2.5 * s, 6)
    return an, r, keep


AN, R, KEEP = fit()
_kept = [(a[1], a[2], a[3], a[4]) for a, k in zip(AN, KEEP) if k]
_LL = np.array([[a[0], a[1]] for a in _kept])
_XY = np.array([[a[2], a[3]] for a in _kept], float)


def _local(src, dst, q, k=8):
    """affine map src -> dst fitted on the k anchors nearest q, weighted by closeness"""
    d = np.hypot(*(src - q).T)
    i = np.argsort(d)[:k]
    w = 1 / (d[i] + d[i].mean() * 0.3)
    M = np.c_[np.ones(len(i)), src[i]] * w[:, None]
    c = np.linalg.lstsq(M, dst[i] * w[:, None], rcond=None)[0]
    return np.r_[1, q] @ c


def to_px(lat, lon):
    x, y = _local(_LL[:, ::-1] * 15, _XY, np.array([lon, lat]) * 15)
    return float(x), float(y)


def to_ll(x, y):
    lon, lat = _local(_XY, _LL[:, ::-1], np.array([x, y], float))
    return float(lat), float(lon)


def province_ll(p):
    """a province's estimated (latitude, longitude), from its centre"""
    return to_ll(*cent[p])


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "fit":
        for a, r, k in sorted(zip(AN, R, KEEP), key=lambda t: -t[1]):
            print("%-24s %6.1f px %s" % (a[0], r, "" if k else "DROPPED"))
        print("kept", KEEP.sum(), "of", len(AN))
    elif cmd == "ll":
        reg = load_regions()
        for s in sys.argv[2:]:
            print("==", s, len(reg[s]))
            for la, lo, p in sorted(((*province_ll(p), p) for p in reg[s]), reverse=True):
                print("  %s  lat %6.2f  lon %7.2f" % (p, la, lo))
    elif cmd == "where":
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(G + "/map_data/provinces.png").convert("RGB")
        st = {p: s for s, ps in load_regions().items() for p in ps}
        a = sys.argv[2:]
        for i in range(0, len(a), 3):
            name, la, lo = a[i], float(a[i + 1]), float(a[i + 2])
            x, y = to_px(la, lo)
            r, g, b = im.getpixel((int(round(x)), int(round(y))))
            p = "x%02X%02X%02X" % (r, g, b)
            print("%-18s %6.2f %7.2f -> (%5.0f,%5.0f) %s %s" % (name, la, lo, x, y, p, st.get(p, "sea/none")))
    else:
        sys.exit(__doc__)
