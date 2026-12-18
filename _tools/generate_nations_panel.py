#!/usr/bin/env python3
"""
Add Nations Panel - generator for a Victoria 3 mod.

Reads the vanilla game files and writes the mod files.

Usage:
    python3 generate_nations_panel.py <path to Victoria 3/game> <path to mod folder>

Adds a "Nations" button under the Ledger that opens a side panel for placing nations, meant for
observers. Placed nations come in two kinds, recognised and unrecognised (their country type).
Potential nations get one of vanilla's starting technology tiers ("tech_tier") plus their own
"extra_technologies"; All Tags nations get their kind's technology (KINDS). Both are in nations.py.
It only places nations: their land, laws and technology. It adds no decisions or buildings.
The panel lists POTENTIAL_NATIONS, placed with their own borders (taking that land whoever holds
it), and ALL_TAGS, placed on their releasable land. It works on the vanilla map and on map mods that
keep vanilla's states and provinces. On the All Tags page, its "Place as single province" checkbox
places a nation on one province instead, to colonise from.
"""
import os, re, sys, glob, colorsys, hashlib, collections, shutil, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nations import (KINDS, ALL_TAGS_LAWS, ALL_TAGS_REPUBLICS, ALL_TAGS_SLAVERY_FROM_VANILLA,   # noqa: E402
                     SLAVERY_OVERRIDES, POTENTIAL_NATIONS, ALL_TAGS, THEMES, NEW_TAGS, DYNAMIC_NAMES,
                     PERIODS)

# ----------------------------------------------------------------- settings
# An observer's scripted GUI commands are ignored, so for observers a row runs its spawn event from
# the console instead: first with no target (the console's own country), then on these tags in case
# that fails. The event ignores its target and checks the tag is still absent, so only one places it.
CONSOLE_FALLBACK_TAGS = ["GBR", "FRA", "RUS", "AUS", "PRU", "USA", "CHI", "TUR", "SPA", "JAP"]
# days an observer's console relay waits before its placing event runs (see RELAY): 0 still runs it
# inside the console (placing Uzbekistan while observing crashed again, tested in game), so it must
# be 1, which runs it in the game's own update but needs the game unpaused for a day. No effect can
# move armies off the land first: vanilla has none that rehomes a formation (docs/effects.log)
RELAY_DAYS = 1
# All Tags nations get their land from the v3-all-tags-releasable mod's country_creation, read from
# this copy of its 00_releasable_countries.txt (relative to the mod folder), so generating needs only
# this repo; refresh the copy when that mod changes. The All Tags page's Territory option places it on
# its 1836 land, its capital state or one province instead (see OPTIONS).
ALL_TAGS_RELEASABLE_FILE = "_tools/all_tags_releasable.txt"
# The mod's own tags (NEW_TAGS) as releasable countries, hand-edited in vanilla's format: copied to
# common/country_creation/anp_releasable_countries.txt, so they can be released through Diplomacy, and
# combined with the file above for the All Tags list.
ANP_RELEASABLE_FILE = "_tools/anp_releasable.txt"
# the repo is the staging copy: its .metadata/metadata.json is named after the repo, and the release
# metadata (the Workshop name) is .metadata/metadata.deploy.json, hand-edited, which deploy.ps1 uses
MOD_SLUG = "v3-add-nations-panel"
SUPPORTED_VERSION = "1.15.*"
# -------------------------------------------------------------------------

GAME, MOD = sys.argv[1], sys.argv[2]
C = os.path.join(GAME, "common")
H = os.path.join(C, "history")
BOM = "\ufeff"

# common/, events/, gui/ and localization/ are fully generated: clear them so removed outputs don't linger
for _d in ("common", "events", "gui", "localization"):
    shutil.rmtree(os.path.join(MOD, _d), ignore_errors=True)


def read(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


written = set()


def write(rel, text, bom=True):
    written.add(os.path.normpath(rel))
    p = os.path.join(MOD, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write((BOM if bom else "") + text)


def strip_comments(t):
    return re.sub(r"#[^\n]*", "", t)


KEY_RE = re.compile(r'\s*([\w:.\-"@]+)\s*=\s*\{')


def blocks(t):
    """Top-level `key = { ... }` blocks of t -> [(key, body)]. Ignores non-block statements."""
    out, i, n = [], 0, len(t)
    while i < n:
        m = KEY_RE.match(t, i)
        if not m:
            j = t.find("\n", i)
            if j == -1:
                break
            # if the line opens a non-matched brace, skip the whole block
            line = t[i:j]
            if "{" in line and line.count("{") > line.count("}"):
                d, k = line.count("{") - line.count("}"), j
                while d and k < n:
                    if t[k] == "{": d += 1
                    elif t[k] == "}": d -= 1
                    k += 1
                i = k
            else:
                i = j + 1
            continue
        d, j = 1, m.end()
        while d and j < n:
            if t[j] == "{": d += 1
            elif t[j] == "}": d -= 1
            j += 1
        out.append((m.group(1).strip('"'), t[m.end():j - 1]))
        i = j
    return out


def statements(body):
    """Non-block `key = value` statements at top level of body."""
    flat, d = [], 0
    for ch in body:
        if ch == "{":
            if d == 0: flat.append("{")
            d += 1
        elif ch == "}":
            d -= 1
            if d == 0: flat.append("}")
        elif d == 0: flat.append(ch)
    return re.findall(r'([\w:.\-]+)\s*=\s*("[^"]*"|[^\s{}]+)', "".join(flat))


def norm(p):
    return "x" + p.strip('"')[1:].upper()


# ---------------------------------------------------------------- vanilla data
def parse_color(b):
    """A Paradox colour (`hsv{ }` 0-1, `hsv360{ }`, `rgb{ }` or bare `{ }`, ints 0-255 or floats 0-1)
    as an "r g b" string of 0-255 ints, or None."""
    m = re.search(r"\bcolor\s*=\s*(hsv360|hsv|rgb)?\s*\{\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\}", b)
    if not m:
        return None
    kind, v = m.group(1), [float(x) for x in m.group(2, 3, 4)]
    if kind == "hsv360":
        rgb = colorsys.hsv_to_rgb(v[0] / 360.0, v[1] / 100.0, v[2] / 100.0)
    elif kind == "hsv":
        rgb = colorsys.hsv_to_rgb(*v)
    elif all(x <= 1.0 for x in v) and any("." in x for x in m.group(2, 3, 4)):
        rgb = v                                   # rgb as 0-1 floats
    else:
        rgb = [x / 255.0 for x in v]
    return "%d %d %d" % tuple(round(min(max(x, 0.0), 1.0) * 255) for x in rgb)


defs = {}
for f in sorted(glob.glob(os.path.join(C, "country_definitions", "*.txt"))):
    for k, b in blocks(strip_comments(read(f))):
        st = dict(statements(b))
        cu = re.search(r"cultures\s*=\s*\{([^}]*)\}", b)
        defs[k] = dict(type=st.get("country_type"), capital=st.get("capital"), tier=st.get("tier"),
                       religion=st.get("religion"), color=parse_color(b),
                       cultures=cu.group(1).split() if cu else [])

regions = {}
for f in glob.glob(os.path.join(GAME, "map_data", "state_regions", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        st = dict(statements(b))
        pv = re.search(r"\bprovinces\s*=\s*\{([^}]*)\}", b)
        imp = re.search(r"\bimpassable\s*=\s*\{([^}]*)\}", b)
        regions[k] = dict(
            id=int(st.get("id", 0)),
            provinces=[norm(p) for p in pv.group(1).split()] if pv else [],
            hubs=[norm(st[h]) for h in ("city", "port", "farm", "mine", "wood") if h in st],
            impassable=[norm(p) for p in imp.group(1).split()] if imp else [],
        )

strategic = {}       # state region -> its (land) strategic region, a sort order of both pages
for f in glob.glob(os.path.join(C, "strategic_regions", "*.txt")):
    if os.path.basename(f).startswith("water"):
        continue
    for k, b in blocks(strip_comments(read(f))):
        sm = re.search(r"\bstates\s*=\s*\{([^}]*)\}", b)
        for s_ in (sm.group(1).split() if sm else []):
            strategic[s_] = k

THEME_KEYS = [k for k, _, _ in THEMES]


def entry_theme(v):
    """a potential nation's theme (THEMES): its "theme", else the first period ending after its
    subtitle's (last) year ("70 BC" counts as -70)"""
    if "theme" in v:
        return v["theme"]
    years = [-int(y) if bc else int(y)
             for y, bc in re.findall(r"\b(\d{1,4})( BC)?\b", v.get("subtitle", ""))
             if bc or len(y) >= 3]
    assert years, "%s: its subtitle has no year, so it needs a \"theme\"" % v["id"]
    return next(k for k, _, end in THEMES if end is not None and years[-1] < end)


for _v in POTENTIAL_NATIONS:
    assert entry_theme(_v) in THEME_KEYS, "%s: theme must be one of %s" % (_v["id"], THEME_KEYS)


def entry_period(v):
    """a potential nation's period for the Nations page's Period filter (PERIODS in nations.py): fantasy
    nations are fictional, any other goes by its subtitle's (last) year, as its theme does, else its "period" """
    if v.get("theme") == "fantasy":
        assert "period" not in v, "%s: a fantasy nation's period is fictional" % v["id"]
        return "fictional"
    if "period" in v:
        assert v["period"] in PERIODS, "%s: period must be one of %s" % (v["id"], PERIODS)
        return v["period"]
    years = [-int(y) if bc else int(y)
             for y, bc in re.findall(r"\b(\d{1,4})( BC)?\b", v.get("subtitle", ""))
             if bc or len(y) >= 3]
    assert years, "%s: its subtitle has no year, so it needs a \"period\"" % v["id"]
    return "medieval" if years[-1] < 1650 else "early_modern" if years[-1] < 1836 else "post_1836"


for _v in POTENTIAL_NATIONS:
    entry_period(_v)


formation = {}       # tag -> dict(major, culture_states, states)
for f in glob.glob(os.path.join(C, "country_formation", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        sl = re.search(r"\bstates\s*=\s*\{([^}]*)\}", b)
        formation[k] = dict(major=bool(re.search(r"is_major_formation\s*=\s*yes", b)),
                            culture_states=bool(re.search(r"use_culture_states\s*=\s*yes", b)),
                            states=sl.group(1).split() if sl else [])

states_src = strip_comments(read(os.path.join(H, "states", "00_states.txt")))
states = collections.OrderedDict()
for k, b in blocks(blocks(states_src)[0][1]):
    s = k.replace("s:", "").strip('"')
    states[s] = dict(homeland=re.findall(r"add_homeland\s*=\s*cu:(\w+)", b))

state_culture_pops = collections.defaultdict(collections.Counter)   # state -> culture -> pops
for f in glob.glob(os.path.join(H, "pops", "*.txt")):
    top = blocks(strip_comments(read(f)))
    for k, b in blocks(top[0][1]) if top else []:
        for rk, rb in blocks(b):
            for pk, pb in blocks(rb):
                cu = re.search(r"culture\s*=\s*(\w+)", pb)
                sz = re.search(r"size\s*=\s*(\d+)", pb)
                if pk == "create_pop" and cu and sz:
                    state_culture_pops[k.replace("s:", "")][cu.group(1)] += int(sz.group(1))


# ---------------------------------------------------------------- releasables and 1836 owners
releasable_provs = {}
creation = {}        # tag -> dict(provinces, states, culture_states) from country_creation
for f in glob.glob(os.path.join(C, "country_creation", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        pv = re.search(r"\bprovinces\s*=\s*\{([^}]*)\}", b)
        sl = re.search(r"\bstates\s*=\s*\{([^}]*)\}", b)
        if pv:
            releasable_provs[k] = [norm(x) for x in pv.group(1).split()]
        creation[k] = dict(provinces=releasable_provs.get(k, []), states=sl.group(1).split() if sl else [],
                           culture_states=bool(re.search(r"use_culture_states\s*=\s*yes", b)))
vanilla_1836 = collections.defaultdict(list)    # (state, vanilla tag) -> provinces it owns in 1836
for f in glob.glob(os.path.join(GAME, "common", "history", "states", "*.txt")):
    parts = re.split(r"\bs:(STATE_\w+)\s*=", strip_comments(read(f)))
    for i in range(1, len(parts), 2):
        for tag, provs in re.findall(r"country\s*=\s*c:(\w+)\s*owned_provinces\s*=\s*\{([^}]*)\}", parts[i + 1]):
            vanilla_1836[(parts[i], tag)] += [norm(x) for x in provs.split()]

# ---------------------------------------------------------------- homelands
# the land of a culture-state releasable or union (see territory)
def homeland_states(t):
    cults = set(defs[t]["cultures"])
    return [s for s, v in states.items() if cults & set(v["homeland"])]

# ---------------------------------------------------------------- colours and cultures
def color_for(tag):
    h = int(hashlib.md5(tag.encode()).hexdigest()[:8], 16)
    r, g, b = colorsys.hsv_to_rgb((h % 360) / 360.0, 0.35 + (h >> 9) % 35 / 100.0, 0.55 + (h >> 17) % 35 / 100.0)
    return "%d %d %d" % (r * 255, g * 255, b * 255)


culture_religion = {}
for f in glob.glob(os.path.join(C, "cultures", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        rl = re.search(r"\breligion\s*=\s*(\w+)", b)
        if rl:
            culture_religion[k] = rl.group(1)

# The mod's own tags (NEW_TAGS in nations.py): their country definitions and names are written here,
# and they join vanilla's definitions, so entries use them like any vanilla tag
_cultures = set(k for f in glob.glob(os.path.join(C, "cultures", "*.txt")) for k, _ in blocks(strip_comments(read(f))))
_religions = set(k for f in glob.glob(os.path.join(C, "religions", "*.txt")) for k, _ in blocks(strip_comments(read(f))))
_tiers = {d["tier"] for d in defs.values() if d["tier"]}
_types = {d["type"] for d in defs.values() if d["type"]}
new_tag_loc = {}         # loc key -> text
_new_defs = ["# Generated by _tools/generate_nations_panel.py: the mod's own tags (NEW_TAGS in _tools/nations.py)", ""]
for _t in NEW_TAGS:
    _tag = _t["tag"]
    assert re.fullmatch(r"[A-Z][A-Z0-9]{2}", _tag), "NEW_TAGS: bad tag %r" % _tag
    assert _tag not in defs, "NEW_TAGS: %s is already defined (vanilla or twice)" % _tag
    assert _t["country_type"] in _types, "NEW_TAGS %s: country_type %s is not vanilla's" % (_tag, _t["country_type"])
    assert _t["tier"] in _tiers, "NEW_TAGS %s: tier %s is not vanilla's" % (_tag, _t["tier"])
    assert _t["capital"] in regions, "NEW_TAGS %s: capital %s is no state region" % (_tag, _t["capital"])
    assert _t["cultures"], "NEW_TAGS %s: needs cultures" % _tag
    _bad = [c for c in _t["cultures"] if c not in _cultures]
    assert not _bad, "NEW_TAGS %s: unknown cultures %s" % (_tag, _bad)
    assert not _t.get("religion") or _t["religion"] in _religions, "NEW_TAGS %s: unknown religion %s" % (_tag, _t["religion"])
    assert len(_t["color"]) == 3 and all(0 <= x <= 255 for x in _t["color"]), "NEW_TAGS %s: color is (r, g, b), 0-255" % _tag
    _color = "%d %d %d" % tuple(_t["color"])
    _new_defs += ["%s = {  # %s" % (_tag, _t["name"]), "\tcolor = { %s }" % _color,
                  "\tcountry_type = %s" % _t["country_type"], "\ttier = %s" % _t["tier"],
                  "\tcultures = { %s }" % " ".join(_t["cultures"])] + \
        (["\treligion = %s" % _t["religion"]] if _t.get("religion") else []) + \
        ["\tcapital = %s" % _t["capital"], "}", ""]
    defs[_tag] = dict(type=_t["country_type"], capital=_t["capital"], tier=_t["tier"], religion=_t.get("religion"),
                      color=_color, cultures=list(_t["cultures"]))
    new_tag_loc[_tag] = _t["name"]
    new_tag_loc[_tag + "_ADJ"] = _t["adjective"]
    if _t.get("formal_name"):
        new_tag_loc[_tag + "_DEF"] = _t["formal_name"]
if NEW_TAGS:
    write("common/country_definitions/anp_countries.txt", "\n".join(_new_defs))
    write("localization/english/anp_countries_l_english.yml",
          "l_english:\n" + "".join(' %s: "%s"\n' % kv for kv in new_tag_loc.items()))

# ---------------------------------------------------------------- placed nations' setup
COUNTRY_TYPE = {"recognised": "recognized", "unrecognised": "unrecognized", "decentralised": "decentralized"}
# a subject's own country type must be one its subject type allows (vanilla's valid_subject_country_types):
# colonies, dominions and chartered companies cannot be recognized, or the game drops the pact at once
SUBJECT_COUNTRY_TYPE = {"colony": "colonial", "dominion": "colonial", "chartered_company": "company"}
SUBJECT_TYPES = {}   # subject type -> the country types its subject may have
OVERLORD_TYPES = {}  # subject type -> the country types its overlord may have: a vassal or tributary needs an
                     # unrecognized overlord, so Britain's vassal Northumberland was freed at once (found in game)
for f in glob.glob(os.path.join(C, "subject_types", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        v = dict(blocks(b)).get("valid_subject_country_types")
        if v is not None:
            SUBJECT_TYPES[k] = v.split()
        v = dict(blocks(b)).get("valid_overlord_country_types")
        if v is not None:
            OVERLORD_TYPES[k] = v.split()

# technologies and laws: what each law needs, so placed nations always get the technology their laws
# require (and every prerequisite of it)
tech_prereqs = {}                                 # tech -> its prerequisite techs (all needed)
tech_era = {}                                     # tech -> its era
for f in glob.glob(os.path.join(C, "technology", "technologies", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        u = re.search(r"\bunlocking_technologies\s*=\s*\{([^}]*)\}", b)
        tech_prereqs[k] = u.group(1).split() if u else []
        e = re.search(r"\bera\s*=\s*(\w+)", b)
        tech_era[k] = e.group(1) if e else None
# vanilla's starting technology tiers (common/scripted_effects, effect_starting_technology_tier_N_tech:
# 1 the leading Western powers ... 7 none), each as its list of technologies, an era it adds
# (add_era_researched) counting as every technology of that era
TECH_TIERS = {}
for f in glob.glob(os.path.join(C, "scripted_effects", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        m = re.match(r"effect_starting_technology_tier_(\d+)_tech$", k)
        if m:
            eras = re.findall(r"\badd_era_researched\s*=\s*(\w+)", b)
            TECH_TIERS[int(m.group(1))] = sorted(t for t, e in tech_era.items() if e in eras) + \
                re.findall(r"\badd_technology_researched\s*=\s*(\w+)", b)
assert sorted(TECH_TIERS) == list(range(1, 8)), "vanilla's starting technology tiers changed: %s" % sorted(TECH_TIERS)
law_techs, law_needs, law_grp = {}, {}, {}       # law -> techs unlocking it / laws one of which it needs / group
for f in glob.glob(os.path.join(C, "laws", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        u = re.search(r"\bunlocking_technologies\s*=\s*\{([^}]*)\}", b)
        ul = re.search(r"\bunlocking_laws\s*=\s*\{([^}]*)\}", b)
        gm = re.search(r"\bgroup\s*=\s*(\w+)", b)
        law_techs[k] = u.group(1).split() if u else []
        law_needs[k] = ul.group(1).split() if ul else []
        law_grp[k] = gm.group(1) if gm else None
# a law that needs a law of its own group (legacy slavery from slave trade) only says what it can be
# enacted from; only needs in other groups (subjecthood needs a monarchy) must hold alongside it
law_needs = {k: [n for n in v if law_grp.get(n) != law_grp[k]] for k, v in law_needs.items()}


def with_prereqs(techs):
    out, todo = [], list(techs)
    while todo:
        x = todo.pop(0)
        if x not in out:
            assert x in tech_prereqs, "unknown technology %s" % x
            out.append(x)
            todo += tech_prereqs[x]
    return out


def check_laws(who, laws):
    for l in laws:
        assert l in law_techs, "%s: %s is not a law" % (who, l)
        assert not law_needs[l] or set(law_needs[l]) & set(laws), \
            "%s: %s needs one of %s" % (who, l, ", ".join(law_needs[l]))


def entry_techs(kind, setup):
    """A placed nation's own technology: its vanilla tier ("tech_tier") plus "extra_technologies" (a
    POTENTIAL_NATIONS entry), else its kind's list (All Tags nations)"""
    if setup.get("tech_tier"):
        return list(dict.fromkeys(TECH_TIERS[setup["tech_tier"]] + setup.get("extra_technologies", [])))
    return list(KINDS[kind]["technologies"])


def kind_lines(kind, setup):
    """Effect lines giving a placed nation its country type, technology (entry_techs), laws, effects
    and tax level. setup: a dict with "laws" and optionally "tax_level", "tech_tier" and
    "extra_technologies", e.g. a POTENTIAL_NATIONS entry. It also gets the technology its laws need,
    with every prerequisite. It keeps its own colonial law (or the game's default)."""
    c = KINDS[kind]
    techs = entry_techs(kind, setup)
    laws = list(setup["laws"])
    # the first technology unlocking each law, unless one of them is already there
    techs += [law_techs[l][0] for l in laws if law_techs.get(l) and not set(law_techs[l]) & set(techs)]
    techs = with_prereqs(techs)
    ctype = SUBJECT_COUNTRY_TYPE.get(setup.get("subject_type"), COUNTRY_TYPE[kind])
    if setup.get("subject_type"):
        ok = SUBJECT_TYPES["subject_type_" + setup["subject_type"]]
        assert ctype in ok, "%s: a %s must be %s, not %s" % (setup.get("id"), setup["subject_type"], "/".join(ok), ctype)
        ok = OVERLORD_TYPES.get("subject_type_" + setup["subject_type"])
        otype = defs.get(setup.get("overlord"), {}).get("type")
        assert not ok or not otype or otype in ok, "%s: a %s's overlord must be %s, and %s is %s" % (
            setup.get("id"), setup["subject_type"], "/".join(ok), setup.get("overlord"), otype)
    lines = ["set_country_type = %s" % ctype] + ["add_technology_researched = %s" % x for x in techs]
    lines += ["activate_law = law_type:%s" % l for l in laws]
    lines += ["%s = yes" % e for e in c["effects"]]
    tax = setup.get("tax_level", c.get("tax_level"))
    if tax:
        lines.append("set_tax_level = %s" % tax)
    return lines

# ---------------------------------------------------------------- placing nations (the spawn panel, below)
prov_state = {p: s for s, r in regions.items() for p in r["provinces"]}


def create_on_province(tag, cap_p, on_lines):
    """Effect lines creating `tag` on province cap_p; on_lines run with it as scope:anp_spawned.
    This works in an event, but not run directly from a scripted GUI ("Cannot create country without
    states or provinces"), so the panel fires an event."""
    return ["create_country = {", "\ttag = %s" % tag, "\tprovince = p:%s" % cap_p, "\ton_created = {"] + \
        ["\t\tsave_scope_as = anp_spawned"] + ["\t\t" + l for l in on_lines] + ["\t}", "}"]


# ---------------------------------------------------------------- localisation
vanilla_loc = {}
for f in glob.glob(os.path.join(GAME, "localization", "english", "**", "*.yml"), recursive=True):
    for m in re.finditer(r'^\s*([\w.]+):\d*\s*"(.*)"', read(f), re.M):
        vanilla_loc.setdefault(m.group(1), m.group(2))
vanilla_loc.update(new_tag_loc)       # the mod's own tags' names


# ---------------------------------------------------------------- the spawn panel
# A button under the Ledger opens a panel with two pages: Nations (POTENTIAL_NATIONS in nations.py)
# and All Tags (ALL_TAGS). Clicking a row runs that entry's scripted GUI, which fires a hidden event
# that creates the tag on its capital province and gives it the rest of its territory, whoever holds
# it. Each page's list is filled by script, in an order worked out here (see "lists built by script").
vanilla_owned = collections.defaultdict(list)     # vanilla tag -> provinces held in 1836
for (s, tg), ps in vanilla_1836.items():
    vanilla_owned[tg] += ps
law_group = {}                                    # law -> its law group, for the tooltips' government
for f in glob.glob(os.path.join(C, "laws", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        gm = re.search(r"\bgroup\s*=\s*(\w+)", b)
        if gm:
            law_group[k] = gm.group(1)
GOVERNANCE_LAWS = set(l for l, g in law_group.items() if g == "lawgroup_governance_principles")
POWER_LAWS = set(l for l, g in law_group.items() if g == "lawgroup_distribution_of_power")
assert GOVERNANCE_LAWS and POWER_LAWS, "law groups not found in common/laws"


def loc_text(key):
    """vanilla English text of a loc key, with $references$ resolved (for sorting)"""
    v = vanilla_loc.get(key, key)
    return re.sub(r"\$(\w+)\$", lambda m: vanilla_loc.get(m.group(1), m.group(1)), v)


# All Tags nations' laws: ALL_TAGS_LAWS by kind, with ALL_TAGS_REPUBLICS' republic law instead of the governance
# law, and the slavery law from SLAVERY_OVERRIDES, else (ALL_TAGS_SLAVERY_FROM_VANILLA) the tag's
# vanilla 1836 slavery law, else the law set's.
SLAVERY_LAWS = set(l for l, g in law_group.items() if g == "lawgroup_slavery")
vanilla_slavery = {}                              # tag -> its vanilla 1836 slavery law
vanilla_laws = {}                                 # tag -> the laws its 1836 history activates itself
vanilla_tier = {}                                 # tag -> its 1836 starting technology tier
for f in glob.glob(os.path.join(H, "countries", "*.txt")):
    src = strip_comments(read(f))
    heads = list(re.finditer(r"\bc:(\w+)\s*\??=\s*\{", src))
    for i, m in enumerate(heads):
        body = src[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(src)]
        sl = [l for l in re.findall(r"law_type:(\w+)", body) if l in SLAVERY_LAWS]
        if sl:
            vanilla_slavery[m.group(1)] = sl[0]
        vanilla_laws[m.group(1)] = re.findall(r"activate_law\s*=\s*law_type:(\w+)", body)
        tm = re.search(r"effect_starting_technology_tier_(\d)_tech", body)
        if tm:
            vanilla_tier[m.group(1)] = int(tm.group(1))
for _t, _l in list(ALL_TAGS_REPUBLICS.items()) + list(SLAVERY_OVERRIDES.items()):
    assert _l in law_group, "nations.py: %s for %s is not a law" % (_l, _t)


ISLAMIC = {r for r in ("sunni", "shiite", "ibadi")}      # vanilla's country_is_islamic


def all_tags_setup(tag, kind):
    s = ALL_TAGS_LAWS[kind]
    laws = list(s["laws"])
    if kind == "decentralised":
        # as vanilla's 1836 start has it: its traditional laws, People of the Book for an Islamic one,
        # then the tag's own laws in their law groups; its own technology tier
        rel = defs[tag]["religion"] or culture_religion.get((defs[tag]["cultures"] or [None])[0])
        if rel in ISLAMIC:
            laws = ["law_people_of_the_book" if l == "law_state_religion" else l for l in laws]
        for l in vanilla_laws.get(tag, []):
            laws = [x for x in laws if law_group.get(x) != law_group.get(l)] + [l]
        # its 1836 tier; a tag absent in 1836 (no history) takes a tag of its culture's, else tier 7
        tier = vanilla_tier.get(tag) or next((vanilla_tier[t] for t in sorted(vanilla_tier)
                                              if set(defs[t]["cultures"]) & set(defs[tag]["cultures"])), 7)
        return dict(s, laws=laws, tech_tier=tier)
    if tag in ALL_TAGS_REPUBLICS:
        laws = [l for l in laws if l not in GOVERNANCE_LAWS] + [ALL_TAGS_REPUBLICS[tag]]
        # subjecthood needs a monarchy: an unrecognised republic gets the recognised set's law instead
        laws = ["law_national_supremacy" if l == "law_subjecthood" else l for l in laws]
    slavery = SLAVERY_OVERRIDES.get(tag) or (ALL_TAGS_SLAVERY_FROM_VANILLA and vanilla_slavery.get(tag))
    if slavery:
        laws = [l for l in laws if l not in SLAVERY_LAWS] + [slavery]
    return dict(s, laws=laws)


def capital_state_of(v):
    """An All Tags nation's capital state: "capital_state" or the vanilla capital, else, for a tag with
    none such as AFS, the largest state of its releasable land"""
    s = v.get("capital_state") or defs[v["tag"]]["capital"]
    if not s:
        rel = collections.Counter(prov_state[p] for p in all_tags_land[v["tag"]] if p in prov_state)
        s = rel.most_common(1)[0][0] if rel else None
    assert s in regions, "%s: capital state %s does not exist" % (v["id"], s)
    return s


def opm_province(v):
    """An All Tags nation's one province (Territory: Capital province): the given "province", else its
    own 1836 province in its capital state (capital_state_of), city hub first, else that state's first hub."""
    if v.get("province"):
        return [norm(v["province"])]
    s = capital_state_of(v)
    mine = vanilla_owned.get(v["tag"], [])
    cands = list(dict.fromkeys(regions[s]["hubs"] + regions[s]["provinces"]))
    if v["tag"] in NEW_TAG_SET:     # the mod's own tags hold nothing in 1836: in their releasable land (Genoa, not Turin)
        mine = all_tags_land.get(v["tag"], [])
    return [next((p for p in cands if p in mine), cands[0])]


def territory(v):
    """The provinces a panel entry is given, in order."""
    spec, provs = v["territory"], []
    v36 = spec.get("vanilla_1836")
    for t in ([v36] if isinstance(v36, str) else v36 or []):     # a tag, or a list of them
        assert t in vanilla_owned, "%s: %s held no land in 1836" % (v["id"], t)
        provs += vanilla_owned[t]
    if spec.get("releasable"):
        r = spec["releasable"]
        cr, fm = creation.get(r), formation.get(r)
        if cr and cr["provinces"]:
            provs += cr["provinces"]
        elif cr and cr["states"]:
            provs += [p for s in cr["states"] for p in regions[s]["provinces"]]
        elif not cr and fm and fm["states"]:
            provs += [p for s in fm["states"] for p in regions[s]["provinces"]]
        else:                                   # culture-state releasables and unions
            provs += [p for s in homeland_states(r) for p in regions[s]["provinces"]]
    for s in spec.get("states", []):
        assert s in regions, "%s: no state %s" % (v["id"], s)
        provs += regions[s]["provinces"]
    provs += [norm(p) for p in spec.get("provinces", [])]
    drop = set(norm(p) for p in spec.get("exclude_provinces", []))
    drop |= set(p for s in spec.get("exclude_states", []) for p in regions[s]["provinces"])
    provs = [p for p in dict.fromkeys(provs) if p not in drop]
    assert provs, "%s has no territory" % v["id"]
    bad = [p for p in provs if p not in prov_state]
    assert not bad, "%s: provinces in no state: %s" % (v["id"], bad)
    return provs


# All Tags land: the v3-all-tags-releasable mod's
# country_creation (provinces, states, or its cultures' homelands for use_culture_states)
all_tags_path = os.path.normpath(os.path.join(MOD, ALL_TAGS_RELEASABLE_FILE))
assert os.path.exists(all_tags_path), "the copy of v3-all-tags-releasable's file is missing: %s (ALL_TAGS_RELEASABLE_FILE)" % all_tags_path
all_tags_land = {}       # tag -> provinces
anp_releasable = read(os.path.join(MOD, ANP_RELEASABLE_FILE))
_atr_tags = set(k for k, _ in blocks(strip_comments(read(all_tags_path))))
_anp_tags = [k for k, _ in blocks(strip_comments(anp_releasable))]
NEW_TAG_SET = set(t["tag"] for t in NEW_TAGS)
assert not _atr_tags & set(_anp_tags), "in both releasable lists: %s" % sorted(_atr_tags & set(_anp_tags))
assert set(_anp_tags) <= NEW_TAG_SET, "%s: only the mod's own tags (NEW_TAGS) go in %s" % (
    sorted(set(_anp_tags) - NEW_TAG_SET), ANP_RELEASABLE_FILE)
assert NEW_TAG_SET <= set(_anp_tags), "%s: give the mod's own tags releasable land in %s" % (
    sorted(NEW_TAG_SET - set(_anp_tags)), ANP_RELEASABLE_FILE)
assert NEW_TAG_SET <= set(v["tag"] for v in ALL_TAGS), "%s: add the mod's own tags to ALL_TAGS" % (
    sorted(NEW_TAG_SET - set(v["tag"] for v in ALL_TAGS)))
write("common/country_creation/anp_releasable_countries.txt", anp_releasable)
for k, b in blocks(strip_comments(read(all_tags_path))) + blocks(strip_comments(anp_releasable)):
    pv = re.search(r"\bprovinces\s*=\s*\{([^}]*)\}", b)
    sl = re.search(r"\bstates\s*=\s*\{([^}]*)\}", b)
    if pv:
        all_tags_land[k] = [norm(x) for x in pv.group(1).split()]
    elif sl:
        all_tags_land[k] = [p for s in sl.group(1).split() if s in regions for p in regions[s]["provinces"]]
    else:
        all_tags_land[k] = [p for s in homeland_states(k) for p in regions[s]["provinces"]]


def land(vid, v, tag, provs, is_tag):
    """The land of one way of placing an entry: its provinces by state, capital state and province,
    rough 1836 population and the claims it gets"""
    provs = [p for p in dict.fromkeys(provs) if p in prov_state]
    assert provs, "%s has no land" % vid
    by_state = collections.OrderedDict()
    for p in provs:
        by_state.setdefault(prov_state[p], []).append(p)
    cap = v.get("capital_state") or defs[tag]["capital"]
    if cap not in by_state:
        assert is_tag or not v.get("capital_state"), "%s: capital_state %s is outside its territory" % (vid, cap)
        cap = max(by_state, key=lambda s: len(by_state[s]))
    cap_p = next(p for p in regions[cap]["hubs"] + by_state[cap] if p in by_state[cap])
    if v.get("capital_province"):           # e.g. Venice instead of its state's city hub, Verona
        cap_p = norm(v["capital_province"])
        assert cap_p in by_state[cap], "%s: capital_province is not in its capital state" % vid
    if is_tag and len(provs) == 1:
        cap_p = provs[0]
    pop = sum(sum(state_culture_pops[s].values()) * len(ps) / len(regions[s]["provinces"])
              for s, ps in by_state.items())
    # only potential nations' own historical claims ("claims": [state, ...]); All Tags nations get none (on
    # Decentralised World, its Claim Our Homelands decision gives them their homelands)
    claims = [] if is_tag else sorted(v.get("claims", []))
    bad = [s for s in claims if s not in states]
    assert not bad, "%s: no such claimed state %s" % (vid, bad)
    return dict(provs=provs, by_state=by_state, cap=cap, cap_p=cap_p, pop=pop, claims=claims)


# the panel's two pages: Nations (POTENTIAL_NATIONS) and All Tags (ALL_TAGS). A potential nation is
# placed on its whole land (""); an All Tags nation on the land its Territory option picks (TERRITORIES:
# its releasable land "", its 1836 land "_1836" if it held any, its capital state "_cs", or one
# province "_cp", its opm_province).
panel_rows = collections.OrderedDict()     # id -> row data
all_tags_landless = []     # All Tags nations with no land in v3-all-tags-releasable: placed on their one province either way
for group, entries in (("potential", POTENTIAL_NATIONS), ("tag", ALL_TAGS)):
    for v in entries:
        vid, tag, kind = v["id"], v["tag"], v.get("kind")
        is_tag = group == "tag"
        assert re.match(r"^\w+$", vid) and vid not in panel_rows, "panel id %r is bad or used twice" % vid
        assert tag in defs, "%s: %s is not a vanilla tag" % (vid, tag)
        if is_tag and not kind:      # All Tags nations are what vanilla makes them (country_type)
            if defs[tag]["type"] == "decentralized":   # decentralised, as vanilla defines it
                kind = "decentralised"
            else:
                kind = "recognised" if defs[tag]["type"] in ("recognized", "colonial") else "unrecognised"
        assert kind in ("recognised", "unrecognised") or (is_tag and kind == "decentralised"), \
            "%s: kind must be recognised or unrecognised" % vid
        assert v.get("subtitle") or is_tag, "%s: give a subtitle" % vid   # All Tags nations show their state
        tab = "all" if is_tag else "pn"
        setup = all_tags_setup(tag, kind) if is_tag else v
        assert setup.get("laws"), "%s: give its laws" % vid
        check_laws(vid, setup["laws"])
        if not is_tag:      # potential nations: a vanilla technology tier and their own extras
            assert v.get("tech_tier") in TECH_TIERS, "%s: give a tech_tier (%s)" % (vid, sorted(TECH_TIERS))
            bad = [t for t in v.get("extra_technologies", []) if t not in tech_prereqs]
            assert not bad, "%s: unknown technologies %s" % (vid, bad)
            assert not v.get("technologies"), "%s: use tech_tier and extra_technologies" % vid
        if v.get("overlord"):
            assert v["overlord"] in defs, "%s: overlord %s is not a vanilla tag" % (vid, v["overlord"])
        if v.get("overlord_subject_of"):
            assert v.get("overlord"), "%s: overlord_subject_of needs an overlord" % vid
            assert v["overlord_subject_of"] in defs, "%s: %s is not a vanilla tag" % (vid, v["overlord_subject_of"])
        if is_tag:
            assert tag in all_tags_land, "%s: %s is not in v3-all-tags-releasable" % (vid, tag)
            one = opm_province(v)
            rel_land = [p for p in all_tags_land[tag] if p in prov_state]
            if not rel_land:      # e.g. MCO: use_culture_states, but its culture has no homeland
                rel_land = one
                all_tags_landless.append(vid)
            full = land(vid, v, tag, rel_land, True)
            lands = collections.OrderedDict([("", full)])
            if [p for p in vanilla_owned.get(tag, []) if p in prov_state]:
                lands["_1836"] = land(vid, v, tag, vanilla_owned[tag], True)
            lands["_cs"] = land(vid, v, tag, regions[capital_state_of(v)]["provinces"], True)
            lands["_cp"] = land(vid, v, tag, one, True)
        else:
            full = land(vid, v, tag, territory(v), False)
            lands = collections.OrderedDict([("", full)])   # always whole (the user's choice: one province is All Tags')
        cults = v.get("cultures") or defs[tag]["cultures"]      # "cultures": its own primary cultures
        bad = [c for c in cults + [v.get("ruler_culture") or cults[0]] if c not in culture_religion]
        assert not bad, "%s: no such culture %s" % (vid, bad)
        rel = v.get("religion") or defs[tag]["religion"] or (culture_religion.get(cults[0]) if cults else None)
        if v.get("formed_from"):
            assert v["formed_from"] in defs, "%s: formed_from %s is not a vanilla tag" % (vid, v["formed_from"])
        panel_rows[vid] = dict(lands[""], tab=tab, group=group, v=v, tag=tag, kind=kind, setup=setup,
                               lands=lands, cults=cults, rel=rel, rgb=defs[tag]["color"] or color_for(tag))

# the scripted GUIs behind the rows, scoped to the played or observed country: shown and valid while
# the tag does not exist. A click fires a hidden event (anp_panel.N) that does the spawn, as
# create_country fails when run from a scripted GUI. A spawn takes its whole territory, whoever holds it.
# Each row has anp_spawn_<id> / anp_panel.N, and anp_override_<id> / anp_override.N for tag override
# mode. An All Tags row's events read the page's Options when they run (below).
LAND_EVENTS = {"": ("anp_panel", "anp_override")}

# ---------------------------------------------------------------- the All Tags page's options
# Options change how an All Tags nation is placed (or overwritten): each is a global variable
# (anp_o_<option>: unset or 0 for the first value, Original, else the number of its value), set by the
# event anp_option.N (a scripted GUI for players, the console for observers) and read by the placing
# events when they run, so each tag still has one placing and one override event. Global, so shared in
# multiplayer and kept in the save, like the Nations filters. option -> (label, [(value, icon)])
_ICONS = "gfx/interface/icons/"
FILTER_ALL_ICON = _ICONS + "building_icons/building_browser_filter_icons/filter_icons_all.dds"
OPTIONS = collections.OrderedDict([
    ("status", ("ANP_O_STATUS", [("original", FILTER_ALL_ICON),
                                 ("recognised", _ICONS + "lens_toolbar_icons/offer_recognition.dds"),
                                 ("unrecognised", _ICONS + "lens_toolbar_icons/ask_for_recognition.dds")])),
    ("territory", ("ANP_O_TERRITORY", [("original", FILTER_ALL_ICON),
                                       ("1836", _ICONS + "generic_icons/clock.dds"),
                                       ("capital_state", _ICONS + "generic_icons/state.dds"),
                                       ("capital_province", _ICONS + "lens_toolbar_icons/establish_colony.dds")])),
    ("gov", ("ANP_O_GOV", [("original", FILTER_ALL_ICON),
                           ("monarchy", _ICONS + "law_icons/monarchy.dds"),
                           ("democratic", _ICONS + "law_icons/parliamentary_republic.dds"),
                           ("presidential", _ICONS + "law_icons/presidential_republic.dds"),
                           ("council", _ICONS + "law_icons/council_republic.dds"),
                           ("anarchist", _ICONS + "law_icons/anarchy.dds"),
                           ("fascist", _ICONS + "law_icons/single_party_state.dds"),
                           ("theocracy", _ICONS + "law_icons/theocracy.dds")])),
    ("subject", ("ANP_O_SUBJECT", [("independent", _ICONS + "lens_toolbar_icons/guarantee_independence.dds"),
                                   ("protectorate", _ICONS + "lens_toolbar_icons/protectorate.dds"),
                                   ("puppet", _ICONS + "lens_toolbar_icons/puppet.dds"),
                                   ("personal_union", _ICONS + "lens_toolbar_icons/personal_union.dds")])),
])
for _o, (_l, _vals) in OPTIONS.items():
    for _v, _icon in _vals:
        assert os.path.exists(os.path.join(GAME, _icon)), "option icon missing after a patch: " + _icon
# the Territory option's lands (an All Tags row's lands keys), in its order
TERRITORIES = ["", "_1836", "_cs", "_cp"]
assert len(TERRITORIES) == len(OPTIONS["territory"][1])
# the Government option's laws (the rest are the tag's own); fascist adds the corporate state, as
# vanilla's fascist flags need it (coa_fascist_trigger), anarchist the council republic and cooperative
# ownership its anarchy needs
GOVERNMENTS = {"monarchy": ["law_monarchy"],
               "democratic": ["law_parliamentary_republic", "law_universal_suffrage"],
               "presidential": ["law_presidential_republic", "law_autocracy"],
               "council": ["law_council_republic"],
               "anarchist": ["law_council_republic", "law_anarchy", "law_cooperative_ownership"],
               "fascist": ["law_corporate_state", "law_single_party_state", "law_ethnostate"],
               "theocracy": ["law_theocracy"]}
assert [v for v, _ in OPTIONS["gov"][1][1:]] == list(GOVERNMENTS)
# a law of the tag's own that a government leaves without the law it needs (subjecthood needs a
# monarchy, an elder council a chiefdom) is replaced by its group's law here
LAW_FALLBACK = {"lawgroup_citizenship": "law_national_supremacy", "lawgroup_distribution_of_power": "law_autocracy",
                "lawgroup_economic_system": "law_traditionalism", "lawgroup_rights_of_women": "law_women_own_property",
                "lawgroup_army_model": "law_professional_army", "lawgroup_bureaucracy": "law_appointed_bureaucrats",
                "lawgroup_land_reform": "law_tenant_farmers", "lawgroup_internal_security": "law_no_home_affairs"}


def gov_laws(who, laws, gov):
    """a tag's laws under a government: its own, the government's replacing theirs group by group, then
    any of its own left without a law it needs replaced by LAW_FALLBACK's; returns (laws, fixes)"""
    gl = GOVERNMENTS[gov]
    groups = set(law_grp[l] for l in gl)
    out = [l for l in laws if law_grp[l] not in groups] + gl
    fixes = []
    for _ in range(3):
        bad = [l for l in out if law_needs[l] and not set(law_needs[l]) & set(out)]
        if not bad:
            break
        for l in bad:
            fb = LAW_FALLBACK.get(law_grp[l])
            assert fb, "%s: %s needs %s under %s: give its group a LAW_FALLBACK" % (who, l, law_needs[l], gov)
            out = [fb if x == l else x for x in out]
            fixes.append(fb)
    check_laws("%s (%s)" % (who, gov), out)
    return out, fixes


def opt_is(o, n):
    """script trigger: option o is on its value n (n > 0)"""
    return "anp_o_is = { O = %s V = %d }" % (o, n)


def law_tech_lines(laws):
    """the technology (with prerequisites) the laws need"""
    return ["add_technology_researched = %s" % t
            for t in with_prereqs([law_techs[l][0] for l in laws if law_techs.get(l)])]


def chain(branches, default=None):
    """if / else_if / else lines from [(trigger, [lines])]"""
    out = []
    for i, (cond, body) in enumerate(branches):
        out += ["%s = {" % ("if" if i == 0 else "else_if"), "\tlimit = { %s }" % cond] + ["\t" + l for l in body] + ["}"]
    if default is not None:
        out += (["else = {"] + ["\t" + l for l in default] + ["}"]) if out else default
    return out


# shared effects: each status's technology, each government's laws, the subject pact
option_effects = ["# Generated by _tools/generate_nations_panel.py: what the All Tags page's options give a nation",
                  "# placed from it (scope: the nation, as scope:anp_spawned; root: the country placing it)", ""]
for _k in ("recognised", "unrecognised"):
    option_effects.append("anp_tech_%s = {\n%s\n}\n" % (_k, "\n".join(
        "\tadd_technology_researched = %s" % t for t in with_prereqs(KINDS[_k]["technologies"]))))
_tiers_used = set()
for _g, _gl in GOVERNMENTS.items():
    option_effects.append("anp_gov_%s = {\n%s\n}\n" % (_g, "\n".join(
        "\t" + l for l in law_tech_lines(_gl) + ["activate_law = law_type:%s" % l for l in _gl])))
# the subject pact with the country placing it (vanilla's tributary and vassal under an unrecognised
# overlord, protectorate and puppet otherwise; none under a decentralised one), made straight after its
# country type and before its laws, as for the Nations entries' overlords; not again if it is already
# that country's subject, and never with itself (tag override mode on the country you play)
option_effects.append("""anp_o_subject_pact = {
	if = {
		limit = {
			anp_o_set = { O = subject }
			NOT = { root = scope:anp_spawned }
			NOT = { is_subject_of = root }
		}
		if = {
			limit = { %(pu)s }
			root = { create_diplomatic_pact = { country = scope:anp_spawned type = personal_union } }
		}
		else_if = {
			limit = { root = { is_country_type = unrecognized } }
			if = {
				limit = { %(pr)s }
				root = { create_diplomatic_pact = { country = scope:anp_spawned type = tributary } }
			}
			else = {
				root = { create_diplomatic_pact = { country = scope:anp_spawned type = vassal } }
			}
		}
		else_if = {
			limit = { root = { OR = { is_country_type = recognized is_country_type = colonial is_country_type = company } } }
			if = {
				limit = { %(pr)s }
				root = { create_diplomatic_pact = { country = scope:anp_spawned type = protectorate } }
			}
			else = {
				root = { create_diplomatic_pact = { country = scope:anp_spawned type = puppet } }
			}
		}
	}
}
""" % dict(pu=opt_is("subject", 3), pr=opt_is("subject", 1)))
assert [v for v, _ in OPTIONS["subject"][1]] == ["independent", "protectorate", "puppet", "personal_union"]
for _st in ("protectorate", "puppet", "personal_union", "tributary", "vassal"):
    assert set(SUBJECT_TYPES["subject_type_" + _st]) >= {"recognized", "unrecognized"}, \
        "%s no longer takes recognised and unrecognised subjects" % _st
setup_effects = ["# Generated by _tools/generate_nations_panel.py: each All Tags nation's setup, by the page's options",
                 "# (scope: the nation, as scope:anp_spawned)", ""]


def tag_setup(e):
    """An All Tags nation's setup effect (anp_setup_<tag>): its country type, technology and tax level by
    the Status option (a decentralised tag stays decentralised only with Government and Subject on
    Original and Independent, as no subject type takes a decentralised subject), the subject pact,
    its own laws and their technology, then the Government option's laws"""
    kind, laws = e["kind"], e["setup"]["laws"]
    def status(k, ctype):
        lines = ["set_country_type = %s" % ctype]
        if k == "decentralised":
            lines.append("anp_tech_tier_%d = yes" % e["setup"]["tech_tier"])
            _tiers_used.add(e["setup"]["tech_tier"])
        else:
            lines.append("anp_tech_%s = yes" % k)
        lines += ["%s = yes" % x for x in KINDS[k]["effects"]]
        if KINDS[k].get("tax_level"):
            lines.append("set_tax_level = %s" % KINDS[k]["tax_level"])
        return lines
    if kind == "decentralised":
        own = chain([("OR = { anp_o_set = { O = gov } anp_o_set = { O = subject } }", ["set_country_type = unrecognized"])],
                    ["set_country_type = decentralized"]) + status(kind, "decentralized")[1:]
    else:
        own = status(kind, COUNTRY_TYPE[kind])
    lines = chain([(opt_is("status", 1), status("recognised", "recognized")),
                   (opt_is("status", 2), status("unrecognised", "unrecognized"))], own)
    lines.append("anp_o_subject_pact = yes")
    lines += law_tech_lines(laws) + ["activate_law = law_type:%s" % l for l in laws]
    govs = []
    for n, g in enumerate(GOVERNMENTS, 1):
        _, fixes = gov_laws(e["tag"], laws, g)
        govs.append((opt_is("gov", n), ["anp_gov_%s = yes" % g] + law_tech_lines(fixes) +
                     ["activate_law = law_type:%s" % l for l in fixes]))
    lines += chain(govs)
    setup_effects.append("anp_setup_%s = {\n%s\n}\n" % (e["tag"], "\n".join("\t" + l for l in lines)))


def tag_branches(e, body):
    """if/else lines running body(land) for the land the Territory option picks"""
    br = [(opt_is("territory", n), body(e["lands"][t])) for n, t in enumerate(TERRITORIES) if n and t in e["lands"]]
    return chain(br, body(e["lands"][""]))


def tag_create(e):
    def body(ld):
        lines = ["anp_setup_%s = yes" % e["tag"]]
        for st, ps in ld["by_state"].items():
            ps = [p for p in ps if p != ld["cap_p"]]
            if ps:
                lines.append("s:%s = { set_owner_of_provinces = { country = scope:anp_spawned provinces = { %s } } }"
                             % (st, " ".join(ps)))
        return create_on_province(e["tag"], ld["cap_p"], lines)
    return tag_branches(e, body)


def tag_apply(e):
    """tag override mode: the existing country gets the setup and the land, as for Nations entries;
    Subject: Independent frees it from any overlord, first, so its name sees that"""
    def body(ld):
        return ["s:%s = { set_owner_of_provinces = { country = scope:anp_spawned provinces = { %s } } }"
                % (st, " ".join(ps)) for st, ps in ld["by_state"].items()] + ["set_capital = %s" % ld["cap"]]
    return ["c:%s = {" % e["tag"], "\tsave_scope_as = anp_spawned",
            "\tif = { limit = { NOT = { anp_o_set = { O = subject } } is_subject = yes } make_independent = yes }",
            "\tanp_setup_%s = yes" % e["tag"]] + ["\t" + l for l in tag_branches(e, body)] + ["}"]


# a placing event's last effect: while the Nations page's Availability filter is on, refill its list
# (event anp_pn_list.99), as the tag just placed is now in use
AVAIL_REFILL = """
			if = {
				limit = {
					has_global_variable = anp_f_avail
					NOT = { global_var:anp_f_avail = 0 }
				}
				trigger_event = { id = anp_pn_list.99 }
			}"""
LAND_SGUI = {"": ""}


def unqueue(ev):
    """a placing event's first effect: clear its console relay's marker (anp_q_<ns>_<n>, see RELAY), so
    the same row can be placed or overwritten again at once"""
    q = "anp_q_" + ev.replace(".", "_")
    return "\t\tif = { limit = { has_global_variable = %s } remove_global_variable = %s }" % (q, q)


sgui, sgui_override = [], []
event_files = {ns: ["namespace = %s" % ns, ""] for pair in LAND_EVENTS.values() for ns in pair}
n_row = 0
for vid, e in panel_rows.items():
    on = kind_lines(e["kind"], e["setup"])
    on += ["set_variable = %s" % x for x in e["v"].get("variables", [])]   # e.g. for a dynamic name
    # global variables a dynamic name needs (the warlord cliques' china_shatters)
    on += ["set_global_variable = %s" % x for x in e["v"].get("global_variables", [])]
    src = e["v"].get("formed_from")
    if src:      # spawned as that tag, then changed to its own, for names testing was_formed_from
        on.insert(0, "change_tag = %s" % e["tag"])
    if e["v"].get("religion"):          # its own state religion, e.g. Nuristan's Sunni Islam
        on.append("set_state_religion = rel:%s" % e["v"]["religion"])
    if e["v"].get("cultures") or src:   # its own primary cultures (or its tag's, if spawned as another)
        own = defs[src or e["tag"]]["cultures"]
        on += ["add_primary_culture = cu:%s" % c for c in e["cults"] if c not in own]
        on += ["remove_primary_culture = cu:%s" % c for c in own if c not in e["cults"]]
    if e["v"].get("ruler_culture"):     # a new ruler of that culture, e.g. Majapahit's Javan king
        on.append("create_character = { ruler = yes culture = cu:%s }" % e["v"]["ruler_culture"])
    if e["group"] == "potential":     # which entry placed it, e.g. anp_nation_azb_commune, for AI tuning
        on.append("set_variable = anp_nation_%s" % vid.lower())
    # "overlord": placed only while that tag exists, and made its subject ("subject_type", default
    # protectorate) when created; "overlord_subject_of": also only while the overlord is that tag's
    # direct subject (Upper Peru needs PEU under SPA for its name)
    ov = e["v"].get("overlord")
    need = "\n\t\texists = c:%s" % ov if ov else ""
    if e["v"].get("overlord_subject_of"):
        need += "\n\t\tc:%s ?= { is_direct_subject_of = c:%s }" % (ov, e["v"]["overlord_subject_of"])
    if e["v"].get("overlord_trigger"):   # what the overlord must be, e.g. Alash Autonomy needs a republican Russia
        need += "\n\t\tc:%s ?= { %s }" % (ov, e["v"]["overlord_trigger"])
    if ov:
        # straight after its country type (a subject type allows only some types, so not before), and
        # before its laws: the game picks a dynamic name again when the country type or laws change, not
        # when it becomes a subject, so names needing the overlord (Bechuanaland's British ensign) must
        # see the pact by then. Placed after the laws, an existing Tswana became Britain's protectorate
        # yet stayed "Botswana".
        at = next(i for i, l in enumerate(on) if l.startswith("set_country_type")) + 1
        on.insert(at, "c:%s = { create_diplomatic_pact = { country = scope:anp_spawned type = %s } }"
                  % (ov, e["v"].get("subject_type", "protectorate")))

    def create(ld):
        """create_country lines for one of its lands: its claims and the rest of its provinces"""
        lines = on + ["s:%s = { add_claim = scope:anp_spawned }" % s for s in ld["claims"]]
        for s, ps in ld["by_state"].items():
            ps = [p for p in ps if p != ld["cap_p"]]
            if ps:
                lines.append("s:%s = { set_owner_of_provinces = { country = scope:anp_spawned provinces = { %s } } }"
                             % (s, " ".join(ps)))
        return create_on_province(src or e["tag"], ld["cap_p"], lines)

    def apply(ld, form=False):
        """The same setup on an existing country, which keeps everything else (its land, diplomacy,
        power bloc, technology): its laws, country type and the rest are set, technology only added,
        and it takes this land too, whoever holds it, with its capital here. Used by tag override
        mode (on the tag itself) and, with form, by a "formed_from" entry whose source tag exists:
        that country changes into the entry's tag, as when vanilla forms a nation from it."""
        lines = [l for l in on if not l.startswith("change_tag")]
        # it is this entry now: drop the variable of any other entry of its tag placed on it before, or
        # both entries' flags ("flag_in_game", keyed to these variables) would match
        lines += ["remove_variable = anp_nation_%s" % o["id"].lower() for o in POTENTIAL_NATIONS
                  if o["tag"] == e["tag"] and o["id"] != vid]
        if e["v"].get("cultures") or src:    # guarded, as the existing country's cultures may differ
            lines = [l for l in lines if not l.startswith(("add_primary_culture", "remove_primary_culture"))]
            lines += ["if = { limit = { NOT = { country_has_primary_culture = cu:%s } } add_primary_culture = cu:%s }"
                      % (c, c) for c in e["cults"]]
            lines += ["if = { limit = { country_has_primary_culture = cu:%s } remove_primary_culture = cu:%s }"
                      % (c, c) for c in defs[src or e["tag"]]["cultures"] if c not in e["cults"]]
        if ov:                               # not again if it is already that overlord's subject
            lines = [l if not l.startswith("c:%s = { create_diplomatic_pact" % ov) else
                     "if = { limit = { NOT = { is_subject_of = c:%s } } %s }" % (ov, l) for l in lines]
        else:                                # an independent entry frees it from any overlord, first, so
            lines.insert(0, "if = { limit = { is_subject = yes } make_independent = yes }")   # its name sees that
        lines += ["s:%s = { add_claim = scope:anp_spawned }" % s for s in ld["claims"]]
        lines += ["s:%s = { set_owner_of_provinces = { country = scope:anp_spawned provinces = { %s } } }"
                  % (s, " ".join(ps)) for s, ps in ld["by_state"].items()]
        lines.append("set_capital = %s" % ld["cap"])
        if form:
            return ["c:%s = {" % src, "\tchange_tag = %s" % e["tag"], "\tsave_scope_as = anp_spawned"] + \
                ["\t" + l for l in lines] + ["}"]
        return ["c:%s = {" % e["tag"], "\tsave_scope_as = anp_spawned"] + ["\t" + l for l in lines] + ["}"]

    def create_or_form(ld):
        """a "formed_from" entry: the source country forms it if it exists, else it is created as the
        source tag and changed (both count as formed from it, which its name needs)"""
        return ["if = {", "\tlimit = { exists = c:%s }" % src] + ["\t" + l for l in apply(ld, True)] + \
            ["}", "else = {"] + ["\t" + l for l in create(ld)] + ["}"]

    n_row += 1
    e["events"], e["override_events"] = {}, {}
    if e["group"] == "tag":
        tag_setup(e)
    for sfx in [""]:
        ld = e["lands"][sfx]
        pre = LAND_SGUI[sfx]
        body = "\n".join("\t\t\t" + l for l in (tag_create(e) if e["group"] == "tag" else
                                                    (create_or_form if src else create)(ld)))
        ev = e["events"][sfx] = "%s.%d" % (LAND_EVENTS[sfx][0], n_row)
        oev = e["override_events"][sfx] = "%s.%d" % (LAND_EVENTS[sfx][1], n_row)
        # tag override mode (the panel's checkbox): a row whose tag exists runs anp_override_<id>, which
        # applies the entry to that country (its overlord conditions still hold; formed_from does not)
        ov_need = need
        sgui_override.append("""anp_override_%s%s = {
	scope = country
	is_valid = {
		exists = c:%s%s
	}
	effect = {
		trigger_event = { id = %s }
	}
}
""" % (pre, vid, e["tag"], ov_need, oev))
        event_files[LAND_EVENTS[sfx][1]].append("""%s = {
	type = country_event
	hidden = yes
	immediate = {
%s
		if = {
			limit = {
				exists = c:%s%s
			}
%s
		}
	}
}
""" % (oev, unqueue(oev), e["tag"], ov_need.replace("\n\t\t", "\n\t\t\t\t"),
       "\n".join("\t\t\t" + l for l in (tag_apply(e) if e["group"] == "tag" else apply(ld)))))
        sgui.append("""anp_spawn_%s%s = {
	scope = country
	is_shown = {
		NOT = { exists = c:%s }
	}
	is_valid = {
		NOT = { exists = c:%s }%s
	}
	effect = {
		trigger_event = { id = %s }
	}
}
""" % (pre, vid, e["tag"], e["tag"], need, ev))
        event_files[LAND_EVENTS[sfx][0]].append("""%s = {
	type = country_event
	hidden = yes
	immediate = {
%s
		if = {
			limit = {
				NOT = { exists = c:%s }%s
			}
%s
		}
	}
}
""" % (ev, unqueue(ev), e["tag"], need.replace("\n\t\t", "\n\t\t\t\t"), body + AVAIL_REFILL))
write("common/scripted_guis/zz_anp_spawn_sguis.txt", "\n".join(sgui + sgui_override))
for _t in sorted(_tiers_used):
    option_effects.append("anp_tech_tier_%d = {\n%s\n}\n" % (_t, "\n".join(
        "\tadd_technology_researched = %s" % x for x in with_prereqs(TECH_TIERS[_t]))))
write("common/scripted_effects/anp_option_effects.txt", "\n".join(option_effects))
write("common/scripted_effects/anp_setup_effects.txt", "\n".join(setup_effects))

# The mod's own coats of arms (_tools/anp_coat_of_arms.txt, hand-edited), and a flag definition for
# each entry with "flag_in_game", so the nation it places flies its panel flag (its "flag", with the
# overlord's canton if it has "flag_canton"), keyed to its anp_nation_<id> variable so only nations
# placed from the panel get it. A tag's vanilla definitions are copied in with ours, whether the game
# merges a tag's definitions across files or takes the last file's (ours sorts after vanilla's).
write("common/coat_of_arms/coat_of_arms/anp_coat_of_arms.txt",
      read(os.path.join(MOD, "_tools", "anp_coat_of_arms.txt")))
# the mod's own flag definitions (_tools/anp_flag_definitions.txt, hand-edited; for NEW_TAGS), copied
# in like the coats of arms; they replace vanilla's for a tag in the flag_in_game file below
_own_fd_text = read(os.path.join(MOD, "_tools", "anp_flag_definitions.txt"))
_fd_text = read(os.path.join(C, "flag_definitions", "00_flag_definitions.txt"))
_fd_blocks = {}
for _src in (_fd_text, _own_fd_text):
    _fd_clean = strip_comments(_src)
    _i = 0
    while True:
        _m = re.compile(r"^(\w+)\s*=\s*\{", re.M).search(_fd_clean, _i)
        if not _m:
            break
        _j, _d = _m.end(), 1
        while _d:
            _d += {"{": 1, "}": -1}.get(_fd_clean[_j], 0)
            _j += 1
        _fd_blocks[_m.group(1)] = _fd_clean[_m.end():_j - 1]
        _i = _j
_own_fd_tags = re.findall(r"^(\w+)\s*=\s*\{", strip_comments(_own_fd_text), re.M)
_bad = [t for t in _own_fd_tags if t not in defs]
assert not _bad, "anp_flag_definitions.txt: tags neither vanilla's nor in NEW_TAGS: %s" % _bad
_game_flags = {}     # tag -> our flag definitions for it
for _v in POTENTIAL_NATIONS:
    if _v.get("flag_in_game"):
        assert _v.get("flag"), "%s: flag_in_game needs a flag" % _v["id"]
        _canton = ("\t\tallow_overlord_canton = yes\n" if _v.get("flag_canton") else "")
        if _v.get("flag_canton_scale"):
            _canton += "\t\toverlord_canton_scale = { %s %s }\n" % tuple(_v["flag_canton_scale"])
        _game_flags.setdefault(_v["tag"], []).append(
            "\tflag_definition = {  # %s\n\t\tcoa = %s\n%s\t\tpriority = 500\n"
            "\t\ttrigger = {\n\t\t\texists = scope:actor\n\t\t\tscope:actor ?= { has_variable = anp_nation_%s }\n"
            "\t\t}\n\t}" % (_v["name"], _v["flag"], _canton, _v["id"].lower()))
# a dynamic name of ours with a "flag": that flag whenever the name's trigger holds (priority 100: over
# vanilla's republic and ensign flags, under its communist and fascist ones and the panel's own)
for _tag, _names in DYNAMIC_NAMES.items():
    for _n in _names:
        if _n.get("flag"):
            _game_flags.setdefault(_tag, []).append(
                "\tflag_definition = {  # %s\n\t\tcoa = %s\n\t\tsubject_canton = %s\n\t\tpriority = 100\n"
                "\t\ttrigger = {\n%s\n\t\t}\n\t}" % (_n["name"], _n["flag"], _n["flag"],
                "\n".join("\t\t\t" + l for l in _n["trigger"].splitlines())))
# a dynamic name's "flag_of" (a tag): that country's own flag, as its laws give it. Its vanilla flag
# definitions are copied with the name's trigger, priority 100 + theirs (so their order holds and they win
# over the tag's own), and their triggers tested on that country: vanilla's coa_def_*_flag_trigger that
# only test scope:actor are written out for it, and a definition with any other (the ensigns, which test
# its own overlord) or another scope is left out.
_coa_trig_text = strip_comments(read(os.path.join(C, "scripted_triggers", "00_coa_triggers.txt")))
_coa_simple = {}
for _m in re.finditer(r"^(coa_def_\w+)\s*=\s*\{", _coa_trig_text, re.M):
    _j, _d = _m.end(), 1
    while _d:
        _d += {"{": 1, "}": -1}.get(_coa_trig_text[_j], 0)
        _j += 1
    _mm = re.fullmatch(r"\s*exists\s*=\s*scope:actor\s+scope:actor\s*\?=\s*\{(.*)\}\s*",
                       _coa_trig_text[_m.end():_j - 1], re.S)
    if _mm and "scope:" not in _mm.group(1):
        _coa_simple[_m.group(1)] = " ".join(_mm.group(1).split())


def _sub_blocks(text, key):
    """The bodies of each `key = { ... }` directly in text."""
    out, i = [], 0
    while True:
        m = re.compile(r"\b%s\s*=\s*\{" % key).search(text, i)
        if not m:
            return out
        j, d = m.end(), 1
        while d:
            d += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        out.append(text[m.end():j - 1])
        i = j


def _mirror_flags(of, label, trigger):
    assert of in _fd_blocks, "flag_of: %s has no flag definitions" % of
    out = []
    for fd in _sub_blocks(_fd_blocks[of], "flag_definition"):
        coa = re.search(r"\bcoa\s*=\s*(\w+)", fd)
        if not coa or coa.group(1) == "list":
            continue
        sc = re.search(r"\bsubject_canton\s*=\s*(\w+)", fd)
        pr = re.search(r"\bpriority\s*=\s*(\d+)", fd)
        trig = _sub_blocks(fd, "trigger")
        trig = trig[0] if trig else ""
        bad = []

        def _inline(m):
            if m.group(1) not in _coa_simple:
                bad.append(m.group(1))
                return m.group(0)
            x = "c:%s ?= { %s }" % (of, _coa_simple[m.group(1)])
            return x if m.group(2) == "yes" else "NOT = { %s }" % x
        trig = re.sub(r"\b(coa_def_\w+)\s*=\s*(yes|no)\b", _inline, trig)
        if bad or re.search(r"scope:(?!actor\b)", trig):
            continue
        trig = " ".join(trig.replace("scope:actor", "c:" + of).split())
        out.append("\tflag_definition = {  # %s, %s's %s\n\t\tcoa = %s\n\t\tsubject_canton = %s\n"
                   "\t\tpriority = %d\n\t\ttrigger = {\n%s%s\n\t\t}\n\t}"
                   % (label, of, coa.group(1), coa.group(1), sc.group(1) if sc else coa.group(1),
                      100 + int(pr.group(1) if pr else 1),
                      "\n".join("\t\t\t" + l for l in trigger.splitlines()),
                      ("\n\t\t\t" + trig) if trig else ""))
    assert out, "flag_of: no flag definition of %s could be copied" % of
    return out


for _tag, _names in DYNAMIC_NAMES.items():
    for _n in _names:
        if _n.get("flag_of"):
            assert not _n.get("flag"), "DYNAMIC_NAMES %s: flag or flag_of, not both" % _tag
            _game_flags.setdefault(_tag, []).extend(_mirror_flags(_n["flag_of"], _n["name"], _n["trigger"]))
# All of it goes into one copy of vanilla's 00_flag_definitions.txt, under its name, so it replaces
# vanilla's: the game keeps a tag's first block and drops any later one ("Duplicated key ... will not be
# created" in error.log), so a tag defined in two files lost our definitions (MOL, SAR, TSW behind
# vanilla's, and FLK, GEN, GUY's dynamic-name flags behind the mod's own file). Each tag's block is
# vanilla's, the mod's own (_tools/anp_flag_definitions.txt) or empty, with ours added at its end.
_out = ["# Generated by _tools/generate_nations_panel.py: vanilla's flag definitions, the mod's own for",
        "# its new tags (_tools/anp_flag_definitions.txt) and the flags vanilla does not give (entries",
        "# with \"flag_in_game\", DYNAMIC_NAMES with a \"flag\" or \"flag_of\"), in one file named as",
        "# vanilla's so it replaces it: the game drops a tag's second block.",
        "\n".join(re.findall(r"^@\w+\s*=.*$", _fd_text, re.M)), ""]
for _tag in list(_fd_blocks) + sorted(set(_game_flags) - set(_fd_blocks)):   # then tags with none (the cliques)
    _out.append("%s = {%s%s\n}" % (_tag, _fd_blocks.get(_tag, "").rstrip(),
                                    "".join("\n" + x for x in _game_flags.get(_tag, []))))
write("common/flag_definitions/00_flag_definitions.txt", "\n".join(_out) + "\n")
# The mod's own dynamic names (DYNAMIC_NAMES in nations.py) go into a copy of vanilla's own file, under
# its name, so it replaces vanilla's: added to a separate file, GER's West Germany never showed in game
# (the game kept vanilla's GER block and ignored ours). Each name is put at the end of its tag's vanilla
# block, or in a new block; rebuilt from vanilla every run, so it follows patches.
_dn_file = os.path.join(C, "dynamic_country_names", "00_dynamic_country_names.txt")
_dn_raw = read(_dn_file)


def _block_end(text, start):
    """the index of the closing brace of the block opening at text[start] ('{'), skipping comments"""
    d, k = 0, start
    while k < len(text):
        ch = text[k]
        if ch == "#":
            k = text.find("\n", k)
            if k < 0:
                break
            continue
        if ch == "{":
            d += 1
        elif ch == "}":
            d -= 1
            if d == 0:
                return k
        k += 1
    raise AssertionError("unclosed block in %s" % _dn_file)


if DYNAMIC_NAMES:
    _dn_loc = ["l_english:"]
    _dn_out = _dn_raw
    for _tag in sorted(DYNAMIC_NAMES):
        assert _tag in defs, "DYNAMIC_NAMES: unknown tag %s" % _tag
        _names = []
        for _n in DYNAMIC_NAMES[_tag]:
            assert _n["key"].startswith("anp_"), "DYNAMIC_NAMES %s: keys start with anp_" % _tag
            _names.append("\tdynamic_country_name = {  # %s (Add Nations Panel)\n\t\tname = %s\n\t\tadjective = %s_adj\n"
                          "\t\tis_main_tag_only = yes\n\t\tpriority = %d\n\t\ttrigger = {\n%s\n\t\t}\n\t}"
                          % (_n["name"], _n["key"], _n["key"], _n["priority"],
                             "\n".join("\t\t\t" + l for l in _n["trigger"].splitlines())))
            _dn_loc += [' %s: "%s"' % (_n["key"], _n["name"]), ' %s_adj: "%s"' % (_n["key"], _n["adjective"])]
            vanilla_loc[_n["key"]] = _n["name"]
        _m = re.search(r"^%s\s*=\s*\{" % _tag, _dn_out, re.M)
        if _m:
            _e = _block_end(_dn_out, _m.end() - 1)
            _dn_out = _dn_out[:_e] + "\n".join(_names) + "\n" + _dn_out[_e:]
        else:
            _dn_out = _dn_out.rstrip("\n") + "\n\n%s = {  # Add Nations Panel\n%s\n}\n" % (_tag, "\n".join(_names))
    write("common/dynamic_country_names/00_dynamic_country_names.txt",
          "# Vanilla's file with Add Nations Panel's dynamic names added (DYNAMIC_NAMES in _tools/nations.py),\n"
          "# generated by _tools/generate_nations_panel.py from the game's own copy\n" + _dn_out)
    write("localization/english/anp_dynamic_names_l_english.yml", "\n".join(_dn_loc) + "\n")
for ns, fname in (("anp_panel", "anp_panel_spawn_events"), ("anp_override", "anp_override_events")):
    write("events/%s.txt" % fname, "\n".join(event_files[ns]))

# An observer's console runs an event's effects inside the console, where the game forbids random
# numbers: placing Uzbekistan that way crashed the game as it moved the armies on the land taken
# (military_formation_manager). So the console fires a relay (<ns>_relay.N) that only queues the real
# event (after RELAY_DAYS), which then runs in the game's own update, as the scripted GUIs' events do.
# The console fires it with no target, then on each fallback tag; only the first to run queues its
# event (a global variable, anp_q_<ns>_<n>, lasting a day longer), so the country placing it, the All
# Tags page's overlord, is the one observed, and an override is applied once.
RELAY = {ns: ns + "_relay" for ns in event_files}
relay = ["# Generated by _tools/generate_nations_panel.py: an observer's console fires these, each queueing",
         "# its event (the same number), so it runs outside the console"]
_made = {ns: sorted(int(ev.split(".")[1]) for e in panel_rows.values()
                    for ev in list(e["events"].values()) + list(e["override_events"].values()) if ev.split(".")[0] == ns)
         for ns in event_files}
for ns in event_files:
    relay += ["", "namespace = %s" % RELAY[ns]]
    for n in _made[ns]:
        q = "anp_q_%s_%d" % (ns, n)
        relay.append("%s.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                     "\t\tif = {\n\t\t\tlimit = { NOT = { has_global_variable = %s } }\n"
                     "\t\t\tset_global_variable = { name = %s days = %d }\n"
                     "\t\t\ttrigger_event = { id = %s.%d days = %d }\n\t\t}\n\t}\n}"
                     % (RELAY[ns], n, q, q, RELAY_DAYS + 1, ns, n, RELAY_DAYS))
write("events/anp_console_relay_events.txt", "\n".join(relay) + "\n")
# Only the console fires the relays, so the game logged each as orphaned (about 1,700 lines in
# error.log). Listing them in an on_action that nothing ever fires marks them as used.
write("common/on_actions/anp_console_relays.txt",
      "# Generated by _tools/generate_nations_panel.py: never fired. It lists the console relays\n"
      "# (events/anp_console_relay_events.txt) so the game does not log them as orphaned events.\n"
      "# Its trigger reads the anp_cd_<id> global variables and the Nations list's flags, which otherwise\n"
      "# only the GUI reads, and each entry's anp_nation_<id> variable, kept for later AI work, so the\n"
      "# game does not log them as set but never used.\n"
      "anp_console_relays = {\n\ttrigger = {\n\t\tOR = {\n%s\n\t\t}\n\t}\n\tevents = {\n%s\n\t}\n}\n"
      % ("\n".join("\t\t\thas_global_variable = anp_cd_%s\n"
                   "\t\t\tis_target_in_global_variable_list = { name = anp_pn_list target = flag:%s }\n"
                   "\t\t\thas_variable = anp_nation_%s" % (v["id"], v["id"], v["id"].lower())
                   for v in POTENTIAL_NATIONS),
         "\n".join("\t\t%s.%d" % (RELAY[ns], n) for ns in event_files for n in _made[ns])))

# The panel is a vanilla side panel: a default_block_window (block_windows.gui: vanilla's width,
# header, back and close buttons, frame and animations) placed among the vanilla panels in
# ingame_hud.gui's panel row. Rows look like the Ledger's country entries: flag (with vanilla's
# cloth overlay and dark rank frame), name in bold with its subtitle under it, and the state count on
# the right. The tooltip has the rest.
ROW_W = 530                          # vanilla's @panel_width is 540
ROOT = "GetMetaPlayer.GetPlayedOrObservedCountry"
HAS_ROOT = ROOT + ".IsValid"
SG = "GetScriptedGui('anp_spawn_%s').%s( GuiScope.SetRoot( " + ROOT + ".MakeScope ).End )"
SGO = "GetScriptedGui('anp_override_%s').%s( GuiScope.SetRoot( " + ROOT + ".MakeScope ).End )"
# tag override mode, the checkbox under the panel's list (off by default; a GUI variable, so per player)
OVERRIDE_ON = "GetVariableSystem.Exists('anp_override')"
def fold(text):
    """lower case without accents, for sorting (Ōita sorts with the Os)"""
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c)).lower()


SORTS = [("name", "ANP_COL_NAME", lambda e: fold(e["v"]["name"])),
         ("tag", "ANP_COL_TAG", lambda e: e["tag"]),
         ("culture", "ANP_COL_CULTURE", lambda e: [fold(loc_text(c)) for c in e["cults"]]),
         # the strategic region of its capital, then name (the list's own order)
         ("region", "ANP_COL_REGION", lambda e: fold(loc_text(strategic[e["cap"]])) if e["cap"] in strategic else "~")]
# vanilla's flag rank frame (gfx/interface/flag/flag_power_small.dds, 4 frames: unranked, minor,
# major, great power), drawn around a flag of w x h like vanilla's small_flag (48x32 -> 62x46)
FLAG_FRAME = ('button = {\n\t\t\t\t\ttexture = "gfx/interface/flag/flag_power_small.dds"\n'
              '\t\t\t\t\tsize = { %d %d }\n\t\t\t\t\tframesize = { 124 92 }\n\t\t\t\t\tframe = 0\n'
              '\t\t\t\t\tparentanchor = center\n\t\t\t\t\talwaystransparent = yes\n\t\t\t\t}')


def fmt_pop(n):
    return "%.1fM" % (n / 1e6) if n >= 1e6 else "%dk" % round(n / 1e3)


# A potential nation's tooltip shows the rank it would roughly have (vanilla ranks come from prestige,
# which a nation only has once it exists), estimated from the 1836 population of its land; an entry's
# "rank" (a common/country_ranks key) overrides it.
RANK_BY_POP = {"recognised": [(25e6, "great_power"), (8e6, "major_power"), (1e6, "minor_power"),
                              (0, "insignificant_power")],
               "unrecognised": [(25e6, "unrecognized_major_power"), (3e6, "unrecognized_regional_power"),
                                (0, "unrecognized_power")]}


def expected_rank(e):
    return e["v"].get("rank") or next(r for floor, r in RANK_BY_POP[e["kind"]] if e["pop"] >= floor)


def vis(cond, base=None):
    """a visible = line for the And of the conditions given"""
    cs = [c for c in (base, cond) if c]
    if not cs:
        return ""
    return 'visible = "[%s]"' % (cs[0] if len(cs) == 1 else "And(%s)" % ", ".join(cs))


# The rows are one shared component: anp_row (and anp_tooltip for their tooltips) holds the whole
# layout, and each entry's own type (anp_row_<id>, anp_tooltip_<id>) only fills its slots (blocks):
# its flag, name, lands, scripted GUIs and console commands. The panel lists each row once per sort
# order, so the layout must not be repeated per entry: with it written out in full for 734 All Tags
# nations the GUI came to 9 MB and the game crashed while loading.
# An observer's scripted GUI commands are ignored, so for observers a row's button runs the console
# instead: the hidden event with no target, then on CONSOLE_FALLBACK_TAGS in case that fails; the
# event ignores its target and checks again, so only the first one that runs places it.
# Tag override mode: while the panel's checkbox is on and the tag is in use, the row runs its
# override scripted GUI (or console event) instead, applying the entry to the existing country.
# Observing nothing, there is no country to run the scripted GUI's checks for, so the rows are
# hidden (the page shows a note instead).
ROW_BUTTONS = """				button = {
					using = clean_button
					size = { 100%% 100%% }
					visible = "[Not(GetMetaPlayer.IsObserver)]"
					block "anp_%(p)svalid" {}
					block "anp_%(p)sexecute" {}
					block "anp_tooltip" {}
				}
				button = {
					using = clean_button
					size = { 100%% 100%% }
					visible = "[And(And(GetMetaPlayer.IsObserver, %(root)s), IsGamePaused)]"
					block "anp_%(p)svalid" {}
					block "anp_%(p)sconsole" {}
					block "anp_tooltip" {}
				}
				button = {
					using = clean_button
					size = { 100%% 100%% }
					visible = "[And(And(GetMetaPlayer.IsObserver, %(root)s), Not(IsGamePaused))]"
					enabled = no
					tooltip = "ANP_PAUSE_TT"
				}"""
gui_types = ["""	# the shared row: flag (with vanilla's cloth overlay and dark rank frame), name in bold, its
	# subtitle or capital state under it, its state count on the right and "Tag in use" under that.
	# Its slots: anp_flag, anp_name, anp_lands (anp_row_sub / anp_row_count per land), the scripted
	# GUI calls (anp_valid, anp_execute, anp_console and the override's anp_o...), anp_shown and
	# anp_taken (whether its tag is free or in use) and anp_tooltip.
	type anp_row = widget {
		size = { %(w)d 56 }
		# override mode off: place it (greyed out while its tag is in use)
		widget = {
			size = { 100%% 100%% }
			visible = "[Not(%(ov)s)]"
%(spawn)s
		}
		# override mode on: place it while its tag is free, else apply it to that country
		widget = {
			size = { 100%% 100%% }
			visible = "[%(ov)s]"
			widget = {
				size = { 100%% 100%% }
				block "anp_shown" {}
%(spawn)s
			}
			widget = {
				size = { 100%% 100%% }
				block "anp_taken" {}
%(override)s
			}
		}
		widget = {
			position = { 10 0 }
			parentanchor = vcenter
			size = { 57 38 }
			alwaystransparent = yes
			icon = {
				size = { 100%% 100%% }
				block "anp_flag" {}
				alwaystransparent = yes
			}
			%(frame)s
		}
		textbox = {
			position = { 80 6 }
			size = { 360 24 }
			align = nobaseline
			elide = right
			using = fontsize_large
			default_format = "#bold"
			alwaystransparent = yes
			block "anp_name" {}
		}
		block "anp_lands" {}
		widget = {
			position = { -12 29 }
			parentanchor = right
			size = { 80 20 }
			visible = "[%(root)s]"
			alwaystransparent = yes
			widget = {
				size = { 100%% 100%% }
				visible = "[Not(%(ov)s)]"
				textbox = {
					size = { 100%% 100%% }
					align = right|nobaseline
					alwaystransparent = yes
					block "anp_taken" {}
					text = "ANP_STATUS_ON_MAP"
				}
			}
			widget = {
				size = { 100%% 100%% }
				visible = "[%(ov)s]"
				textbox = {
					size = { 100%% 100%% }
					align = right|nobaseline
					alwaystransparent = yes
					block "anp_taken" {}
					text = "ANP_STATUS_ON_MAP_OVERRIDE"
				}
			}
		}
	}

	# under the name: a potential nation's subtitle (weak), an All Tags nation's capital state (plain,
	# like the rank under a name in Diplomacy's Release Subject tab); an All Tags row's texts are those
	# of the land its Territory option picks
	type anp_row_sub = textbox {
		position = { 80 29 }
		size = { 360 20 }
		align = nobaseline
		elide = right
		alwaystransparent = yes
	}
	type anp_row_sub_weak = anp_row_sub {
		default_format = "#weak"
	}
	# its state count
	type anp_row_count = textbox {
		position = { -12 6 }
		parentanchor = right
		size = { 80 24 }
		align = right|nobaseline
		using = fontsize_large
		default_format = "#bold"
		alwaystransparent = yes
		tooltip = "ANP_STATES_TT"
	}

	# the shared tooltip, laid out like vanilla's country tooltip (FancyTooltipWidgetType): flag, name
	# and tag in a header tinted with its map colour, then its body (anp_body): government, cultures,
	# religion, capital, states and provinces (game concepts, hoverable; an All Tags row has one text
	# per land), and for potential nations anp_tt_story, its subtitle and description
	type anp_tooltip = FancyTooltipWidgetType {
		blockoverride "name" {
			block "anp_name" {}
		}
		blockoverride "type" {
			block "anp_tag" {}
		}
		blockoverride "color" {
			block "anp_color" {}
		}
		blockoverride "icon_background_texture" {}
		blockoverride "icon_frame" {}
		blockoverride "tooltip_icon_position" {
			position = { 11 3 }
		}
		blockoverride "header_text_margin_left" {
			margin_left = 72
		}
		blockoverride "replace_icon" {
			icon = {
				size = { 48 32 }
				parentanchor = center
				block "anp_flag" {}
				%(tt_frame)s
			}
		}
		blockoverride "tooltip_content_before" {}
		blockoverride "tooltip_content" {
			flowcontainer = {
				direction = vertical
				ignoreinvisible = yes
				block "anp_body" {}
			}
		}
	}
	type anp_tt_text = DefaultTooltipTextBox {
		autoresize = yes
		multiline = yes
		maximumsize = { 400 -1 }
	}
	type anp_tt_story = flowcontainer {
		direction = vertical
		tooltip_divider = {}
		textbox = {
			autoresize = yes
			align = left|nobaseline
			using = fontsize_large
			default_format = "#bold"
			block "anp_sub" {}
		}
		textbox = {
			autoresize = yes
			multiline = yes
			maximumsize = { 400 -1 }
			margin_top = 4
			align = left|nobaseline
			block "anp_desc" {}
		}
		textbox = {		# last, its theme: small, italic and grey (vanilla's weak style)
			autoresize = yes
			margin_top = 6
			align = left|nobaseline
			using = fontsize_small
			default_format = "#weak"
			block "anp_theme" {}
		}
	}
""" % dict(w=ROW_W, ov=OVERRIDE_ON, root=HAS_ROOT,
           spawn=ROW_BUTTONS % dict(p="", root=HAS_ROOT), override=ROW_BUTTONS % dict(p="o", root=HAS_ROOT),
           frame=FLAG_FRAME % (74, 55), tt_frame=FLAG_FRAME % (62, 46))]
panel_loc, panel_no_flag = [], []
for vid, e in panel_rows.items():
    r, g, b = (int(x) / 255.0 for x in e["rgb"].split())
    def cmd(ev):     # the event's relay (see RELAY), with no target, then on each fallback tag
        ns, n = ev.split(".")
        ev = "%s.%s" % (RELAY[ns], n)
        return ";".join(["event %s" % ev] + ["event %s %s" % (ev, t) for t in CONSOLE_FALLBACK_TAGS])
    console = {sfx: cmd(ev) for sfx, ev in e["events"].items()}
    oconsole = {sfx: cmd(ev) for sfx, ev in e["override_events"].items()}
    # rows drawn from a script-built list reach their console commands and state counts by id
    # (anp_console_<id>, and anp_oconsole_<id> for tag override mode)
    for sfx in e["events"]:
        panel_loc += [' anp_console_%s%s: "%s"' % (LAND_SGUI[sfx], vid, console[sfx]),
                      ' anp_oconsole_%s%s: "%s"' % (LAND_SGUI[sfx], vid, oconsole[sfx])]
    panel_loc += [' anp_pn_%s_states%s: "%d"' % (vid, sfx, len(ld["by_state"])) for sfx, ld in e["lands"].items()]
    if e["group"] == "tag":
        panel_loc.append(' anp_id_%s: "%s"' % (vid, vid))     # a country definition's bare tag (anp_id)
    if e["group"] != "tag":     # its flag
        # The flag: the UI cannot draw a non-existent tag's flag, so _tools/render_flags.py draws each
        # entry's vanilla coat of arms into gfx/interface/anp_flags/<id>.dds; without one, a swatch of
        # the tag's map colour.
        flag_file = "gfx/interface/anp_flags/%s.dds" % vid
        if os.path.exists(os.path.join(MOD, flag_file)):
            flag = 'texture = "%s"\n\t\t\tusing = flag_overlay' % flag_file
        else:
            flag = 'texture = "gfx/interface/colors/white.dds"\n\t\t\tcolor = { %.3f %.3f %.3f 1 }' % (r, g, b)
            panel_no_flag.append(vid)
    laws = e["setup"]["laws"]
    gov = next((l for l in laws if l in GOVERNANCE_LAWS), "law_monarchy")
    power = next((l for l in laws if l in POWER_LAWS), None)
    concept = lambda key, label: "[Concept('%s', '%s')]" % (key, label)    # a hoverable game concept
    panel_loc += [
        ' anp_pn_%s: "%s"' % (vid, e["v"]["name"]),
        ' anp_pn_%s_tag: "#regular_size;bold;white %s#!"' % (vid, e["tag"]),    # bigger, bold and light
        ' anp_pn_%s_desc: "%s"' % (vid, e["v"].get("description", "").replace('"', "'")),
    ]
    if e["group"] != "tag":      # its theme, last in its tooltip
        panel_loc.append(' anp_pn_%s_theme: "%s"' % (vid, {k: t for k, t, _ in THEMES}[entry_theme(e["v"])]))
    for sfx, ld in e["lands"].items():
        panel_loc += [
            ' anp_pn_%s_sub%s: "%s"' % (vid, sfx, "$%s$" % ld["cap"] if e["group"] == "tag"   # All Tags nations: their state
                                        else e["v"]["subtitle"].replace('"', "'")),
            # laws, cultures, religion (with its icon) and capital as the game's own objects, so each is
            # hoverable like in vanilla tooltips; "Government" shows its governance law with its
            # distribution of power law in brackets (the game picks the government type, e.g.
            # Kaiserreich, from these and more); under the capital, the strategic region it is in (the
            # Region sort's)
            ' anp_pn_%s_tt%s: "%s%s: #v %s#!%s\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %d#!\\n%s: #v %d#!%s"'
            % (vid, sfx,
               # potential nations' expected rank on top, written like vanilla's country tooltip
               "" if e["group"] == "tag" else "[concept_rank]: #variable $%s$#!\\n\\n" % expected_rank(e),
               concept("concept_government_type", "Government"), "[GetLawType('%s').GetName]" % gov,
               " (#v [GetLawType('%s').GetName]#!)" % power if power else "",
               concept("concept_culture", "Cultures"), ", ".join("[GetCulture('%s').GetName]" % c for c in e["cults"]),
               concept("concept_religion", "Religion"), "[GetReligion('%s').GetName]" % e["rel"] if e["rel"] else "-",
               concept("concept_capital_state", "Capital"), "[GetStateRegion('%s').GetName]" % ld["cap"],
               concept("concept_strategic_region", "Strategic Region"),
               "$%s$" % strategic[ld["cap"]] if ld["cap"] in strategic else "-",
               concept("concept_state", "States"), len(ld["by_state"]),
               concept("concept_province", "Provinces"), len(ld["provs"]),
               ("\\n\\n#r Needs $%s$ on the map%s#!, and becomes its %s." % (
                   e["v"]["overlord"],
                   (" as $%s$'s subject" % e["v"]["overlord_subject_of"]) if e["v"].get("overlord_subject_of") else
                   (" " + e["v"]["overlord_trigger_desc"]) if e["v"].get("overlord_trigger_desc") else "",
                   concept("concept_subject", e["v"].get("subject_type", "protectorate").replace("_", " "))))
               if e["v"].get("overlord") else ""),
        ]


def sort_var_is(var, val, default):
    c = "GetVariableSystem.HasValue('%s', '%s')" % (var, val)
    return "Or(%s, Not(GetVariableSystem.Exists('%s')))" % (c, var) if default else c


# the panel's pages: Nations (POTENTIAL_NATIONS, the default) and All Tags (ALL_TAGS), switched by the
# button under the list (the GUI variable anp_page_all, so per player)
PAGES = [("pn", "ANP_PAGE_NATIONS"), ("all", "ANP_PAGE_ALL_TAGS")]
PAGE_ALL = "GetVariableSystem.Exists('anp_page_all')"


def page_visible(t):
    return PAGE_ALL if t == "all" else "Not(%s)" % PAGE_ALL


# ---------------------------------------------------------------- lists built by script
# Written out row by row (a copy of each list per sort order), All Tags (734 nations) made the game
# crash while building the panel. So, like vanilla's Ledger, a page draws one row template from a
# list: script fills a global variable list in the order chosen, and the GUI reads it
# (GetGlobalList). Each sort order is one event (<list>.N) that refills the list, which the
# generator sorts beforehand; the sort buttons run it (a scripted GUI for players, the console for
# observers), and while the list is empty the page shows a button that fills it (name, A to Z).
# Headers cannot go in such a list (each item must be a game object), so the lists have none.
# A row reaches our text and scripted GUIs through its id: its loc keys (anp_pn_<id>,
# anp_console_<id>...) and scripted GUI names (anp_spawn_<id>) are built from it.
#  - All Tags: each item is a country definition (cd:TAG), so the game draws its flag
#    (GetFlag('release')) and map colour. Its id, the bare tag, comes from a customizable
#    localization scoped to the definition (anp_id, one entry per tag; GetTooltipTag gives an
#    internal id, not the tag).
#  - Nations: an entry is not a tag (a tag has several), so each item is a flag naming it
#    (flag:AZB_commune, Scope.GetFlagName), its flag image is ours (gfx/interface/anp_flags/<id>.dds)
#    and its map colour is its tag's, from a global variable per entry (anp_cd_<id> = cd:TAG) that the
#    list's events set.
# ---------------------------------------------------------------- the Nations page's filters
# Hidden rows leave gaps in a fixedgridbox, so a filter rebuilds the list in script instead: each
# filter is a global variable (anp_f_<filter>: 0, or unset, for All, else the number of its value),
# and each sort order's fill (a scripted effect) adds an entry only if it passes them all, each
# entry's values worked out here (anp_f_is in common/scripted_triggers). A filter button sets its
# variable and refills the list in the current order (global variable anp_pn_order, the sort event's
# number): the event anp_pn_filter.N, run by a scripted GUI for players and from the console for
# observers (it moves nothing on the map, so no relay is needed). Availability changes as nations
# are placed, so the placing events refill the list too while it is on. Being global variables,
# filters are shared by every player and kept in the save, as the list's order already was.
# filter -> (label, [(value, icon)]); a value's number is its place in the list, from 1
FILTERS = collections.OrderedDict([
    ("status", ("ANP_F_STATUS", [("recognised", _ICONS + "lens_toolbar_icons/offer_recognition.dds"),
                                 ("unrecognised", _ICONS + "lens_toolbar_icons/ask_for_recognition.dds")])),
    ("rank", ("ANP_F_RANK", [("great", "gfx/interface/flag/power_rank_04.dds"),
                             ("major", "gfx/interface/flag/power_rank_03.dds"),
                             ("minor", "gfx/interface/flag/power_rank_02.dds"),
                             ("insignificant", "gfx/interface/flag/power_rank_01.dds")])),
    ("period", ("ANP_F_PERIOD", [("medieval", _ICONS + "generic_icons/levels1.dds"),
                                 ("early_modern", _ICONS + "generic_icons/levels2.dds"),
                                 ("post_1836", _ICONS + "generic_icons/levels3.dds"),
                                 ("fictional", _ICONS + "generic_icons/cultural_fervor.dds")])),
    ("subject", ("ANP_F_SUBJECT", [("independent", _ICONS + "lens_toolbar_icons/guarantee_independence.dds"),
                                   ("protectorate", _ICONS + "lens_toolbar_icons/protectorate.dds"),
                                   ("puppet", _ICONS + "lens_toolbar_icons/puppet.dds"),
                                   ("colonial", _ICONS + "lens_toolbar_icons/colony.dds"),
                                   ("personal_union", _ICONS + "lens_toolbar_icons/personal_union.dds")])),
    ("avail", ("ANP_F_AVAIL", [("available", _ICONS + "generic_icons/green_checkmark.dds"),
                               ("in_use", _ICONS + "generic_icons/map_list_lock.dds")])),
])
assert [v for v, _ in FILTERS["period"][1]] == PERIODS
for _f, (_l, _vals) in FILTERS.items():
    for _v, _icon in _vals + [("all", FILTER_ALL_ICON)]:
        assert os.path.exists(os.path.join(GAME, _icon)), "filter icon missing after a patch: " + _icon
# vanilla's ranks merged (recognised and unrecognised alike: the Status filter tells them apart)
RANK_GROUP = {"great_power": "great", "major_power": "major", "unrecognized_major_power": "major",
              "minor_power": "minor", "unrecognized_regional_power": "minor",
              "insignificant_power": "insignificant", "unrecognized_power": "insignificant"}
# vanilla's subject types in the Subject filter's groups, by autonomy
SUBJECT_GROUP = {"protectorate": "protectorate", "dominion": "protectorate", "tributary": "protectorate",
                 "puppet": "puppet", "vassal": "puppet", "crown_land": "puppet",
                 "colony": "colonial", "chartered_company": "colonial", "personal_union": "personal_union"}


def filter_values(e):
    """a Nations row's value for each filter but Availability (which script checks as it fills)"""
    v = e["v"]
    assert e["kind"] in ("recognised", "unrecognised"), "%s: kind %s" % (v["id"], e["kind"])
    rank = expected_rank(e)
    assert rank in RANK_GROUP, "%s: rank %s" % (v["id"], rank)
    sub = v.get("subject_type", "protectorate") if v.get("overlord") else None
    assert sub is None or sub in SUBJECT_GROUP, "%s: subject type %s" % (v["id"], sub)
    return dict(status=e["kind"], rank=RANK_GROUP[rank], period=entry_period(v),
                subject=SUBJECT_GROUP[sub] if sub else "independent")


def filter_num(f, value):
    return [x for x, _ in FILTERS[f][1]].index(value) + 1


def filter_value_gui(f):
    """the GUI's view of a filter's number (0 while unset)"""
    return "GetGlobalVariable('anp_f_%s').GetValueWithDefault('(CFixedPoint)0')" % f


def filter_is_gui(f, n):
    return "EqualTo_CFixedPoint(%s, '(CFixedPoint)%d')" % (filter_value_gui(f), n)


def or_all(conds):
    """Or of any number of conditions (Or takes exactly two)"""
    out = conds[0]
    for c in conds[1:]:
        out = "Or(%s, %s)" % (out, c)
    return out


FILTER_EVENTS = []      # (filter, number): the event anp_pn_filter.<its place + 1> sets it
for _f, (_l, _vals) in FILTERS.items():
    for _n in range(len(_vals) + 1):
        FILTER_EVENTS.append((_f, _n))


LISTS = collections.OrderedDict()
LISTS["all"] = dict(list="anp_all_list", show="ANP_ALL_SHOW",
                    rows=[(vid, e) for vid, e in panel_rows.items() if e["tab"] == "all"],
                    item=lambda vid, e: "cd:" + e["tag"], extra=None)
LISTS["pn"] = dict(list="anp_pn_list", show="ANP_PN_SHOW",
                   rows=[(vid, e) for vid, e in panel_rows.items() if e["tab"] == "pn"],
                   item=lambda vid, e: "flag:" + vid,
                   extra=lambda vid, e: "set_global_variable = { name = anp_cd_%s value = cd:%s }" % (vid, e["tag"]))


ORDERS = [(key, d) for key, _, _ in SORTS for d in ("asc", "desc")]


def list_event(key, d):
    """the number of the event that fills a list in an order"""
    return ORDERS.index((key, d)) + 1


write("common/customizable_localization/anp_custom_loc.txt",
      "# Generated by _tools/generate_nations_panel.py: a country definition's bare tag, for the All Tags list\n"
      "anp_id = {\n\ttype = country_definition\n\trandom_valid = no\n%s\n}\n"
      % "\n".join("\ttext = {\n\t\ttrigger = { this = cd:%s }\n\t\tlocalization_key = anp_id_%s\n\t}" % (e["tag"], vid)
                  for vid, e in LISTS["all"]["rows"]))


def list_order(rows, key, d):
    keyf = next(f for k, _, f in SORTS if k == key)
    order = sorted(rows, key=lambda kv: fold(kv[1]["v"]["name"]))
    return sorted(order, key=lambda kv: keyf(kv[1]), reverse=(d == "desc"))


# Each sort order's fill is a scripted effect (<list>_fill_N), run by its event (<list>.N, which also
# keeps the order in anp_<tab>_order) and by <list>_refill, which refills the list in the current
# order (the filters, and the placing events while Availability is on, through the event <list>.99).
# The Nations fill adds an entry only if it passes the filters.
LIST_REFILL_EVENT = 99
list_sguis, list_effects = [], []
for tab, L in LISTS.items():
    evs = ["namespace = %s" % L["list"], ""]
    order_var = "anp_%s_order" % tab
    for key, d in ORDERS:
        n = list_event(key, d)
        lines = ["clear_global_variable_list = %s" % L["list"]]
        if tab == "pn":     # unset filters are All (set, so the checks below never read a missing variable)
            lines += ["if = { limit = { NOT = { has_global_variable = anp_f_%s } } "
                      "set_global_variable = { name = anp_f_%s value = 0 } }" % (f, f) for f in FILTERS]
        if L["extra"]:
            lines += [L["extra"](vid, e) for vid, e in L["rows"]]
        for vid, e in list_order(L["rows"], key, d):
            add = "add_to_global_variable_list = { name = %s target = %s }" % (L["list"], L["item"](vid, e))
            if tab == "pn":
                fv = filter_values(e)
                add = "if = {\n\tlimit = {\n%s\n\t\tanp_f_avail = { TAG = %s }\n\t}\n\t%s\n}" % (
                    "\n".join("\t\tanp_f_is = { F = %s V = %d }" % (f, filter_num(f, fv[f])) for f in fv),
                    e["tag"], add)
            elif "_1836" not in e["lands"]:     # held no land in 1836: hidden while Territory is 1836
                add = "if = {\n\tlimit = { NOT = { %s } }\n\t%s\n}" % (opt_is("territory", 1), add)
            lines += add.split("\n")
        list_effects.append("# sorted by %s, %s\n%s_fill_%d = {\n%s\n}\n"
                            % (key, d, L["list"], n, "\n".join("\t" + x for x in lines)))
        evs.append("# sorted by %s, %s\n%s.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                   "\t\tset_global_variable = { name = %s value = %d }\n\t\t%s_fill_%d = yes\n\t}\n}\n"
                   % (key, d, L["list"], n, order_var, n, L["list"], n))
        list_sguis.append("%s_%s_%s = {\n\tscope = country\n\teffect = {\n\t\ttrigger_event = { id = %s.%d }\n\t}\n}\n"
                          % (L["list"], key, d, L["list"], n))
    refill = ["if = {\n\tlimit = {\n\t\tNOT = { has_global_variable = %s }\n\t}\n\tset_global_variable = { name = %s value = 1 }\n}"
              % (order_var, order_var)]
    for key, d in ORDERS:
        n = list_event(key, d)
        refill.append("%s = {\n\tlimit = {\n\t\tglobal_var:%s = %d\n\t}\n\t%s_fill_%d = yes\n}"
                      % ("if" if n == 1 else "else_if", order_var, n, L["list"], n))
    list_effects.append("# refill in the current order\n%s_refill = {\n%s\n}\n"
                        % (L["list"], "\n".join("\t" + x for r in refill for x in r.split("\n"))))
    if L["list"] == "anp_pn_list":  # only placing a nation refills, and only the Nations list (Availability)
        evs.append("# refill in the current order\n%s.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                   "\t\t%s_refill = yes\n\t}\n}\n" % (L["list"], LIST_REFILL_EVENT, L["list"]))
    write("events/%s_events.txt" % L["list"], "\n".join(evs))
# the filters: their events and scripted GUIs, and the triggers the Nations fill uses
_fev = ["namespace = anp_pn_filter", ""]
for _i, (_f, _n) in enumerate(FILTER_EVENTS, 1):
    _fev.append("# %s: %s\nanp_pn_filter.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                "\t\tset_global_variable = { name = anp_f_%s value = %d }\n\t\tanp_pn_list_refill = yes\n\t}\n}\n"
                % (_f, FILTERS[_f][1][_n - 1][0] if _n else "all", _i, _f, _n))
    list_sguis.append("anp_pn_filter_%s_%d = {\n\tscope = country\n\teffect = {\n\t\ttrigger_event = { id = anp_pn_filter.%d }\n\t}\n}\n"
                      % (_f, _n, _i))
write("events/anp_pn_filter_events.txt", "\n".join(_fev))
# the All Tags page's options: anp_option.N sets one (Territory also refills the All Tags list, as
# 1836 hides the tags that held no land then)
OPTION_EVENTS = [(o, n) for o, (_l, _vals) in OPTIONS.items() for n in range(len(_vals))]
_oev = ["namespace = anp_option", ""]
for _i, (_o, _n) in enumerate(OPTION_EVENTS, 1):
    _oev.append("# %s: %s\nanp_option.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                "\t\tset_global_variable = { name = anp_o_%s value = %d }\n%s\t}\n}\n"
                % (_o, OPTIONS[_o][1][_n][0], _i, _o, _n,
                   "\t\tanp_all_list_refill = yes\n" if _o == "territory" else ""))
    list_sguis.append("anp_option_%s_%d = {\n\tscope = country\n\teffect = {\n\t\ttrigger_event = { id = anp_option.%d }\n\t}\n}\n"
                      % (_o, _n, _i))
write("events/anp_option_events.txt", "\n".join(_oev))
write("common/scripted_guis/zz_anp_list_sguis.txt",
      "# Generated by _tools/generate_nations_panel.py: refill a page's list in a sort order, and set the "
      "Nations page's filters (players; observers run the events from the console)\n" + "\n".join(list_sguis))
write("common/scripted_effects/anp_list_effects.txt",
      "# Generated by _tools/generate_nations_panel.py: fill each page's list in each sort order\n"
      + "\n".join(list_effects))
write("common/scripted_triggers/anp_filter_triggers.txt",
      """# Generated by _tools/generate_nations_panel.py: the Nations page's filters (global variables
# anp_f_<filter>: unset or 0 for All, else the number of the value shown)
# F: the filter, V: the entry's value for it
anp_f_is = {
	OR = {
		NOT = { has_global_variable = anp_f_$F$ }
		global_var:anp_f_$F$ = 0
		global_var:anp_f_$F$ = $V$
	}
}

# the All Tags page's options (global variables anp_o_<option>: unset or 0 for Original, else the
# number of the value shown): O on value V
anp_o_is = {
	has_global_variable = anp_o_$O$
	global_var:anp_o_$O$ = $V$
}

# O on anything but Original
anp_o_set = {
	has_global_variable = anp_o_$O$
	NOT = { global_var:anp_o_$O$ = 0 }
}

# Availability: 1 while the tag is not in use, 2 while it is
anp_f_avail = {
	OR = {
		NOT = { has_global_variable = anp_f_avail }
		global_var:anp_f_avail = 0
		AND = {
			global_var:anp_f_avail = 1
			NOT = { exists = c:$TAG$ }
		}
		AND = {
			global_var:anp_f_avail = 2
			exists = c:$TAG$
		}
	}
}
""")


def list_fill(tab, key, d, observer):
    """onclick lines that show a page's list in that order"""
    L, n = LISTS[tab], list_event(key, d)
    run = ("ExecuteConsoleCommands('event %s.%d')" % (L["list"], n) if observer else
           "GetScriptedGui('%s_%s_%s').Execute( GuiScope.SetRoot( %s.MakeScope ).End )" % (L["list"], key, d, ROOT))
    lines = ['onclick = "[GetVariableSystem.Set( \'anp_%s_sort\', \'%s_%s\' )]"' % (tab, key, d)]
    if observer:        # the console, only while paused (see OBSERVER_PAUSED)
        lines.insert(0, 'enabled = "[IsGamePaused]"')
    return "\n\t\t\t\t\t\t\t".join(lines + ['onclick = "[%s]"' % run])


def id_loc(idx, sfx=""):
    """our text for the row's id: anp_pn_<id><sfx>"""
    return "[Localize(Concatenate3('anp_pn_', %s, '%s'))]" % (idx, sfx) if sfx else \
        "[Localize(Concatenate('anp_pn_', %s))]" % idx


def list_row_types(name, idx, datacontext, flag, color, lands, body):
    """<name>_row and <name>_tooltip: the shared row and tooltip with every slot filled through the id"""
    sg = lambda kind, fn: ("GetScriptedGui(Concatenate('anp_%s_', %s)).%s( GuiScope.SetRoot( %s.MakeScope ).End )"
                           % (kind, idx, fn, ROOT))
    console = lambda key: 'onclick = "[ExecuteConsoleCommands(Localize(Concatenate(\'%s_\', %s)))]"' % (key, idx)
    row = [("anp_flag", flag), ("anp_name", 'text = "%s"' % id_loc(idx)), ("anp_lands", lands),
           ("anp_valid", 'enabled = "[%s]"' % sg("spawn", "IsValid")),
           ("anp_execute", 'onclick = "[%s]"' % sg("spawn", "Execute")),
           ("anp_console", console("anp_console")),
           ("anp_ovalid", 'enabled = "[%s]"' % sg("override", "IsValid")),
           ("anp_oexecute", 'onclick = "[%s]"' % sg("override", "Execute")),
           ("anp_oconsole", console("anp_oconsole")),
           ("anp_shown", 'visible = "[%s]"' % sg("spawn", "IsShown")),
           ("anp_taken", 'visible = "[Not(%s)]"' % sg("spawn", "IsShown")),
           ("anp_tooltip", "tooltipwidget = { %s_tooltip = {} }" % name)]
    tt = [("anp_name", 'text = "%s"' % id_loc(idx)), ("anp_tag", 'text = "%s"' % id_loc(idx, "_tag")),
          ("anp_color", color), ("anp_flag", flag), ("anp_body", body)]
    ob = lambda bl: "\n".join('\t\tblockoverride "%s" {\n\t\t\t%s\n\t\t}' % kv for kv in bl)
    return "\ttype %s_row = anp_row {\n%s%s\n\t}\n\n\ttype %s_tooltip = anp_tooltip {\n%s\n\t}\n" % (
        name, datacontext, ob(row), name, ob(tt))


def option_value_gui(o):
    """the GUI's view of an All Tags option's number (0 while unset)"""
    return "GetGlobalVariable('anp_o_%s').GetValueWithDefault('(CFixedPoint)0')" % o


def option_is_gui(o, n):
    return "EqualTo_CFixedPoint(%s, '(CFixedPoint)%d')" % (option_value_gui(o), n)


def territory_loc(idx, key):
    """an All Tags row's text for the land its Territory option picks: anp_pn_<id><key><land>"""
    sel = "'%s'" % key
    for n in range(len(TERRITORIES) - 1, 0, -1):
        sel = "Select_CString(%s, '%s%s', %s)" % (option_is_gui("territory", n), key, TERRITORIES[n], sel)
    return "[Localize(Concatenate3('anp_pn_', %s, %s))]" % (idx, sel)


ALL_ID = "CountryDefinition.GetCustom('anp_id')"
ALL_FLAG = ('texture = "[CountryDefinition.GetFlag(\'release\').GetMediumFlagTexture]"\n'
            '\t\t\tframe = "[CountryDefinition.GetFlag(\'release\').GetMediumFlagFrame]"\n'
            '\t\t\tframesize = "[GetMediumFlagFrameSize]"')
gui_types.append("\t# All Tags: a row of the list (its item a Scope holding a country definition)\n" + list_row_types(
    "anp_all", ALL_ID, '\t\tdatacontext = "[Scope.GetCountryDefinition]"\n', ALL_FLAG,
    'color = "[CountryDefinition.GetColor]"',
    'anp_row_sub = { text = "%s" }\n\t\t\tanp_row_count = { text = "%s" }' % (territory_loc(ALL_ID, "_sub"),
                                                                            territory_loc(ALL_ID, "_states")),
    'anp_tt_text = { text = "%s" }' % territory_loc(ALL_ID, "_tt")))
PN_ID = "Scope.GetFlagName"
# its flag: a row built from a list cannot name its own texture (a path built with Concatenate
# draws nothing), so _tools/render_flags.py also draws every flag onto one sheet, and the row
# shows its frame, found by comparing its id with each in turn (frames count from 1)
# ("game" after an id: no coat of arms, so over its sheet frame the row draws the flag the game
# makes up for its tag, as All Tags rows do, through the tag's definition in anp_cd_<id>)
atlas = [l.split() for l in open(os.path.join(MOD, "_tools", "anp_flags_atlas.txt"), encoding="utf-8")
         if l.strip() and not l.startswith("#")]
atlas_ids = [a[0] for a in atlas]
game_flag_ids = [a[0] for a in atlas if a[1:] == ["game"]]
assert sorted(atlas_ids) == sorted(vid for vid, _ in LISTS["pn"]["rows"]), \
    "the flag sheet is out of date: rerun _tools/render_flags.py"
frame = "'(int32)1'"
for n, fid in reversed(list(enumerate(atlas_ids, 1))):
    frame = "Select_int32(EqualTo_string(%s, '%s'), '(int32)%d', %s)" % (PN_ID, fid, n, frame)
PN_FLAG = ('texture = "gfx/interface/anp_flags/anp_flags_atlas.dds"\n\t\t\tframesize = { 144 96 }\n'
           '\t\t\tframe = "[%s]"\n\t\t\tusing = flag_overlay' % frame)
if game_flag_ids:
    cond = "EqualTo_string(%s, '%s')" % (PN_ID, game_flag_ids[0])
    for fid in game_flag_ids[1:]:       # Or takes two arguments
        cond = "Or(%s, EqualTo_string(%s, '%s'))" % (cond, PN_ID, fid)
    game_flag = "GetGlobalVariable(Concatenate('anp_cd_', %s)).GetCountryDefinition.GetFlag('release')" % PN_ID
    PN_FLAG += ('\n\t\t\ticon = {\n\t\t\t\tsize = { 100%% 100%% }\n\t\t\t\tvisible = "[%s]"\n'
                '\t\t\t\ttexture = "[%s.GetMediumFlagTexture]"\n\t\t\t\tframe = "[%s.GetMediumFlagFrame]"\n'
                '\t\t\t\tframesize = "[GetMediumFlagFrameSize]"\n\t\t\t\talwaystransparent = yes\n\t\t\t}'
                % (cond, game_flag, game_flag))
gui_types.append("\t# Nations: a row of the list (its item a flag naming the entry; always its whole land)\n" + list_row_types(
    "anp_pn", PN_ID, "",
    PN_FLAG,
    'color = "[GetGlobalVariable(Concatenate(\'anp_cd_\', %s)).GetCountryDefinition.GetColor]"' % PN_ID,
    'anp_row_sub_weak = { text = "%s" }\n\t\t\tanp_row_count = { text = "%s" }' % (id_loc(PN_ID, "_sub"),
                                                                                 id_loc(PN_ID, "_states")),
    'anp_tt_text = { text = "%s" }\n'
    '\t\t\tanp_tt_story = {\n\t\t\t\tblockoverride "anp_theme" { text = "%s" }\n'
    '\t\t\t\tblockoverride "anp_sub" { text = "%s" }\n'
    '\t\t\t\tblockoverride "anp_desc" { text = "%s" }\n\t\t\t}' % (id_loc(PN_ID, "_tt"), id_loc(PN_ID, "_theme"),
                                                                   id_loc(PN_ID, "_sub"), id_loc(PN_ID, "_desc"))))
LIST_LOC = [' ANP_ALL_SHOW: "Load all tags"', ' ANP_PN_SHOW: "Load nations"']

PLAYER, OBSERVER = "Not(GetMetaPlayer.IsObserver)", "GetMetaPlayer.IsObserver"
# OBSERVER_PAUSED: an observer's buttons run the console, which crashed the game when used while it
# ran (placing Trucial States unpaused: "Random is blocked by thread", the console racing the game's
# own update, found in game), so they work only while the game is paused (IsGamePaused) and say so
def obs_tt(key):
    """an observer's button's tooltip: its own while paused, else ANP_PAUSE_TT"""
    return "[Localize(Select_CString(IsGamePaused, '%s', 'ANP_PAUSE_TT'))]" % key


def sort_header(tab):
    """The page's sort columns, like the Buildings panel's (four sort buttons across the panel); the
    one shown has vanilla's selection ring, and clicking it again reverses it. Each refills the list in
    its order (a scripted GUI for players, the console for observers)."""
    var, cells = "anp_%s_sort" % tab, []
    btn = ('\t\t\t\t\tsort_button = {\n\t\t\t\t\t\tsize = { 100%% 100%% }\n\t\t\t\t\t\ttext = "%s"\n'
           '\t\t\t\t\t\ttooltip = "%s"\n\t\t\t\t\t\talign = nobaseline\n'
           '\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t%s\n'
           '\t\t\t\t\t\tblockoverride "selected_visibility" {\n\t\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t}\n\t\t\t\t\t}')
    for key, label, keyf in SORTS:
        on_asc = sort_var_is(var, "%s_asc" % key, key == "name")
        sel = "Or(%s, GetVariableSystem.HasValue('%s', '%s_desc'))" % (on_asc, var, key)
        b = []
        for obs, who in ((False, PLAYER), (True, OBSERVER)):
            tt = obs_tt(label + "_TT") if obs else label + "_TT"
            b.append(btn % (label, tt, "And(%s, %s)" % (on_asc, who), list_fill(tab, key, "desc", obs), sel))
            b.append(btn % (label, tt, "And(Not(%s), %s)" % (on_asc, who), list_fill(tab, key, "asc", obs), sel))
        cells.append("\t\t\t\twidget = {\n\t\t\t\t\tsize = { %d 30 }\n%s\n\t\t\t\t}" % (SORT_W, "\n".join(b)))
    return """			flowcontainer = {
				visible = "[%s]"
				margin_bottom = 5
%s
			}""" % (page_visible(tab), "\n".join(cells))


SORT_W = 135      # vanilla's: four across the panel (540)


def search_bar(tab):
    """Drawn like vanilla's search bar (search_bar in shared/search_bar.gui) but ours: vanilla's needs
    a panel's own SearchBar from the game code. It does nothing yet (see PLAN_panel_redesign.md)."""
    return """				widget = {
					size = { 360 40 }
					parentanchor = hcenter
					visible = "[%s]"
					tooltip = "ANP_SEARCH_SOON"
					hbox = {
						size = { 100%% 40 }
						margin = { 8 0 }
						icon = {
							size = { 40 40 }
							texture = "gfx/interface/buttons/button_icons/search.dds"
							alpha = 0.6
						}
						editbox = {
							layoutpolicy_horizontal = expanding
							size = { 0 32 }
							margin = { 12 0 }
							align = nobaseline
							alwaystransparent = yes
							focuspolicy = none
							background = {
								using = text_edit_bg
							}
							text_single = {
								size = { 100%% 100%% }
								margin = { 12 0 }
								parentanchor = vcenter
								autoresize = no
								alpha = 0.8
								alwaystransparent = yes
								align = nobaseline
								text = "ANP_SEARCH"
							}
						}
					}
				}""" % page_visible(tab)


def checkbox(var, label):
    """a checkbox with its label, on a line of the Filters or Options section"""
    return """					widget = {
						size = { 540 38 }
						button_checkbox_label = {
							position = { 12 0 }
							parentanchor = vcenter
							tooltip = "%(l)s_TT"
							onclick = "[GetVariableSystem.Toggle( '%(v)s' )]"
							blockoverride "checkbox" {
								checked = "[GetVariableSystem.Exists( '%(v)s' )]"
							}
							blockoverride "text" {
								text = "%(l)s"
							}
						}
					}""" % dict(v=var, l=label)


def filter_line(f):
    """A filter's line on the Nations page: All, then each value; each button sets the filter and
    refills the list."""
    label, vals = FILTERS[f]
    return icon_line(label, filter_is_gui(f, 0), [
        (icon, "ANP_F_%s_%s_TT" % (f.upper(), value.upper()), "anp_pn_filter_%s_%d" % (f, n),
         "event anp_pn_filter.%d" % (FILTER_EVENTS.index((f, n)) + 1), filter_is_gui(f, n))
        for n, (value, icon) in enumerate([("all", FILTER_ALL_ICON)] + vals)])


def option_line(o):
    """An option's line on the All Tags page: Original, then each value; each button sets the option,
    which the placing events read when they run."""
    label, vals = OPTIONS[o]
    return icon_line(label, option_is_gui(o, 0), [
        (icon, "ANP_O_%s_%s_TT" % (o.upper(), value.upper()), "anp_option_%s_%d" % (o, n),
         "event anp_option.%d" % (OPTION_EVENTS.index((o, n)) + 1), option_is_gui(o, n))
        for n, (value, icon) in enumerate(vals)])


def icon_line(label, off, items):
    """vanilla's building_browser_filter_line: its label, lit while the line is off its first value (off),
    then a round icon button per item (icon, tooltip, scripted GUI, console command, selected), the one
    chosen ringed; players run its scripted GUI, observers its console command"""
    buttons = []
    for icon, tt, sgname, command, selected in items:
        b = []
        for obs, who in ((False, PLAYER), (True, OBSERVER)):
            run = ("ExecuteConsoleCommands('%s')" % command if obs else
                   "GetScriptedGui('%s').Execute( GuiScope.SetRoot( %s.MakeScope ).End )" % (sgname, ROOT))
            ttx = obs_tt(tt) if obs else tt
            b.append("""								building_browser_filter_line_button = {
									size = { 100%% 100%% }
									visible = "[%s]"
									%s
									blockoverride "line_button_onclick" {
										onclick = "[%s]"
									}
									blockoverride "line_button_icon_texture" {
										texture = "%s"
									}
									blockoverride "line_button_tooltip" {
										tooltip = "%s"
									}
									blockoverride "line_button_selected" {
										visible = "[%s]"
									}
								}""" % (who, 'enabled = "[IsGamePaused]"' if obs else "", run, icon, ttx, selected))
        buttons.append("""							widget = {
								layoutpolicy_horizontal = expanding
								layoutpolicy_vertical = expanding
%s
							}""" % "\n".join(b))
    return """					building_browser_filter_line = {
						blockoverride "line_size" {
							size = { 540 38 }
						}
						blockoverride "filter_line_label" {
							text = "%s"
						}
						blockoverride "filter_line_active_visible" {
							visible = "[Not(%s)]"
						}
						blockoverride "filter_line_buttons" {
%s
						}
					}""" % (label, off, "\n".join(buttons))


# any Nations filter on (the section header then says so)
FILTERS_ON = or_all(["Not(%s)" % filter_is_gui(f, 0) for f in FILTERS])
# any All Tags option off Original
OPTIONS_ON = or_all(["Not(%s)" % option_is_gui(o, 0) for o in OPTIONS])


def filter_section(tab):
    """Under the search bar, like the Buildings panel: a header that opens and closes the section (open
    by default) with a summary on its right, then its lines. The Nations page's Filters hide rows; the
    All Tags page's Options change how a nation is placed (or overwritten). Then the Overwrite tag
    checkbox."""
    closed = "GetVariableSystem.Exists( 'anp_%s_closed' )" % tab
    label, summary = {"pn": ("ANP_FILTERS", "[Localize(Select_CString(%s, 'ANP_FILTERS_ON', 'ANP_FILTERS_NONE'))]"
                             % FILTERS_ON),
                      "all": ("ANP_OPTIONS", "[Localize(Select_CString(%s, 'ANP_OPTIONS_ON', 'ANP_OPTIONS_DEFAULT'))]"
                              % OPTIONS_ON)}[tab]
    lines = [filter_line(f) for f in FILTERS] if tab == "pn" else [option_line(o) for o in OPTIONS]
    lines.append(checkbox("anp_override", "ANP_OVERRIDE_MODE"))
    return """				section_header_button = {
					visible = "[%(page)s]"
					blockoverride "arrow_position" {
						position = { 10 0 }
						parentanchor = left|vcenter
					}
					blockoverride "left_text" {
						text = "%(label)s"
						fontsize_min = 12
						elide = right
					}
					blockoverride "right_text" {
						section_header_right_text = {
							text = "%(summary)s"
						}
					}
					blockoverride "onclick" {
						onclick = "[GetVariableSystem.Toggle( 'anp_%(tab)s_closed' )]"
					}
					blockoverride "onclick_showmore" {
						visible = "[%(closed)s]"
					}
					blockoverride "onclick_showless" {
						visible = "[Not(%(closed)s)]"
					}
				}
				flowcontainer = {
					visible = "[And(%(page)s, Not(%(closed)s))]"
					parentanchor = hcenter
					margin_bottom = 4
					margin_top = 5
					direction = vertical
					minimumsize = { 554 -1 }
%(lines)s
				}""" % dict(page=page_visible(tab), label=label, summary=summary, tab=tab, closed=closed,
                         lines="\n".join(lines))


def page_list(tab):
    """A page's rows: its script-built list (shown while a country is played or observed)"""
    return """				fixedgridbox = {
					visible = "[And(%s, %s)]"
					datamodel = "[GetGlobalList('%s')]"
					datamodel_reuse_widgets = yes
					addcolumn = %d
					addrow = 58
					item = {
						%s_row = {}
					}
				}""" % (page_visible(tab), HAS_ROOT, LISTS[tab]["list"], ROW_W, "anp_" + tab)


def list_load(tab):
    """While a page's list is empty: a button in the middle of the panel that fills it (name, A to Z)"""
    buttons = []
    for obs, who in ((False, PLAYER), (True, OBSERVER)):
        buttons.append("""				button_standard = {
					size = { 100%% 100%% }
					visible = "[%s]"
					%s
					textbox = {
						size = { 100%% 100%% }
						align = center|nobaseline
						alwaystransparent = yes
						text = "%s"
					}
				}""" % (who, list_fill(tab, "name", "asc", obs), LISTS[tab]["show"]))
    empty = "And(And(%s, %s), IsDataModelEmpty(GetGlobalList('%s')))" % (page_visible(tab), HAS_ROOT, LISTS[tab]["list"])
    never = ("EqualTo_CFixedPoint(GetGlobalVariable('anp_%s_order').GetValueWithDefault('(CFixedPoint)0'), "
             "'(CFixedPoint)0')" % tab)
    out = """			widget = {
				size = { 240 40 }
				parentanchor = center
				visible = "[%s]"
%s
			}""" % ("And(%s, %s)" % (empty, never) if tab == "pn" else empty, "\n".join(buttons))
    if tab == "pn":     # filled before, so empty because no entry passes the filters
        out += """
			textbox = {
				size = { 400 60 }
				parentanchor = center
				align = center|nobaseline
				multiline = yes
				visible = "[And(%s, Not(%s))]"
				text = "ANP_PN_NONE_MATCH"
			}""" % (empty, never)
    return out


# Shown while its variable is set and no vanilla side panel or Ledger is open; when one opens, ours
# hides and its _hide state clears the variable, so it stays closed, as vanilla panels replace each other.
PANEL_SHOWN = ("And(GetVariableSystem.Exists('anp_spawn_panel'), "
               "Not(Or(InformationPanelBar.IsAnyPanelOpen, MapListPanelManager.IsVisible)))")
write("gui/anp_spawn_panel.gui", """# Generated by _tools/generate_nations_panel.py: the spawn panel opened by the button under the
# Ledger, a vanilla side panel (default_block_window) placed in ingame_hud.gui's panel row, laid out
# like the Buildings side panel (compact_building_browser_panel): search bar, a Filters or Options
# section, sort columns, the list, and a button under it that switches between its two pages.
types anp_spawn_panel_types {
%(types)s

	type anp_spawn_panel = default_block_window {
		name = "anp_spawn_panel"
		visible = "[%(shown)s]"

		blockoverride "animation_state_block" {
			state = {
				name = _show
				start_sound = {
					soundeffect = "event:/SFX/UI/SideBar/diplomacy"
				}
			}
			state = {
				name = _hide
				on_start = "[GetVariableSystem.Clear( 'anp_spawn_panel' )]"
				start_sound = {
					soundeffect = "event:/SFX/UI/SideBar/diplomacy_stop"
				}
			}
		}

		blockoverride "window_header_name" {
			text = "[Localize(Select_CString(%(all)s, 'ANP_PAGE_ALL_TAGS', 'ANP_SPAWN_PANEL_TITLE'))]"
		}
		# the back arrow: on the All Tags page, back to Nations; else as vanilla's, the previous panel
		blockoverride "entire_back_button" {
			back_button_large = {
				position = { 8 30 }
				visible = "[%(all)s]"
				onclick = "[GetVariableSystem.Clear( 'anp_page_all' )]"
				tooltip = "ANP_BACK_TO_NATIONS"
				input_action = "back"
			}
			back_button_large = {
				position = { 8 30 }
				visible = "[Not(%(all)s)]"
				onclick = "[GetVariableSystem.Clear( 'anp_spawn_panel' )]"
				onclick = "[InformationPanelBar.OpenPreviousPanel]"
				input_action = "back"
			}
		}
		blockoverride "header_close_button" {
			onclick = "[GetVariableSystem.Clear( 'anp_spawn_panel' )]"
		}

		blockoverride "fixed_top" {
			flowcontainer = {
				direction = vertical
				ignoreinvisible = yes
				margin_bottom = 8
				background = {
					using = dropdown_background
					margin = { 0 -2 }
				}
%(search)s
%(sections)s
			}
%(heads)s
			# a border above the list, as vanilla's panels draw it (the character panel's divider)
			divider_clean = {
				size = { 554 4 }
			}
		}

		# a border under the list, then the button that switches pages (the Buildings panel's Building
		# Registry button)
		blockoverride "fixed_bottom" {
			flowcontainer = {
				direction = vertical
				spacing = 5
				divider_clean = {
					size = { 554 4 }
				}
				background = {
					using = dark_area
				}
				button = {
					parentanchor = hcenter
					using = default_button_primary_big
					align = hcenter|nobaseline
					size = { 540 50 }
					using = fontsize_large
					text = "[Localize(Select_CString(%(all)s, 'ANP_VIEW_NATIONS', 'ANP_VIEW_ALL_TAGS'))]"
					onclick = "[GetVariableSystem.Toggle( 'anp_page_all' )]"
				}
			}
		}

		# vanilla's scroll area asks for its content's height, which with many rows is taller than the
		# screen; this one asks for none and takes the height left under the header, scrolling the rest
		blockoverride "entire_scrollarea" {
			# the scroll area, and over its middle the button that fills an empty list (list_load)
			widget = {
				size = { 554 0 }
				layoutpolicy_vertical = expanding
				layoutpolicy_horizontal = preferred
				scrollarea = {
					name = "default_block_window_scrollarea"
					size = { 100%% 100%% }
					scrollbarpolicy_horizontal = always_off
					scrollbar_vertical = {
						using = vertical_scrollbar
					}
					scrollwidget = {
						container = {
							name = "content_container"
							parentanchor = hcenter
							state = {
								name = show
								duration = 0.2
								alpha = 1
								using = Animation_Curve_Default
							}
							state = {
								name = hide
								duration = 0
								alpha = 0
							}
							flowcontainer = {
								direction = vertical
								ignoreinvisible = yes
								margin_top = 4
%(lists)s
								textbox = {
									visible = "[Not(%(root)s)]"
									size = { 500 60 }
									align = hcenter|nobaseline
									multiline = yes
									text = "ANP_NO_COUNTRY"
								}
							}
						}
					}
				}
%(loads)s
			}
		}
	}
}
""" % dict(types="\n".join(gui_types), shown=PANEL_SHOWN, all=PAGE_ALL,
           search="\n".join(search_bar(t) for t, _ in PAGES),
           sections="\n".join(filter_section(t) for t, _ in PAGES),
           heads="\n".join(sort_header(t) for t, _ in PAGES),
           lists="\n".join(page_list(t) for t, _ in PAGES),
           loads="\n".join(list_load(t) for t in LISTS), root=HAS_ROOT))

# the panel's place in the HUD: vanilla's ingame_hud.gui with it added after the Ledger panels
hud = read(os.path.join(GAME, "gui", "ingame_hud.gui"))
anchor_hud = "\t\t\t\tusing = map_list_panels\n"
assert hud.count(anchor_hud) == 1, "ingame_hud.gui changed: update the spawn panel injection"
write("gui/ingame_hud.gui", hud.replace(anchor_hud, anchor_hud + "\t\t\t\tanp_spawn_panel = {}\n"))

# the button under the Ledger: vanilla's sidebar file with one button added after the Ledger's
bar = read(os.path.join(GAME, "gui", "information_panel_bar.gui"))
anchor_pos = "@maplist_position = 580"
anchor_btn = '\t\t\t\t\ttooltip = "MAP_LIST_TOOLTIP"\n\t\t\t\t\tinput_action = map_list\n\t\t\t\t}\n'
assert bar.count(anchor_pos) == 1 and bar.count(anchor_btn) == 1, \
    "information_panel_bar.gui changed: update the spawn panel button injection"
bar = bar.replace(anchor_pos, anchor_pos + "\n@anp_spawn_panel_position = 620")
# the gold ring behind our button: the buttons' rings are in the sidebar's background art, whose last
# piece (sidebar_skin_bg_5, 128 high) ends with the Ledger's ring (its rows 64-104) and a short tail.
# One more ring (sidebar_skin_bg_4 is exactly one, 40 high) goes 40 under the Ledger's, at
# 171 + 50 + 50 + 230 + 40 + 104 = 645 in the background's stack, less 4 to centre it on the button (the
# user's eye, in game), then bg_5's tail (its texture rows 208-223: frame 14 of 16, 8 high each) under it
anchor_bg = ('\t\t\t\t\ttexture = "gfx/interface/main_hud/sidebar_skin_bg_5.dds"\n\t\t\t\t\tsize = { 50 128 }\n\n'
             '\t\t\t\t\tusing = hud_shiny_effect\n\t\t\t\t}\n\t\t\t}\n')
assert bar.count(anchor_bg) == 1, "information_panel_bar.gui changed: update the spawn panel ring injection"
bar = bar.replace(anchor_bg, anchor_bg + """
			### ADD NATIONS PANEL: its button's ring, and the background's tail moved under it
			icon = {
				position = { 0 641 }
				size = { 50 40 }
				texture = "gfx/interface/main_hud/sidebar_skin_bg_4.dds"
				using = hud_shiny_effect
			}
			icon = {
				position = { 0 681 }
				size = { 50 8 }
				texture = "gfx/interface/main_hud/sidebar_skin_bg_5.dds"
				framesize = { 100 16 }
				frame = 14
				using = hud_shiny_effect
			}
""")
bar = bar.replace(anchor_btn, anchor_btn + """
				### ADD NATIONS PANEL
				sidebar_label_button_small = {
					position = { -100 @anp_spawn_panel_position }
					blockoverride "onclick" {
						onclick = "[GetVariableSystem.Toggle( 'anp_spawn_panel' )]"
						onclick = "[InformationPanelBar.ClosePanel]"
						onclick = "[MapListPanelManager.CloseCurrentPanel]"
					}
				}

				sidebar_label_text_small = {
					position = { -100 @anp_spawn_panel_position }
					text = "ANP_SPAWN_PANEL_LABEL"
				}

				widget = {
					position = { 0 @anp_spawn_panel_position }
					using = clickthrough_blocker
					using = sidebar_button_size_small
					using = selected_sidepanel_animation_small
					blockoverride "selected_visibility" {
						visible = "[GetVariableSystem.Exists( 'anp_spawn_panel' )]"
					}
					sidepanel_button_small = {
						blockoverride "icon" {
							texture = "gfx/interface/main_hud/outliner_btn.dds"
						}
						blockoverride "button_selected" {
							visible = "[GetVariableSystem.Exists( 'anp_spawn_panel' )]"
						}
						onclick = "[GetVariableSystem.Toggle( 'anp_spawn_panel' )]"
						onclick = "[InformationPanelBar.ClosePanel]"
						onclick = "[MapListPanelManager.CloseCurrentPanel]"
					}
				}

				sidebar_tooltip_area_small = {
					position = { 0 @anp_spawn_panel_position }
					tooltip = "ANP_SPAWN_PANEL_TOOLTIP"
				}
""")
write("gui/information_panel_bar.gui", bar)

panel_loc = ["l_english:",
             ' ANP_SPAWN_PANEL_LABEL: "Nations"',
             ' ANP_SPAWN_PANEL_TOOLTIP: "Open the panel to place nations on the map"',
             ' ANP_SPAWN_PANEL_TITLE: "Place Nations"',
             ' ANP_PAGE_ALL_TAGS: "All Tags"',
             ' ANP_VIEW_ALL_TAGS: "View all tags"',
             ' ANP_VIEW_NATIONS: "View nations"',
             ' ANP_BACK_TO_NATIONS: "Back to the nations"',
             ' ANP_SEARCH: "Search..."',
             ' ANP_SEARCH_SOON: "Search is not working yet."',
             ' ANP_FILTERS: "Filters"',
             ' ANP_FILTERS_NONE: "All Nations"',
             ' ANP_FILTERS_ON: "Filtered"',
             ' ANP_PN_NONE_MATCH: "No nations match these filters."',
             ' ANP_F_STATUS: "Status"',
             ' ANP_F_STATUS_ALL_TT: "All nations, recognised or not"',
             ' ANP_F_STATUS_RECOGNISED_TT: "#b Recognised#!\\nOnly nations placed as recognised countries."',
             ' ANP_F_STATUS_UNRECOGNISED_TT: "#b Unrecognised#!\\nOnly nations placed as unrecognised countries."',
             ' ANP_F_RANK: "Rank"',
             ' ANP_F_RANK_ALL_TT: "All ranks"',
             ' ANP_F_RANK_GREAT_TT: "#b Great Power#!\\nOnly nations that would rank as a Great Power. Ranks are estimated from the 1836 population of its land."',
             ' ANP_F_RANK_MAJOR_TT: "#b Major Power#!\\nOnly nations that would rank as a Major Power or, unrecognised, an Unrecognized Major Power. Ranks are estimated from the 1836 population of its land."',
             ' ANP_F_RANK_MINOR_TT: "#b Minor Power#!\\nOnly nations that would rank as a Minor Power or, unrecognised, an Unrecognized Regional Power. Ranks are estimated from the 1836 population of its land."',
             ' ANP_F_RANK_INSIGNIFICANT_TT: "#b Insignificant Power#!\\nOnly nations that would rank as an Insignificant Power or, unrecognised, an Unrecognized Power. Ranks are estimated from the 1836 population of its land."',
             ' ANP_F_PERIOD: "Period"',
             ' ANP_F_PERIOD_ALL_TT: "All periods"',
             ' ANP_F_PERIOD_MEDIEVAL_TT: "#b Ancient and Medieval#!\\nOnly nations from before about 1650: antiquity, the Middle Ages and the first age of exploration."',
             ' ANP_F_PERIOD_EARLY_MODERN_TT: "#b Early Modern#!\\nOnly nations from about 1650 to the 1836 start: the age of the Enlightenment, Revolution and Napoleon."',
             ' ANP_F_PERIOD_POST_1836_TT: "#b After 1836#!\\nOnly nations from the 1836 start onwards."',
             ' ANP_F_PERIOD_FICTIONAL_TT: "#b Fictional#!\\nOnly fantasy nations: ones that never existed in this form."',
             ' ANP_F_SUBJECT: "Subject"',
             ' ANP_F_SUBJECT_ALL_TT: "All nations, independent or subjects"',
             ' ANP_F_SUBJECT_INDEPENDENT_TT: "#b Independent#!\\nOnly nations placed without an overlord."',
             ' ANP_F_SUBJECT_PROTECTORATE_TT: "#b Protectorate#!\\nOnly nations placed as a subject with high autonomy: a protectorate, dominion or tributary."',
             ' ANP_F_SUBJECT_PUPPET_TT: "#b Puppet#!\\nOnly nations placed as a subject with low autonomy: a puppet, vassal or crown land."',
             ' ANP_F_SUBJECT_COLONIAL_TT: "#b Colonial#!\\nOnly nations placed as a colony or chartered company."',
             ' ANP_F_SUBJECT_PERSONAL_UNION_TT: "#b Personal Union#!\\nOnly nations placed in personal union with another country."',
             ' ANP_F_AVAIL: "Availability"',
             ' ANP_F_AVAIL_ALL_TT: "All nations, whether or not their tag is in use"',
             ' ANP_F_AVAIL_AVAILABLE_TT: "#b Available#!\\nOnly nations whose tag is not in use, so they can be placed."',
             ' ANP_F_AVAIL_IN_USE_TT: "#b Tag in use#!\\nOnly nations whose tag is already in use: they can be placed only with Overwrite tag."',
             ' ANP_OPTIONS: "Options"',
             ' ANP_OPTIONS_DEFAULT: "As Released"',
             ' ANP_OPTIONS_ON: "Changed"',
             ' ANP_PAUSE_TT: "#b Pause the game first#!\\nWhile observing, the panel works through the console, which can crash the game while it runs. A nation placed while paused appears a day after you unpause."',
             ' ANP_O_STATUS: "Status"',
             ' ANP_O_STATUS_ORIGINAL_TT: "#b Original#!\\nPlaces each nation with the status vanilla gives its tag: recognised, unrecognised or decentralised. A decentralised nation stays so only with Government on Original and Subject on Independent; otherwise it is placed as unrecognised, as no subject type takes a decentralised country."',
             ' ANP_O_STATUS_RECOGNISED_TT: "#b Recognised#!\\nPlaces the nation as a recognised country, with a recognised country\'s technology."',
             ' ANP_O_STATUS_UNRECOGNISED_TT: "#b Unrecognised#!\\nPlaces the nation as an unrecognised country, with an unrecognised country\'s technology."',
             ' ANP_O_TERRITORY: "Territory"',
             ' ANP_O_TERRITORY_ORIGINAL_TT: "#b Original#!\\nPlaces the nation on its releasable land, whoever holds it."',
             ' ANP_O_TERRITORY_1836_TT: "#b 1836#!\\nPlaces the nation on the land it held at the 1836 start, whoever holds it now. Nations that held none are hidden."',
             ' ANP_O_TERRITORY_CAPITAL_STATE_TT: "#b Capital state#!\\nPlaces the nation on the whole of its capital state, whoever holds it."',
             ' ANP_O_TERRITORY_CAPITAL_PROVINCE_TT: "#b Capital province#!\\nPlaces the nation on one province in its capital state: a one-province minor, to grow or colonise from."',
             ' ANP_O_GOV: "Government"',
             ' ANP_O_GOV_ORIGINAL_TT: "#b Original#!\\nPlaces the nation with its own laws, the ones its tooltip shows."',
             ' ANP_O_GOV_MONARCHY_TT: "#b Monarchy#!\\nPlaces the nation as a [GetLawType(\'law_monarchy\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_DEMOCRATIC_TT: "#b Democratic republic#!\\nPlaces the nation as a [GetLawType(\'law_parliamentary_republic\').GetName] with [GetLawType(\'law_universal_suffrage\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_PRESIDENTIAL_TT: "#b Presidential dictatorship#!\\nPlaces the nation as a [GetLawType(\'law_presidential_republic\').GetName] with [GetLawType(\'law_autocracy\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_COUNCIL_TT: "#b Council republic#!\\nPlaces the nation as a communist [GetLawType(\'law_council_republic\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_ANARCHIST_TT: "#b Anarchist#!\\nPlaces the nation as a [GetLawType(\'law_council_republic\').GetName] with [GetLawType(\'law_anarchy\').GetName] and the [GetLawType(\'law_cooperative_ownership\').GetName] anarchy needs, its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_FASCIST_TT: "#b Fascist#!\\nPlaces the nation as a [GetLawType(\'law_corporate_state\').GetName] with a [GetLawType(\'law_single_party_state\').GetName] and [GetLawType(\'law_ethnostate\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_THEOCRACY_TT: "#b Theocracy#!\\nPlaces the nation as a [GetLawType(\'law_theocracy\').GetName], its other laws its own.$ANP_O_GOV_NAME$"',
             ' ANP_O_GOV_NAME: "\\n\\nA law of its own that this government rules out is replaced (Subjecthood by National Supremacy, for one). The row shows the name it has with its own laws: the game may give it another under this government."',
             ' ANP_O_SUBJECT: "Subject"',
             ' ANP_O_SUBJECT_INDEPENDENT_TT: "#b Independent#!\\nPlaces the nation as an independent country. With Overwrite tag, frees it from any overlord."',
             ' ANP_O_SUBJECT_PROTECTORATE_TT: "#b Protectorate#!\\nMakes the nation a protectorate of the country you play or observe (a tributary, if that country is unrecognised)."',
             ' ANP_O_SUBJECT_PUPPET_TT: "#b Puppet#!\\nMakes the nation a puppet of the country you play or observe (a vassal, if that country is unrecognised)."',
             ' ANP_O_SUBJECT_PERSONAL_UNION_TT: "#b Personal union#!\\nMakes the nation a personal union of the country you play or observe."',
             ' ANP_NO_COUNTRY: "Play as or observe a country to place nations."',
             ' ANP_COL_NAME: "Name"', ' ANP_COL_NAME_TT: "Sort by name"',
             ' ANP_COL_TAG: "Tag"', ' ANP_COL_TAG_TT: "Sort by tag"',
             ' ANP_COL_CULTURE: "Culture"', ' ANP_COL_CULTURE_TT: "Sort by primary culture"',
             ' ANP_COL_REGION: "Region"', ' ANP_COL_REGION_TT: "Sort by the strategic region of its capital"',
             ' ANP_STATES_TT: "States it is given land in, whole or in part"',
             ' ANP_STATUS_ON_MAP: "#g Tag in use#!"',
             ' ANP_STATUS_ON_MAP_OVERRIDE: "#r Tag in use#!"',
             ' ANP_OVERRIDE_MODE: "Overwrite tag"',
             ' ANP_OVERRIDE_MODE_TT: "Lets you place a nation whose tag is already in use. The existing country keeps its land, power bloc, diplomacy and technology, and takes this nation\'s laws, technology and land as well, whoever holds it."'] + panel_loc
panel_loc += LIST_LOC
write("localization/english/anp_panel_l_english.yml", "\n".join(panel_loc) + "\n")

write(".metadata/metadata.json", """{
  "name": "%s",
  "id": "",
  "version": "1.0.0",
  "supported_game_version": "%s",
  "short_description": "Adds a new sidebar panel to Victoria 3, under ledger. You can force release any tag in full or as a OPM, and spawn various historical/fantasy nations.",
  "tags": [],
  "relationships": [],
  "game_custom_data": {
    "multiplayer_synchronized": true
  }
}
""" % (MOD_SLUG, SUPPORTED_VERSION), bom=False)

# ---------------------------------------------------------------- report
rep = ["Add Nations Panel - generation report", ""]
rep.append("Placed from the panel: %d potential nations, %d All Tags nations" % (len(POTENTIAL_NATIONS), len(ALL_TAGS)))
rep.append("")
rep.append("Panel rows (id, tab, tag, kind, tech (vanilla tier or the kind's list), capital, capital province,")
rep.append("states, provinces, ~pops, claims): potential nations on their territory; All Tags nations once per")
rep.append("Territory option: their releasable land, then (marked) 1836 (only if they held land then), capital")
rep.append("state (cs) and capital province (cp):")
for vid, e in panel_rows.items():
    tech = ("tier %d%s" % (e["v"]["tech_tier"], "+%d" % len(e["v"]["extra_technologies"])
                           if e["v"].get("extra_technologies") else "")) if e["v"].get("tech_tier") else "kind"
    for sfx, ld in e["lands"].items():
        rep.append("  %-18s %-4s %s  %-12s %-7s %-24s %s  %3d states %4d provinces  %s  %d claims" % (
            vid + (" " + sfx[1:] if sfx else ""), e["tab"], e["tag"], e["kind"], tech, ld["cap"], ld["cap_p"],
            len(ld["by_state"]), len(ld["provs"]), fmt_pop(ld["pop"]), len(ld["claims"])))
rep.append("")
rep.append("Nations page filters (id: status, rank, period, subject; Availability is checked in game):")
for vid, e in LISTS["pn"]["rows"]:
    rep.append("  %-22s %s" % (vid, ", ".join(filter_values(e).values())))
rep.append("")
if all_tags_landless:
    rep.append("  No land in v3-all-tags-releasable, so placed on their one province by Original too: "
               + ", ".join(all_tags_landless))
if panel_no_flag:
    rep.append("  No flag drawn (a colour swatch instead; give a \"flag\" or run _tools/render_flags.py): "
               + ", ".join(panel_no_flag))
write("anp_generation_report.txt", "\n".join(rep) + "\n", bom=False)
print("\n".join(rep[:3]))
