#!/usr/bin/env python3
"""
Draws the flags shown in the Nations panel's Historical and Fantasy tabs (POTENTIAL_NATIONS in nations.py).
All Tags rows show the game's own flag for their tag (CountryDefinition.GetFlag('release')), so they are not
drawn; ALL_TAGS is still read for an overlord's canton when the overlord is absent in 1836.

The game's UI can only draw the flag of a country that exists, so this draws each entry's vanilla
coat of arms (common/coat_of_arms) into gfx/interface/anp_flags/<id>.dds, which the panel shows.
An entry's "flag" names the coat of arms (e.g. "GER_monarchy"); without one it is the tag's default
from common/flag_definitions (a definition with no trigger), else the coat of arms named after the tag.
An All Tags nation gets the flag its laws give it: the highest-priority definition whose trigger its laws, religion
and cultures meet (anything else a trigger tests, such as an overlord or a dynasty, counts as false).

It reproduces the coat of arms format closely enough for a small flag: patterns (red = colour 1,
green = colour 2, blue = colour 3), coloured emblems (alpha = shape, green blends colour 1 into
colour 2, red into colour 3, blue = shading), textured emblems, instances (position, scale,
rotation, mirroring), masks, sub coats of arms and @ variables.

Usage (needs Pillow and numpy, from the venv):
    _tools/.venv/Scripts/python.exe _tools/render_flags.py "<game>" . [--sheet]
--sheet also writes _previews/flags.png with every flag and its name, to check them by eye.
"""
import os, re, sys, glob, colorsys, math

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nations import POTENTIAL_NATIONS, ALL_TAGS, ALL_TAGS_LAWS, ALL_TAGS_REPUBLICS   # noqa: E402

W, H = 144, 96                       # 3:2 like vanilla flags; a multiple of 4 for DXT5
FALLBACK_COA = "SPA_anarchist"       # drawn for entries with no coat of arms: a black and red diagonal
OUT_DIR = "gfx/interface/anp_flags"

GAME, MOD = sys.argv[1], sys.argv[2]
C = os.path.join(GAME, "common")
GFX = os.path.join(GAME, "gfx", "coat_of_arms")


# ---------------------------------------------------------------- a small Paradox script parser
TOKEN = re.compile(r'@\[[^\]]*\]|"[^"]*"|[{}=]|[^\s{}="]+')     # @[ expressions ] may hold spaces


def tokens(text):
    text = re.sub(r"#[^\n]*", "", text)
    return TOKEN.findall(text)


def parse(toks, i=0):
    """-> ([(key, value)], next index). A value is a string, a list of pairs (a block), a list of
    bare values (e.g. { 0.5 0.5 }), or ("color", kind, [n, n, n])."""
    out = []
    while i < len(toks):
        t = toks[i]
        if t == "}":
            return out, i + 1
        if i + 1 < len(toks) and toks[i + 1] == "=":
            key, i = t.strip('"'), i + 2
            v = toks[i]
            if v == "{":
                val, i = block(toks, i + 1)
            elif v in ("rgb", "hsv", "hsv360") and toks[i + 1] == "{":
                j = toks.index("}", i)
                val, i = ("color", v, [float(x) for x in toks[i + 2:j]]), j + 1
            else:
                val, i = v.strip('"'), i + 1
            out.append((key, val))
        else:
            out.append((None, t.strip('"')))
            i += 1
    return out, i


def block(toks, i):
    items, i = parse(toks, i)
    if items and all(k is None for k, _ in items):
        return [v for _, v in items], i          # a list of bare values
    return items, i


def get(items, key, default=None):
    for k, v in items:
        if k == key:
            return v
    return default


def get_all(items, key):
    return [v for k, v in items if k == key]


# ---------------------------------------------------------------- vanilla data
variables = {}
coas = {}
# vanilla's, then Added Flavour's (copied into common/ by the generator: its own countries' and the
# panel's coats of arms vanilla has none for, and its extra flags)
for f in sorted(glob.glob(os.path.join(C, "coat_of_arms", "coat_of_arms", "*.txt"))) + \
        sorted(glob.glob(os.path.join(MOD, "common", "coat_of_arms", "coat_of_arms", "*.txt"))):
    text = open(f, encoding="utf-8-sig").read()
    # @variables, at the top of a file or inside a coat of arms (treated as global: names are unique)
    for name, val in re.findall(r"@(\w+)\s*=\s*(@\[[^\]]*\]|[^\s{}#]+)", re.sub(r"#[^\n]*", "", text)):
        variables[name] = val
    items, _ = parse(tokens(text))
    for k, v in items:
        if k and not k.startswith("@") and isinstance(v, list):
            coas[k] = v


def number(v):
    """A number, an @variable or an @[expression]."""
    if isinstance(v, (int, float)):
        return float(v)
    v = v.strip()
    if v.startswith("@["):
        expr = re.sub(r"[A-Za-z_]\w*", lambda m: repr(number("@" + m.group(0))), v[2:-1])
        assert re.match(r"^[\d\s.+\-*/()e']+$", expr), expr
        return float(eval(expr.replace("'", "")))
    if v.startswith("@"):
        return number(variables[v[1:]])
    return float(v)


named = {}
for f in glob.glob(os.path.join(C, "named_colors", "*.txt")):
    items, _ = parse(tokens(open(f, encoding="utf-8-sig").read()))
    for k, v in items:
        if k == "colors":
            named.update(dict(v))


def rgb(c):
    """A colour value (a name, or ("color", kind, values)) as an array of three 0-1 floats."""
    if isinstance(c, str):
        c = named.get(c, ("color", "rgb", [1, 0, 1]))       # unknown names show as magenta
    _, kind, v = c
    v = [float(x) for x in v]                                # some named colours parse as text
    if kind == "hsv360":
        r = colorsys.hsv_to_rgb(v[0] / 360.0, min(v[1] / 100.0, 1), min(v[2] / 100.0, 1))
    elif kind == "hsv":
        r = colorsys.hsv_to_rgb(*v)
    else:
        r = [x / 255.0 for x in v] if any(x > 1 for x in v) else v
    return np.array(r, dtype=float)


def script(f):
    """A trigger file's items; comparisons (?=, >=, <, ...) read as '=', which the evaluator ignores."""
    return parse(tokens(re.sub(r"[?!<>]=|[<>]", "=", open(f, encoding="utf-8-sig").read())))[0]


flag_defs = {}       # tag -> [(priority, trigger or None, coa)]
subject_cantons = {}  # coa -> the canton a country with that flag puts on its subjects' flags
# vanilla's, each replaced by Added Flavour's file of the same name if it has one (copied into common/ by
# the generator; its 00_flag_definitions.txt holds vanilla's with its own countries' flags added), as in game
_fd_files = {os.path.basename(f): f for f in glob.glob(os.path.join(C, "flag_definitions", "*.txt"))}
_fd_files.update({os.path.basename(f): f for f in glob.glob(os.path.join(MOD, "common", "flag_definitions", "*.txt"))})
for f in [_fd_files[n] for n in sorted(_fd_files)]:
    for k, v in script(f):
        if k and isinstance(v, list):
            defs = [d for d in get_all(v, "flag_definition") if isinstance(d, list)]
            flag_defs[k] = [(number(get(d, "priority", 0)), get(d, "trigger"), get(d, "coa")) for d in defs]
            for d in defs:
                subject_cantons.setdefault(get(d, "coa"), get(d, "subject_canton") or get(d, "coa"))

# What a placed nation's flag trigger can see: its laws (and their variants' parents), its tag,
# religion and cultures. Anything else (dynasties, overlords, land, wars) counts as false, so a
# flag needing it is not picked; "x = no" on such a thing holds.
scripted = {}
for f in glob.glob(os.path.join(C, "scripted_triggers", "*.txt")):
    for k, v in script(f):
        if k and isinstance(v, list):
            scripted[k] = v
law_parent, law_group = {}, {}
for f in glob.glob(os.path.join(C, "laws", "*.txt")):
    for k, v in script(f):
        if k and isinstance(v, list):
            law_group[k] = get(v, "group")
            if get(v, "parent"):
                law_parent[k] = get(v, "parent")
country_def = {}
# vanilla's, then Added Flavour's own countries (copied into common/ by the generator)
for f in glob.glob(os.path.join(C, "country_definitions", "*.txt")) + \
        glob.glob(os.path.join(MOD, "common", "country_definitions", "*.txt")):
    for k, v in script(f):
        if k and isinstance(v, list):
            country_def[k] = v

# Vanilla's 1836 start, for the canton an overlord puts on its subjects' flags (its flag as it was at
# the start, e.g. GBR's 1801 Union Flag, as it holds Irish land): each country's laws (its history's
# activate_law, and those of the scripted effects it runs, a later law replacing one of its group),
# variables, and states held, with the homelands of each state.
scripted_effects = {}
for f in glob.glob(os.path.join(C, "scripted_effects", "*.txt")):
    for k, v in script(f):
        if k and isinstance(v, list):
            scripted_effects[k] = v
history_1836 = {}                     # tag -> {"laws": {group: law}, "variables": set, "states": set}


def run_history(items, h, depth=0):
    for k, v in items:
        if k == "activate_law" and isinstance(v, str):
            law = v.split(":")[-1]
            h["laws"][law_group.get(law, law)] = law
        elif k == "set_variable":
            h["variables"].add(v if isinstance(v, str) else get(v, "name"))
        elif k in scripted_effects and v == "yes" and depth < 5:
            run_history(scripted_effects[k], h, depth + 1)
        elif isinstance(v, list) and k not in ("limit", "trigger"):
            run_history([x for x in v if isinstance(x, tuple)], h, depth)


for f in glob.glob(os.path.join(C, "history", "countries", "*.txt")):
    for top, body in script(f):
        for k, v in (body if isinstance(body, list) else []):
            if k and k.startswith("c:") and isinstance(v, list):
                h = history_1836.setdefault(k[2:], {"laws": {}, "variables": set(), "states": set()})
                run_history(v, h)
state_homelands = {}
for f in glob.glob(os.path.join(C, "history", "states", "*.txt")):
    for top, body in script(f):
        for k, v in (body if isinstance(body, list) else []):
            if k and k.startswith("s:") and isinstance(v, list):
                st = k[2:]
                state_homelands.setdefault(st, set()).update(
                    x.split(":")[-1] for x in get_all(v, "add_homeland") if isinstance(x, str))
                for cs in get_all(v, "create_state"):
                    owner = get(cs, "country") if isinstance(cs, list) else None
                    if owner and owner[2:] in history_1836:
                        history_1836[owner[2:]]["states"].add(st)


def holds(items, ctx):
    """Whether every item of a trigger block holds for ctx (dict: tag, laws, religion, cultures, and
    for vanilla's 1836 start variables and states)."""
    return all(leaf(k, v, ctx) for k, v in items if k)


def leaf(k, v, ctx):
    if k in ("AND", "scope:actor", "root", "this"):
        return holds(v, ctx) if isinstance(v, list) else True
    if k == "OR":
        return any(leaf(a, b, ctx) for a, b in v if a)
    if k in ("NOT", "NOR"):
        return not any(leaf(a, b, ctx) for a, b in v if a)
    if k == "NAND":
        return not holds(v, ctx)
    if k == "exists":
        return v in ("scope:actor", "root", "this")
    if k in ("has_law", "has_law_or_variant") and isinstance(v, str):
        law = v.split(":")[-1]
        return any(l == law or (k == "has_law_or_variant" and law_parent.get(l) == law) for l in ctx["laws"])
    if k == "religion" or k == "has_state_religion":
        return isinstance(v, str) and v.split(":")[-1] == ctx["religion"]
    if k in ("country_has_primary_culture", "has_primary_culture"):
        return isinstance(v, str) and v.split(":")[-1] in ctx["cultures"]
    if k == "is_country_type":
        return v == ctx["country_type"]
    if k == "has_variable":
        return v in ctx.get("variables", ())
    if k == "any_scope_state" and isinstance(v, list):       # the states it holds (1836 only)
        return any(holds(v, dict(ctx, state=s)) for s in ctx.get("states", ()))
    if k == "state_region" and isinstance(v, list) and ctx.get("state"):
        return holds(v, ctx)
    if k == "is_homeland" and ctx.get("state"):
        return v.split(":")[-1] in state_homelands.get(ctx["state"], ())
    if k in scripted and v in ("yes", "no"):
        return holds(scripted[k], ctx) == (v == "yes")
    return v == "no"                             # something the panel cannot know: false


def all_tags_laws(v, kind):
    """An All Tags nation's laws, as the generator's all_tags_setup gives them (but for slavery, which no flag tests)."""
    laws = list(ALL_TAGS_LAWS[kind]["laws"])
    if v["tag"] in ALL_TAGS_REPUBLICS:
        laws = [l for l in laws if law_group.get(l) != "lawgroup_governance_principles"] + [ALL_TAGS_REPUBLICS[v["tag"]]]
        laws = ["law_national_supremacy" if l == "law_subjecthood" else l for l in laws]
    return laws

_textures = {}


def texture(folder, name):
    p = os.path.join(GFX, folder, name)
    if p not in _textures:
        if not os.path.exists(p):
            p2 = os.path.splitext(p)[0] + (".tga" if p.endswith(".dds") else ".dds")
            p = p2 if os.path.exists(p2) else p
        _textures[p] = np.array(Image.open(p).convert("RGBA"), dtype=float) / 255.0
    return _textures[p]


# ---------------------------------------------------------------- drawing
def place(canvas, layer, instance, w, h):
    """Composite an RGBA float layer onto canvas (h, w, 4) as an instance, as the game draws it: the
    emblem is rotated (degrees, clockwise) first and then scaled to scale * the flag size along the
    flag's own axes, centred on position, negative scales mirroring it. (The game rotates before it
    scales: North Macedonia's sun, drawn from rotated triangles, came out wrong in game when this
    scaled first; vanilla's Bukhara turns its shahada 90 degrees into the flag's two side columns.)"""
    pos = [number(x) for x in get(instance, "position", [0.5, 0.5])] if instance else [0.5, 0.5]
    scl = [number(x) for x in get(instance, "scale", [1, 1])] if instance else [1, 1]
    scl += [1] * (2 - len(scl))          # "scale = { -1 }" leaves the y scale at its default
    rot = number(get(instance, "rotation", 0)) if instance else 0
    dx, dy = scl[0] * w, scl[1] * h
    if abs(dx) < 0.5 or abs(dy) < 0.5:
        return
    # sample the texture at about the size it is drawn, then map it through (flag axes) D * R
    n = max(2, round(max(abs(dx), abs(dy))))
    tex = Image.fromarray((np.clip(layer, 0, 1) * 255).astype(np.uint8), "RGBA").resize((n, n), Image.LANCZOS)
    t = math.radians(rot)
    M = np.array([[dx * math.cos(t), -dx * math.sin(t)], [dy * math.sin(t), dy * math.cos(t)]])
    cx, cy = pos[0] * w, pos[1] * h
    pts = [M @ np.array([ux, uy]) for ux in (-0.5, 0.5) for uy in (-0.5, 0.5)]
    x0, x1 = math.floor(cx + min(q[0] for q in pts)), math.ceil(cx + max(q[0] for q in pts))
    y0, y1 = math.floor(cy + min(q[1] for q in pts)), math.ceil(cy + max(q[1] for q in pts))
    if x1 <= x0 or y1 <= y0:
        return
    A = np.linalg.inv(M) * n             # flag pixel offset -> texture pixel offset
    ox, oy = x0 - cx, y0 - cy
    data = (A[0, 0], A[0, 1], A[0, 0] * ox + A[0, 1] * oy + n / 2,
            A[1, 0], A[1, 1], A[1, 0] * ox + A[1, 1] * oy + n / 2)
    im = tex.transform((x1 - x0, y1 - y0), Image.AFFINE, data, resample=Image.BICUBIC)
    alpha_over(canvas, np.array(im, dtype=float) / 255.0, x0, y0)


def alpha_over(canvas, src, x0, y0, mask=None):
    h, w = canvas.shape[:2]
    sx0, sy0 = max(0, -x0), max(0, -y0)
    x1, y1 = min(w, x0 + src.shape[1]), min(h, y0 + src.shape[0])
    if x1 <= max(0, x0) or y1 <= max(0, y0):
        return
    s = src[sy0:sy0 + y1 - max(0, y0), sx0:sx0 + x1 - max(0, x0)]
    d = canvas[max(0, y0):y1, max(0, x0):x1]
    a = s[..., 3:4]
    if mask is not None:
        a = a * mask[max(0, y0):y1, max(0, x0):x1, None]
    d[..., :3] = s[..., :3] * a + d[..., :3] * (1 - a)
    d[..., 3:4] = a + d[..., 3:4] * (1 - a)


def render(key, w, h, overrides=None, is_sub=False):
    """A coat of arms as an (h, w, 4) float array. A sub coat of arms without a pattern has no
    background (only its emblems are drawn)."""
    coa = coas[key]
    cols = {"color1": "red", "color2": "yellow", "color3": "black", "color4": "white", "color5": "blue"}
    cols.update({k: v for k, v in coa if k and re.match(r"^color\d$", k)})
    cols.update(overrides or {})
    col = lambda c: rgb(cols[c] if isinstance(c, str) and c in cols else c)

    canvas = np.zeros((h, w, 4))
    pat = get(coa, "pattern")
    if pat or not (is_sub or get_all(coa, "sub")):
        p = texture("patterns", pat or "pattern_solid.tga")
        p = np.array(Image.fromarray((p * 255).astype(np.uint8), "RGBA").resize((w, h), Image.BILINEAR),
                     dtype=float) / 255.0
        g, b = p[..., 1:2], p[..., 2:3]
        canvas[..., :3] = col("color1") * (1 - g) + col("color2") * g
        canvas[..., :3] = canvas[..., :3] * (1 - b) + col("color3") * b
        canvas[..., 3] = 1
        masks = {1: np.clip(1 - np.maximum(g, b)[..., 0], 0, 1), 2: g[..., 0], 3: b[..., 0]}
    else:
        masks = {}
    # emblems first, then sub coats of arms on top of them, as the game draws them
    for k, v in [x for x in coa if x[0] != "sub"] + [x for x in coa if x[0] == "sub"]:
        if k == "colored_emblem":
            t = texture("colored_emblems", get(v, "texture"))
            c1, c2, c3 = (col(get(v, "color%d" % n, d)) for n, d in ((1, "yellow"), (2, "red"), (3, "red")))
            g, r, shade = t[..., 1:2], t[..., 0:1], t[..., 2:3]
            layer = np.zeros_like(t)
            layer[..., :3] = (c1 * (1 - g) + c2 * g) * (1 - r) + c3 * r
            layer[..., :3] *= np.clip(shade / 0.5, 0, 2)
            layer[..., 3] = t[..., 3]
            m = get(v, "mask")
            mask = sum(masks[int(number(x))] for x in m if int(number(x)) in masks) if m and masks else None
            for inst in get_all(v, "instance") or [None]:
                if mask is None:
                    place(canvas, layer, inst, w, h)
                else:     # masks apply to the flag area: draw on a blank sheet, then mask it in
                    sheet = np.zeros((h, w, 4))
                    place(sheet, layer, inst, w, h)
                    alpha_over(canvas, sheet, 0, 0, np.clip(mask, 0, 1))
        elif k == "textured_emblem":
            t = texture("textured_emblems", get(v, "texture"))
            for inst in get_all(v, "instance") or [None]:
                place(canvas, t, inst, w, h)
        elif k == "sub":
            parent = get(v, "parent")
            if parent not in coas:
                continue
            sub_cols = {kk: cols.get(vv, vv) if isinstance(vv, str) else vv
                        for kk, vv in v if kk and re.match(r"^color\d$", kk)}
            for inst in get_all(v, "instance") or [None]:
                off = [number(x) for x in get(inst, "offset", [0, 0])] if inst else [0, 0]
                scl = [number(x) for x in get(inst, "scale", [1, 1])] if inst else [1, 1]
                sw, sh = max(1, round(scl[0] * w)), max(1, round(scl[1] * h))
                alpha_over(canvas, render(parent, sw, sh, sub_cols, True), round(off[0] * w), round(off[1] * h))
    return canvas


def flag_1836(tag):
    """The flag vanilla gives tag at the 1836 start (None if it does not exist then): the
    highest-priority definition whose trigger its 1836 laws, variables, states, religion and
    cultures meet"""
    h = history_1836.get(tag)
    if not h or not h["states"]:
        return None
    d = country_def.get(tag, [])
    ctx = {"laws": list(h["laws"].values()), "variables": h["variables"], "states": h["states"],
           "religion": get(d, "religion"), "country_type": get(d, "country_type", "recognized"),
           "cultures": get(d, "cultures") or []}
    ok = [(p, coa) for p, trig, coa in flag_defs.get(tag, []) if coa in coas and (trig is None or holds(trig, ctx))]
    return max(ok, key=lambda x: x[0])[1] if ok else None


def overlord_canton(tag):
    """The canton an overlord puts on its subjects' flags: its own flag's subject_canton, its flag
    being the one vanilla gives it at the 1836 start (GBR's 1801 Union Flag), else the one its All
    Tags entry shows, else its default."""
    entry = next((s for s in ALL_TAGS if s["tag"] == tag), None)
    coa = flag_1836(tag) or (flag_key(entry) if entry else flag_key({"tag": tag}))
    return subject_cantons.get(coa, coa)


def flag_key(v):
    if v.get("flag"):
        return v["flag"]
    if v.get("flag_of"):         # another country's flag (the Malvinas fly Argentina's): its 1836 one
        return flag_1836(v["flag_of"]) or flag_key({"tag": v["flag_of"]})
    tag = v["tag"]
    d = country_def.get(tag, [])
    if v in ALL_TAGS:            # the flag its laws give it: the highest-priority definition whose trigger holds
        ctype = get(d, "country_type", "recognized")
        kind = v.get("kind") or ("recognised" if ctype in ("recognized", "colonial") else "unrecognised")
        ctx = {"laws": all_tags_laws(v, kind), "religion": get(d, "religion"), "country_type": ctype,
               "cultures": get(d, "cultures") or []}
        ok = [(p, coa) for p, trig, coa in flag_defs.get(tag, [])
              if coa in coas and (trig is None or holds(trig, ctx))]
        return max(ok, key=lambda x: x[0])[1] if ok else tag
    plain = sorted((p, coa) for p, trig, coa in flag_defs.get(tag, []) if not trig and coa in coas)
    return plain[0][1] if plain else tag


# ---------------------------------------------------------------- output
out_dir = os.path.join(MOD, OUT_DIR)
os.makedirs(out_dir, exist_ok=True)
for f in glob.glob(os.path.join(out_dir, "*.dds")):
    os.remove(f)
done, no_coa = [], set()     # no_coa: entries with no coat of arms (the game makes up their flag)
for v in POTENTIAL_NATIONS:
    key = flag_key(v)
    if key not in coas:     # no coat of arms: vanilla's black and red anarchist flag (pattern_per_bend)
        print("%s: no coat of arms %s; drawing %s instead" % (v["id"], key, FALLBACK_COA))
        no_coa.add(v["id"])
        key = FALLBACK_COA
    canvas = render(key, W, H)
    if v.get("flag_canton"):    # the overlord's canton in the top-left corner, as the game draws it
        sx, sy = (number(x) for x in v.get("flag_canton_scale", [0.5, 0.5]))
        cw, ch = round(sx * W), round(sy * H)
        alpha_over(canvas, render(overlord_canton(v["flag_canton"]), cw, ch), 0, 0)
    img = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8), "RGBA")
    img.save(os.path.join(out_dir, "%s.dds" % v["id"]), pixel_format="DXT5")
    done.append((v, key, img))
print("drew %d flags into %s" % (len(done), OUT_DIR))

# The same flags on one sheet (ATLAS, ATLAS_COLS a row, in POTENTIAL_NATIONS order), for the Nations
# list: a row built from a list cannot name its own texture file, so it shows its frame of this sheet
# (frames count from 1, left to right, then down). _tools/ATLAS_INDEX lists the ids in frame order, which the
# generator reads; "game" after an id marks an entry with no coat of arms, whose row shows the flag
# the game makes up for its tag instead (as All Tags rows do).
ATLAS, ATLAS_INDEX, ATLAS_COLS = "anp_flags_atlas.dds", "anp_flags_atlas.txt", 10
atlas = Image.new("RGBA", (ATLAS_COLS * W, math.ceil(len(done) / ATLAS_COLS) * H), (0, 0, 0, 0))
for i, (v, key, img) in enumerate(done):
    atlas.paste(img, ((i % ATLAS_COLS) * W, (i // ATLAS_COLS) * H))
atlas.save(os.path.join(out_dir, ATLAS), pixel_format="DXT5")
with open(os.path.join(MOD, "_tools", ATLAS_INDEX), "w", encoding="utf-8") as f:
    f.write("# Generated by _tools/render_flags.py: the ids of %s's frames, %d a row, %dx%d each\n"
            % (ATLAS, ATLAS_COLS, W, H) + "".join(v["id"] + (" game" if v["id"] in no_coa else "") + "\n" for v, _, _ in done))
print("drew the sheet %s (%d frames)" % (ATLAS, len(done)))

if "--sheet" in sys.argv:
    cols_n = 4
    rows_n = math.ceil(len(done) / cols_n)
    sheet = Image.new("RGBA", (cols_n * (W + 140), rows_n * (H + 30)), (40, 50, 45, 255))
    d = ImageDraw.Draw(sheet)
    for i, (v, key, img) in enumerate(done):
        x, y = (i % cols_n) * (W + 140) + 10, (i // cols_n) * (H + 30) + 5
        sheet.alpha_composite(img, (x, y))
        d.text((x, y + H + 2), "%s  (%s)" % (v["name"], key), fill=(230, 230, 230, 255))
    os.makedirs(os.path.join(MOD, "_previews"), exist_ok=True)
    sheet.save(os.path.join(MOD, "_previews", "flags.png"))
    print("wrote _previews/flags.png")
