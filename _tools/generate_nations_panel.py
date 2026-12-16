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
keep vanilla's states and provinces. Its "Place as OPM" checkbox places any nation on one province
(its capital) instead, to colonise from.
"""
import os, re, sys, glob, colorsys, hashlib, collections, shutil, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nations import (KINDS, ALL_TAGS_LAWS, ALL_TAGS_REPUBLICS, ALL_TAGS_SLAVERY_FROM_VANILLA,   # noqa: E402
                     SLAVERY_OVERRIDES, POTENTIAL_NATIONS, ALL_TAGS, THEMES, NEW_TAGS, DYNAMIC_NAMES)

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
# this repo; refresh the copy when that mod changes. With the panel's "Place as OPM" checkbox, any
# nation is placed on one province instead (opm_province).
ALL_TAGS_RELEASABLE_FILE = "_tools/all_tags_releasable.txt"
# The mod's own tags (NEW_TAGS) as releasable countries, hand-edited in vanilla's format: copied to
# common/country_creation/anp_releasable_countries.txt, so they can be released through Diplomacy, and
# combined with the file above for the All Tags list.
ANP_RELEASABLE_FILE = "_tools/anp_releasable.txt"
# The Nations tab is drawn like All Tags, from a list script fills (each item a flag naming the entry,
# flag:AZB_commune). False writes its rows out instead (one copy per sort order), the old way, in
# case the list fails in game.
NATIONS_AS_LIST = True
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

strategic = {}       # state region -> its (land) strategic region, the Nations tab's categories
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
# A button under the Ledger opens a panel with three tabs: Recognised and Unrecognised
# (POTENTIAL_NATIONS in nations.py) and All Tags (ALL_TAGS). Clicking a row runs that
# entry's scripted GUI, which fires a hidden event that creates the tag on its capital province and
# gives it the rest of its territory, whoever holds it (an All Tags nation on Decentralised World gets just one
# province). The GUI
# cannot sort a hand-made list, so each tab gets one pre-sorted copy of its rows per sort and
# direction, and the sort buttons choose which is shown.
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


def opm_province(v):
    """An All Tags nation's one province (Place as OPM): the given "province", else its own 1836 province in its capital state
    ("capital_state" or the vanilla capital, else, for a tag with none such as AFS, the largest state of
    its releasable land), city hub first, else that state's first hub."""
    if v.get("province"):
        return [norm(v["province"])]
    s = v.get("capital_state") or defs[v["tag"]]["capital"]
    if not s:
        rel = collections.Counter(prov_state[p] for p in all_tags_land[v["tag"]] if p in prov_state)
        s = rel.most_common(1)[0][0] if rel else None
    assert s in regions, "%s: capital state %s does not exist" % (v["id"], s)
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


# tabs: Nations (POTENTIAL_NATIONS), Empires (nothing yet) and All Tags
# (ALL_TAGS). Every row has two ways of being placed ("lands"): its whole land ("", a potential
# nation's territory, an All Tags nation's releasable land) and, with the panel's "Place as OPM"
# checkbox, one province ("_opm": an All Tags nation's opm_province, a potential nation's capital).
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
            lands = collections.OrderedDict([("", full), ("_opm", land(vid, v, tag, one, True))])
        else:
            full = land(vid, v, tag, territory(v), False)
            lands = collections.OrderedDict([("", full), ("_opm", land(vid, v, tag, [full["cap_p"]], False))])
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
# Each land has its own: anp_spawn_<id> / anp_panel.N and anp_override_<id> / anp_override.N for its
# whole land, anp_spawn_opm_<id> / anp_opm.N and anp_override_opm_<id> / anp_opm_override.N for one
# province (an observer's console cannot pass the checkbox's state, so they are separate events).
LAND_EVENTS = {"": ("anp_panel", "anp_override"), "_opm": ("anp_opm", "anp_opm_override")}
LAND_SGUI = {"": "", "_opm": "opm_"}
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
    for sfx, ld in e["lands"].items():
        pre = LAND_SGUI[sfx]
        body = "\n".join("\t\t\t" + l for l in (create_or_form if src else create)(ld))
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
		if = {
			limit = {
				exists = c:%s%s
			}
%s
		}
	}
}
""" % (oev, e["tag"], ov_need.replace("\n\t\t", "\n\t\t\t\t"),
       "\n".join("\t\t\t" + l for l in apply(ld))))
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
		if = {
			limit = {
				NOT = { exists = c:%s }%s
			}
%s
		}
	}
}
""" % (ev, e["tag"], need.replace("\n\t\t", "\n\t\t\t\t"), body))
write("common/scripted_guis/zz_anp_spawn_sguis.txt", "\n".join(sgui + sgui_override))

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
if _own_fd_tags:
    write("common/flag_definitions/anp_flag_definitions.txt", _own_fd_text)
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
if _game_flags:
    _out = ["# Generated by _tools/generate_nations_panel.py: flags vanilla does not give (entries with",
            "# \"flag_in_game\", and DYNAMIC_NAMES with a \"flag\"), with each tag's vanilla definitions",
            "\n".join(re.findall(r"^@\w+\s*=.*$", _fd_text, re.M)), ""]
    for _tag in sorted(_game_flags):
        _out.append("%s = {%s\n%s\n}" % (_tag, _fd_blocks.get(_tag, "").rstrip(), "\n".join(_game_flags[_tag])))
    write("common/flag_definitions/zz_anp_flag_definitions.txt", "\n".join(_out) + "\n")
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
for ns, fname in (("anp_panel", "anp_panel_spawn_events"), ("anp_override", "anp_override_events"),
                  ("anp_opm", "anp_opm_spawn_events"), ("anp_opm_override", "anp_opm_override_events")):
    write("events/%s.txt" % fname, "\n".join(event_files[ns]))

# An observer's console runs an event's effects inside the console, where the game forbids random
# numbers: placing Uzbekistan that way crashed the game as it moved the armies on the land taken
# (military_formation_manager). So the console fires a relay (<ns>_relay.N) that only queues the real
# event (after RELAY_DAYS), which then runs in the game's own update, as the scripted GUIs' events do.
RELAY = {ns: ns + "_relay" for ns in event_files}
relay = ["# Generated by _tools/generate_nations_panel.py: an observer's console fires these, each queueing",
         "# its event (the same number), so it runs outside the console"]
for ns in event_files:
    relay += ["", "namespace = %s" % RELAY[ns]]
    for n in range(1, n_row + 1):
        relay.append("%s.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n"
                     "\t\ttrigger_event = { id = %s.%d days = %d }\n\t}\n}" % (RELAY[ns], n, ns, n, RELAY_DAYS))
write("events/anp_console_relay_events.txt", "\n".join(relay) + "\n")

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
# Place as OPM, the other checkbox (off by default; a GUI variable, so per player): rows show and place
# their one-province land ("_opm") instead of their whole land ("")
OPM_ON = "GetVariableSystem.Exists('anp_opm')"
LAND_SHOWN = {"": "Not(%s)" % OPM_ON, "_opm": OPM_ON}
LAND_TYPE = {"": "_full", "_opm": "_opm"}
OPM_X = 330          # the Place as OPM checkbox's left edge, right of tag override mode's (at 22)     # the row's per-land types, anp_row_count_full and the like
def fold(text):
    """lower case without accents, for sorting (Ōita sorts with the Os)"""
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c)).lower()


def first_letter(text):
    """A name's first letter without its accent (Ōita -> O), else #"""
    c = fold(text.strip())[:1].upper()
    return c if c.isascii() and c.isalpha() else "#"


SORTS = [("name", "ANP_COL_NAME", lambda e: fold(e["v"]["name"])),
         ("tag", "ANP_COL_TAG", lambda e: e["tag"]),
         ("culture", "ANP_COL_CULTURE", lambda e: [fold(loc_text(c)) for c in e["cults"]]),
         ("religion", "ANP_COL_RELIGION", lambda e: fold(loc_text(e["rel"] or "")))]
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


def per_land(e, make):
    """make(suffix, land, visible) for each of the row's lands"""
    return [make(sfx, ld, LAND_SHOWN[sfx]) for sfx, ld in e["lands"].items()]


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
# hidden (the tab shows a note instead).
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
					visible = "[And(GetMetaPlayer.IsObserver, %(root)s)]"
					block "anp_%(p)svalid" {}
					block "anp_%(p)sconsole" {}
					block "anp_tooltip" {}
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
	# like the rank under a name in Diplomacy's Release Subject tab); _full and _opm are the row's two
	# lands, shown by the Place as OPM checkbox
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
	type anp_row_sub_weak_full = anp_row_sub_weak {
		visible = "[%(full)s]"
	}
	type anp_row_sub_weak_opm = anp_row_sub_weak {
		visible = "[%(opm)s]"
	}
	type anp_row_sub_full = anp_row_sub {
		visible = "[%(full)s]"
	}
	type anp_row_sub_opm = anp_row_sub {
		visible = "[%(opm)s]"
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
	type anp_row_count_full = anp_row_count {
		visible = "[%(full)s]"
	}
	type anp_row_count_opm = anp_row_count {
		visible = "[%(opm)s]"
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
	type anp_tt_text_full = anp_tt_text {
		visible = "[%(full)s]"
	}
	type anp_tt_text_opm = anp_tt_text {
		visible = "[%(opm)s]"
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
""" % dict(w=ROW_W, ov=OVERRIDE_ON, root=HAS_ROOT, full=LAND_SHOWN[""], opm=LAND_SHOWN["_opm"],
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
    # (anp_console_<id>, anp_console_opm_<id>, and anp_oconsole_ the same for tag override mode)
    for sfx in e["lands"]:
        panel_loc += [' anp_console_%s%s: "%s"' % (LAND_SGUI[sfx], vid, console[sfx]),
                      ' anp_oconsole_%s%s: "%s"' % (LAND_SGUI[sfx], vid, oconsole[sfx])]
    panel_loc += [' anp_pn_%s_states%s: "%d"' % (vid, sfx, len(ld["by_state"])) for sfx, ld in e["lands"].items()]
    if e["group"] == "tag":
        panel_loc.append(' anp_id_%s: "%s"' % (vid, vid))     # a country definition's bare tag (anp_id)
    if e["group"] != "tag":     # the flag, and (if the Nations tab is not a list) the row's own types
        # The flag: the UI cannot draw a non-existent tag's flag, so _tools/render_flags.py draws each
        # entry's vanilla coat of arms into gfx/interface/anp_flags/<id>.dds; without one, a swatch of
        # the tag's map colour.
        flag_file = "gfx/interface/anp_flags/%s.dds" % vid
        if os.path.exists(os.path.join(MOD, flag_file)):
            flag = 'texture = "%s"\n\t\t\tusing = flag_overlay' % flag_file
        else:
            flag = 'texture = "gfx/interface/colors/white.dds"\n\t\t\tcolor = { %.3f %.3f %.3f 1 }' % (r, g, b)
            panel_no_flag.append(vid)
        if not NATIONS_AS_LIST:     # else the Nations list draws it (anp_pn_row)
            # its scripted GUI and console command for the land the Place as OPM checkbox picks
            sg_ = lambda kind, fn: ("GetScriptedGui(Select_CString(%s, 'anp_%s_opm_%s', 'anp_%s_%s')).%s( GuiScope.SetRoot( %s.MakeScope ).End )"
                                    % (OPM_ON, kind, vid, kind, vid, fn, ROOT))
            con_ = lambda c: 'onclick = "[ExecuteConsoleCommands(Select_CString(%s, \'%s\', \'%s\'))]"' % (OPM_ON, c["_opm"], c[""])
            shown = sg_("spawn", "IsShown")
            # under the name and on the right: a subtitle and state count per land
            sub_type = "anp_row_sub" if e["group"] == "tag" else "anp_row_sub_weak"
            lands = []
            for sfx, ld in e["lands"].items():
                lands.append('\t\t\t%s%s = { text = "anp_pn_%s_sub%s" }' % (sub_type, LAND_TYPE[sfx], vid, sfx))
                lands.append('\t\t\tanp_row_count%s = { raw_text = "%d" }' % (LAND_TYPE[sfx], len(ld["by_state"])))
            blocks_ = [("anp_flag", flag), ("anp_name", 'text = "anp_pn_%s"' % vid), ("anp_lands", "\n".join(lands).strip()),
                       ("anp_valid", 'enabled = "[%s]"' % sg_("spawn", "IsValid")),
                       ("anp_execute", 'onclick = "[%s]"' % sg_("spawn", "Execute")),
                       ("anp_console", con_(console)),
                       ("anp_ovalid", 'enabled = "[%s]"' % sg_("override", "IsValid")),
                       ("anp_oexecute", 'onclick = "[%s]"' % sg_("override", "Execute")),
                       ("anp_oconsole", con_(oconsole)),
                       ("anp_shown", 'visible = "[%s]"' % shown), ("anp_taken", 'visible = "[Not(%s)]"' % shown),
                       ("anp_tooltip", "tooltipwidget = { anp_tooltip_%s = {} }" % vid)]
            gui_types.append("\ttype anp_row_%s = anp_row {\n%s\n\t}\n" % (vid, "\n".join(
                '\t\tblockoverride "%s" {\n\t\t\t%s\n\t\t}' % (k, v) for k, v in blocks_)))
            # its tooltip: the shared anp_tooltip with its name, tag, map colour, flag and body
            body = []
            for sfx in e["lands"]:
                body.append('\t\t\tanp_tt_text%s = { text = "anp_pn_%s_tt%s" }' % (LAND_TYPE[sfx], vid, sfx))
            if e["group"] != "tag":
                body.append('\t\t\tanp_tt_story = {\n\t\t\t\tblockoverride "anp_theme" { text = "anp_pn_%s_theme" }\n'
                            '\t\t\t\tblockoverride "anp_sub" { text = "anp_pn_%s_sub" }\n'
                            '\t\t\t\tblockoverride "anp_desc" { text = "anp_pn_%s_desc" }\n\t\t\t}' % (vid, vid, vid))
            tt_blocks = [("anp_name", 'text = "anp_pn_%s"' % vid), ("anp_tag", 'text = "anp_pn_%s_tag"' % vid),
                         ("anp_color", "color = { %.3f %.3f %.3f 1 }" % (r, g, b)), ("anp_flag", flag),
                         ("anp_body", "\n".join(body).strip())]
            gui_types.append("\ttype anp_tooltip_%s = anp_tooltip {\n%s\n\t}\n" % (vid, "\n".join(
                '\t\tblockoverride "%s" {\n\t\t\t%s\n\t\t}' % (k, v) for k, v in tt_blocks)))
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
            # Kaiserreich, from these and more)
            ' anp_pn_%s_tt%s: "%s%s: #v %s#!%s\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %d#!\\n%s: #v %d#!%s"'
            % (vid, sfx,
               # potential nations' expected rank on top, written like vanilla's country tooltip
               "" if e["group"] == "tag" else "[concept_rank]: #variable $%s$#!\\n\\n" % expected_rank(e),
               concept("concept_government_type", "Government"), "[GetLawType('%s').GetName]" % gov,
               " (#v [GetLawType('%s').GetName]#!)" % power if power else "",
               concept("concept_culture", "Cultures"), ", ".join("[GetCulture('%s').GetName]" % c for c in e["cults"]),
               concept("concept_religion", "Religion"), "[GetReligion('%s').GetName]" % e["rel"] if e["rel"] else "-",
               concept("concept_capital_state", "Capital"), "[GetStateRegion('%s').GetName]" % ld["cap"],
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


# tabs: Nations (POTENTIAL_NATIONS, the default), Empires (nothing yet: it shows ANP_EMPIRES_SOON)
# and All Tags (ALL_TAGS)
TABS = [("pn", "ANP_TAB_NATIONS"), ("emp", "ANP_TAB_EMPIRES"), ("all", "ANP_TAB_ALL_TAGS")]


def tab_visible(t):
    if t == TABS[0][0]:
        # the GUI's Or takes exactly two arguments, so the others are nested: Or(a, Or(b, c))
        others = ["GetVariableSystem.HasValue('anp_spawn_tab', '%s')" % o for o, _ in TABS[1:]]
        cond = others[-1]
        for c in reversed(others[:-1]):
            cond = "Or(%s, %s)" % (c, cond)
        return "Not(%s)" % cond
    return "GetVariableSystem.HasValue('anp_spawn_tab', '%s')" % t


# ---------------------------------------------------------------- lists built by script
# Written out row by row (a copy of each list per sort order), All Tags (734 nations) made the game
# crash while building the panel. So, like vanilla's Ledger, a tab draws one row template from a
# list: script fills a global variable list in the order chosen, and the GUI reads it
# (GetGlobalList). Each sort order is one event (<list>.N) that refills the list, which the
# generator sorts beforehand; the sort buttons run it (a scripted GUI for players, the console for
# observers), and while the list is empty the tab shows a button that fills it (name, A to Z).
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
LISTS = collections.OrderedDict()
LISTS["all"] = dict(list="anp_all_list", show="ANP_ALL_SHOW",
                    rows=[(vid, e) for vid, e in panel_rows.items() if e["tab"] == "all"],
                    item=lambda vid, e: "cd:" + e["tag"], extra=None, cats=["all"],
                    sorts=[k for k, _, _ in SORTS])
if NATIONS_AS_LIST:
    LISTS["pn"] = dict(list="anp_pn_list", show="ANP_PN_SHOW",
                       rows=[(vid, e) for vid, e in panel_rows.items() if e["tab"] == "pn"],
                       item=lambda vid, e: "flag:" + vid,
                       extra=lambda vid, e: "set_global_variable = { name = anp_cd_%s value = cd:%s }" % (vid, e["tag"]),
                       # its dropdown: All, then each of CATEGORIES (set below: strategic regions)
                       cats=["all"],
                       sorts=["name", "tag"])      # the user dropped culture and religion here
# The Nations tab's categories: the strategic region of each potential nation's capital state, All
# first, then the regions with a nation, A to Z by name
for _e in panel_rows.values():
    assert _e["tab"] != "pn" or _e["cap"] in strategic, "%s: capital state %s is in no strategic region" % (
        _e["v"]["id"], _e["cap"])
CATEGORIES = sorted(((r, loc_text(r)) for r in {strategic[e["cap"]] for e in panel_rows.values() if e["tab"] == "pn"}),
                    key=lambda c: fold(c[1]))
if NATIONS_AS_LIST:
    LISTS["pn"]["cats"] = ["all"] + [c for c, _ in CATEGORIES]
def in_cat(e, cat):
    return cat == "all" or strategic[e["cap"]] == cat


def list_event(tab, cat, key, d):
    """the number of the event that fills a tab's list with a category in an order"""
    orders = list_orders(tab)
    return LISTS[tab]["cats"].index(cat) * len(orders) + orders.index((key, d)) + 1


def list_orders(tab):
    """a list's sort orders: (sort, direction) for each of its sorts"""
    return [(key, d) for key in LISTS[tab]["sorts"] for d in ("asc", "desc")]


ORDERS = [(key, d) for key, _, _ in SORTS for d in ("asc", "desc")]
write("common/customizable_localization/anp_custom_loc.txt",
      "# Generated by _tools/generate_nations_panel.py: a country definition's bare tag, for the All Tags list\n"
      "anp_id = {\n\ttype = country_definition\n\trandom_valid = no\n%s\n}\n"
      % "\n".join("\ttext = {\n\t\ttrigger = { this = cd:%s }\n\t\tlocalization_key = anp_id_%s\n\t}" % (e["tag"], vid)
                  for vid, e in LISTS["all"]["rows"]))


def list_order(rows, key, d):
    keyf = next(f for k, _, f in SORTS if k == key)
    order = sorted(rows, key=lambda kv: fold(kv[1]["v"]["name"]))
    return sorted(order, key=lambda kv: keyf(kv[1]), reverse=(d == "desc"))


list_sguis = []
for tab, L in LISTS.items():
    evs = ["namespace = %s" % L["list"], ""]
    for cat in L["cats"]:
        for key, d in list_orders(tab):
            n = list_event(tab, cat, key, d)
            lines = ["clear_global_variable_list = %s" % L["list"]]
            if L["extra"]:
                lines += [L["extra"](vid, e) for vid, e in L["rows"]]
            lines += ["add_to_global_variable_list = { name = %s target = %s }" % (L["list"], L["item"](vid, e))
                      for vid, e in list_order(L["rows"], key, d) if in_cat(e, cat)]
            evs.append("# %s, sorted by %s, %s\n%s.%d = {\n\ttype = country_event\n\thidden = yes\n\timmediate = {\n%s\n\t}\n}\n"
                       % (cat, key, d, L["list"], n, "\n".join("\t\t" + x for x in lines)))
            list_sguis.append("%s_%s_%s_%s = {\n\tscope = country\n\teffect = {\n\t\ttrigger_event = { id = %s.%d }\n\t}\n}\n"
                              % (L["list"], cat, key, d, L["list"], n))
    write("events/%s_events.txt" % L["list"], "\n".join(evs))
write("common/scripted_guis/zz_anp_list_sguis.txt",
      "# Generated by _tools/generate_nations_panel.py: refill a tab's list in a sort order "
      "(players; observers run <list>.N from the console)\n" + "\n".join(list_sguis))


def cat_is(tab, cat):
    """whether the tab's dropdown shows this category (All by default)"""
    return sort_var_is("anp_%s_cat" % tab, cat, cat == "all")


def list_fill(tab, key, d, observer, cat="all", choose_cat=False):
    """onclick lines that show a tab's list of a category in that order (choose_cat: and pick that
    category in the dropdown, which stays open)"""
    L, n = LISTS[tab], list_event(tab, cat, key, d)
    run = ("ExecuteConsoleCommands('event %s.%d')" % (L["list"], n) if observer else
           "GetScriptedGui('%s_%s_%s_%s').Execute( GuiScope.SetRoot( %s.MakeScope ).End )" % (L["list"], cat, key, d, ROOT))
    lines = ['onclick = "[GetVariableSystem.Set( \'anp_%s_sort\', \'%s_%s\' )]"' % (tab, key, d)]
    if choose_cat:
        lines += ['onclick = "[GetVariableSystem.Set( \'anp_%s_cat\', \'%s\' )]"' % (tab, cat)]
    return "\n\t\t\t\t\t\t\t".join(lines + ['onclick = "[%s]"' % run])


def id_loc(idx, sfx=""):
    """our text for the row's id: anp_pn_<id><sfx>"""
    return "[Localize(Concatenate3('anp_pn_', %s, '%s'))]" % (idx, sfx) if sfx else \
        "[Localize(Concatenate('anp_pn_', %s))]" % idx


def list_row_types(name, idx, datacontext, flag, color, lands, body):
    """<name>_row and <name>_tooltip: the shared row and tooltip with every slot filled through the id"""
    # the scripted GUI and console command of the land the Place as OPM checkbox picks
    sg = lambda kind, fn: ("GetScriptedGui(Concatenate(Select_CString(%s, 'anp_%s_opm_', 'anp_%s_'), %s)).%s( GuiScope.SetRoot( %s.MakeScope ).End )"
                           % (OPM_ON, kind, kind, idx, fn, ROOT))
    console = lambda key: ('onclick = "[ExecuteConsoleCommands(Localize(Concatenate(Select_CString(%s, \'%s_opm_\', \'%s_\'), %s)))]"'
                           % (OPM_ON, key, key, idx))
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


ALL_ID = "CountryDefinition.GetCustom('anp_id')"
ALL_FLAG = ('texture = "[CountryDefinition.GetFlag(\'release\').GetMediumFlagTexture]"\n'
            '\t\t\tframe = "[CountryDefinition.GetFlag(\'release\').GetMediumFlagFrame]"\n'
            '\t\t\tframesize = "[GetMediumFlagFrameSize]"')
gui_types.append("\t# All Tags: a row of the list (its item a Scope holding a country definition)\n" + list_row_types(
    "anp_all", ALL_ID, '\t\tdatacontext = "[Scope.GetCountryDefinition]"\n', ALL_FLAG,
    'color = "[CountryDefinition.GetColor]"',
    "\n\t\t\t".join(['anp_row_sub_full = { text = "%s" }' % id_loc(ALL_ID, "_sub"),
                     'anp_row_count_full = { text = "%s" }' % id_loc(ALL_ID, "_states"),
                     'anp_row_sub_opm = { text = "%s" }' % id_loc(ALL_ID, "_sub_opm"),
                     'anp_row_count_opm = { text = "%s" }' % id_loc(ALL_ID, "_states_opm")]),
    'anp_tt_text_full = { text = "%s" }\n\t\t\tanp_tt_text_opm = { text = "%s" }' % (id_loc(ALL_ID, "_tt"),
                                                                                    id_loc(ALL_ID, "_tt_opm"))))
if NATIONS_AS_LIST:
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
    gui_types.append("\t# Nations: a row of the list (its item a flag naming the entry)\n" + list_row_types(
        "anp_pn", PN_ID, "",
        PN_FLAG,
        'color = "[GetGlobalVariable(Concatenate(\'anp_cd_\', %s)).GetCountryDefinition.GetColor]"' % PN_ID,
        'anp_row_sub_weak = { text = "%s" }\n\t\t\tanp_row_count_full = { text = "%s" }\n'
        '\t\t\tanp_row_count_opm = { text = "%s" }' % (id_loc(PN_ID, "_sub"), id_loc(PN_ID, "_states"),
                                                       id_loc(PN_ID, "_states_opm")),
        'anp_tt_text_full = { text = "%s" }\n\t\t\tanp_tt_text_opm = { text = "%s" }\n'
        '\t\t\tanp_tt_story = {\n\t\t\t\tblockoverride "anp_theme" { text = "%s" }\n'
        '\t\t\t\tblockoverride "anp_sub" { text = "%s" }\n'
        '\t\t\t\tblockoverride "anp_desc" { text = "%s" }\n\t\t\t}' % (id_loc(PN_ID, "_tt"), id_loc(PN_ID, "_tt_opm"),
                                                                       id_loc(PN_ID, "_theme"), id_loc(PN_ID, "_sub"),
                                                                       id_loc(PN_ID, "_desc"))))
LIST_LOC = [' ANP_ALL_SHOW: "Load all tags"', ' ANP_PN_SHOW: "Load nations"',
            ' ANP_CAT_all: "All"', ' ANP_SHOWING_all: "Showing All"'] + \
    [' ANP_CAT_%s: "%s"' % c for c in CATEGORIES] + [' ANP_SHOWING_%s: "Showing %s"' % c for c in CATEGORIES]


def sort_header(tab):
    """One line of sort buttons (SORTS); clicking the shown one again reverses it. In a list's tab
    each refills the list in its order; else each shows one of the tab's pre-sorted lists."""
    var, cells = "anp_%s_sort" % tab, []
    btn = ('\t\t\t\t\t\tsort_button = {\n\t\t\t\t\t\t\tsize = { 100%% 100%% }\n\t\t\t\t\t\t\ttext = "%s"\n'
           '\t\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t\t%s\n'
           '\t\t\t\t\t\t\tblockoverride "selected_visibility" {\n\t\t\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}')
    two = tab in LISTS and len(LISTS[tab]["cats"]) > 1      # with the dropdown on the same line
    for key, label, keyf in SORTS:
        if tab in LISTS and key not in LISTS[tab]["sorts"]:
            continue
        on_asc = sort_var_is(var, "%s_asc" % key, key == "name")
        sel = "Or(%s, GetVariableSystem.HasValue('%s', '%s_desc'))" % (on_asc, var, key)
        b = []
        if tab in LISTS:
            for cat in LISTS[tab]["cats"]:
                for obs, who in ((False, "Not(GetMetaPlayer.IsObserver)"), (True, "GetMetaPlayer.IsObserver")):
                    if len(LISTS[tab]["cats"]) > 1:
                        who = "And(%s, %s)" % (who, cat_is(tab, cat))
                    b.append(btn % (label, "And(%s, %s)" % (on_asc, who), list_fill(tab, key, "desc", obs, cat), sel))
                    b.append(btn % (label, "And(Not(%s), %s)" % (on_asc, who), list_fill(tab, key, "asc", obs, cat), sel))
        else:
            for d, cond in (("desc", on_asc), ("asc", "Not(%s)" % on_asc)):
                b.append(btn % (label, cond, "onclick = \"[GetVariableSystem.Set( '%s', '%s_%s' )]\"" % (var, key, d), sel))
        cells.append("\t\t\t\t\twidget = {\n\t\t\t\t\t\tsize = { %d 30 }\n%s\n\t\t\t\t\t}" % (90 if two else 100, "\n".join(b)))
    if two:
        return """			hbox = {
				visible = "[%s]"
				layoutpolicy_horizontal = expanding
				margin = { 4 4 }
				margin_left = 22
				spacing = 2
%s
				widget = { size = { 12 30 } }
				textbox = {
					size = { 60 30 }
					align = left|nobaseline
					text = "ANP_SORT_BY"
				}
				widget = { size = { 4 30 } }
%s
				expand = {}
			}""" % (tab_visible(tab), cat_dropdown(tab), "\n".join(cells))
    return """			hbox = {
				visible = "[%s]"
				layoutpolicy_horizontal = expanding
				margin = { 4 4 }
				margin_left = 22
				spacing = 2
				textbox = {
					size = { 60 30 }
					align = left|nobaseline
					text = "ANP_SORT_BY"
				}
				widget = { size = { 10 30 } }
%s
				expand = {}
			}""" % (tab_visible(tab), "\n".join(cells))


# The Nations tab's category dropdown, like vanilla's (expand_button_bg with its arrow): on the
# header line, left of the sort buttons, with the category shown; clicking it opens a list of the
# categories (cat_list, drawn over the top of the scroll area so it lies over the rows), and picking
# one refills the list with that category, by name A to Z.
DROP_W = 225      # it took the room of the "Show" label the user dropped; it reads "Showing <category>"
CAT_PAD = 8       # the open dropdown's padding above and below its row of buttons
CAT_GAP = 4       # the gap between category buttons
CAT_LEFT = 13     # the rows' left edge in the panel (measured in game: 9 left of the header's margin of 22)
CAT_BG = "{ 0.204 0.165 0.173 1 }"   # vanilla's tooltip colour


def cat_dropdown(tab):
    cats = LISTS[tab]["cats"]
    names = "\n".join("""						textbox = {
							size = { 100%% 100%% }
							margin_left = 35
							margin_right = 10
							align = vcenter|nobaseline
							alwaystransparent = yes
							visible = "[%s]"
							text = "ANP_SHOWING_%s"
						}""" % (cat_is(tab, c), c) for c in cats)
    return """				widget = {
					size = { %d 30 }
					button = {
						size = { 100%% 100%% }
						using = expand_button_bg
						onclick = "[GetVariableSystem.Toggle( 'anp_%s_cat_open' )]"
						# the arrow on the left, pointing right while closed and down while open, as in
						# vanilla's section_header_button (e.g. the laws in Reform Government)
						button = {
							using = expand_arrow
							size = { 25 25 }
							parentanchor = left|vcenter
							position = { 5 0 }
							alwaystransparent = yes
							visible = "[Not(GetVariableSystem.Exists( 'anp_%s_cat_open' ))]"
						}
						button = {
							using = expand_arrow_expanded
							size = { 25 25 }
							parentanchor = left|vcenter
							position = { 5 0 }
							alwaystransparent = yes
							visible = "[GetVariableSystem.Exists( 'anp_%s_cat_open' )]"
						}
%s
					}
				}""" % (DROP_W, tab, tab, tab, names)


def cat_list(tab):
    """The open dropdown: a row of its categories under the header's border, with the panel's border
    under it too (in the fixed top, so the list moves down while it is open)"""
    cats = LISTS[tab]["cats"]
    names = dict([("all", "All")] + CATEGORIES)
    # each button fits its name (an estimate: 9 per letter plus its margins), and they wrap onto another line past the rows'
    # width, from the rows' left edge (worked out here: a flowcontainer doesn't wrap)
    lines, line_w = [[]], 0
    for c in cats:
        w = 9 * len(names[c]) + 24
        if lines[-1] and line_w + CAT_GAP + w > ROW_W:
            lines.append([])
            line_w = 0
        line_w += (CAT_GAP if lines[-1] else 0) + w
        lines[-1].append((c, w))
    rows = []
    for line in lines:
        items = []
        for c, w in line:
            for obs, who in ((False, "Not(GetMetaPlayer.IsObserver)"), (True, "GetMetaPlayer.IsObserver")):
                items.append(cat_button(tab, c, w, obs, who))
        rows.append("""					flowcontainer = {
						direction = horizontal
						spacing = %d
						ignoreinvisible = yes
%s
					}""" % (CAT_GAP, "\n".join(items)))
    return """			widget = {
				size = { 554 %d }
				visible = "[And(%s, GetVariableSystem.Exists( 'anp_%s_cat_open' ))]"
				# a dark backing in a tooltip's colour (vanilla's tooltip_bg.dds is flat 52 42 44)
				icon = {
					size = { 100%% 100%% }
					texture = "gfx/interface/backgrounds/white.dds"
					color = %s
				}
				flowcontainer = {
					direction = vertical
					position = { %d %d }
					spacing = %d
%s
				}
			}
			divider_clean = {
				size = { 554 4 }
				visible = "[And(%s, GetVariableSystem.Exists( 'anp_%s_cat_open' ))]"
			}""" % (30 * len(lines) + CAT_GAP * (len(lines) - 1) + 2 * CAT_PAD, tab_visible(tab), tab, CAT_BG,
                    CAT_LEFT, CAT_PAD, CAT_GAP, "\n".join(rows), tab_visible(tab), tab)


def cat_button(tab, c, w, obs, who):
    return """						button = {
							size = { %d 30 }
							using = clean_button
							visible = "[%s]"
							%s
							textbox = {
								size = { 100%% 100%% }
								margin_left = 10
								margin_right = 10
								align = center|nobaseline
								alwaystransparent = yes
								text = "ANP_CAT_%s"
							}
							icon = {   # vanilla's selection ring (the budget panel's), round the category shown
								using = highlighted_selected_square_selection
								visible = "[%s]"
								alwaystransparent = yes
							}
						}""" % (w, who, list_fill(tab, "name", "asc", obs, c, choose_cat=True), c, cat_is(tab, c))


def tab_lists(tab):
    """A tab's rows: its script-built list, or its pre-sorted lists (the sort header picks which)."""
    if tab in LISTS:
        return """				fixedgridbox = {
					visible = "[And(%s, %s)]"
					datamodel = "[GetGlobalList('%s')]"
					datamodel_reuse_widgets = yes
					addcolumn = %d
					addrow = 58
					item = {
						%s_row = {}
					}
				}""" % (tab_visible(tab), HAS_ROOT, LISTS[tab]["list"], ROW_W, "anp_" + tab)
    var, rows = "anp_%s_sort" % tab, [e for e in panel_rows.items() if e[1]["tab"] == tab]
    lists = []
    for key, d in ORDERS:
        items = ["\t\t\t\t\t\tanp_row_%s = {}" % vid for vid, e in list_order(rows, key, d)]
        lists.append("\t\t\t\t\tflowcontainer = {\n\t\t\t\t\t\tdirection = vertical\n\t\t\t\t\t\tvisible = \"[%s]\"\n\t\t\t\t\t\tspacing = 2\n%s\n\t\t\t\t\t}" % (
            sort_var_is(var, "%s_%s" % (key, d), key == "name" and d == "asc"), "\n".join(items)))
    if not rows and tab != "emp":      # vanilla's section header and empty state
        lists.append("""					default_header = {
						blockoverride "size" {
							size = { %d 38 }
						}
						blockoverride "text" {
							text = "%s"
						}
					}
					empty_state = {
						blockoverride "margin" {
							margin_top = 10
							margin_bottom = 10
						}
						blockoverride "text" {
							text = "%s"
						}
					}""" % ((ROW_W,) + (("ANP_TAB_EMPIRES", "ANP_EMPIRES_SOON") if tab == "emp"
                                     else ("ANP_TAB_NATIONS", "ANP_EMPTY_LIST"))))
    # observing no country, rows cannot be placed (no scope for the scripted GUI or the console
    # event's checks), so the tab shows a note instead
    # flowcontainers, not vboxes: a vbox kept room for its hidden sort orders and centred the shown
    # one in it, leaving big gaps above and below the rows
    return """				flowcontainer = {
					direction = vertical
					visible = "[And(%s, %s)]"
					ignoreinvisible = yes
%s
				}""" % (tab_visible(tab), HAS_ROOT, "\n".join(lists))


def empty_tab(tab):
    """A tab with nothing in it yet (Empires): vanilla's section header and empty state, as in the
    country panel's "No Active Wars", at the top of the panel under the tabs, full width and with no
    border above it"""
    return """			flowcontainer = {
				direction = vertical
				visible = "[%s]"
				default_header = {
					blockoverride "size" {
						size = { 554 38 }
					}
					blockoverride "text" {
						text = "%s"
					}
				}
				empty_state = {
					blockoverride "margin" {
						margin_top = 10
						margin_bottom = 10
					}
					blockoverride "text" {
						text = "%s"
					}
				}
			}""" % (tab_visible(tab), "ANP_TAB_EMPIRES", "ANP_EMPIRES_SOON")


def list_load(tab):
    """While a list's tab is empty: a button in the middle of the panel that fills it (name, A to Z)"""
    buttons = []
    for obs, who in ((False, "Not(GetMetaPlayer.IsObserver)"), (True, "GetMetaPlayer.IsObserver")):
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
				}""" % (who, list_fill(tab, "name", "asc", obs, "all", len(LISTS[tab]["cats"]) > 1), LISTS[tab]["show"]))
    return """			widget = {
				size = { 240 40 }
				parentanchor = center
				visible = "[And(And(%s, %s), IsDataModelEmpty(GetGlobalList('%s')))]"
%s
			}""" % (tab_visible(tab), HAS_ROOT, LISTS[tab]["list"], "\n".join(buttons))



tabs = []
for n, (t, label) in enumerate(TABS):
    pos = ("first", "second", "third", "fourth", "fifth")[n]
    tabs.append("""				blockoverride "%(p)s_button" {
					text = "%(l)s"
				}
				blockoverride "%(p)s_button_tooltip" {
					tooltip = "%(l)s_TT"
				}
				blockoverride "%(p)s_button_click" {
					onclick = "[GetVariableSystem.Set( 'anp_spawn_tab', '%(t)s' )]"
				}
				blockoverride "%(p)s_button_visibility" {
					visible = "[%(v)s]"
				}
				blockoverride "%(p)s_button_visibility_checked" {
					visible = "[Not(%(v)s)]"
				}
				blockoverride "%(p)s_button_selected" {
					text = "%(l)s"
				}""" % dict(p=pos, l=label, t=t, v=tab_visible(t)))

# Shown while its variable is set and no vanilla side panel or Ledger is open; when one opens, ours
# hides and its _hide state clears the variable, so it stays closed, as vanilla panels replace each other.
PANEL_SHOWN = ("And(GetVariableSystem.Exists('anp_spawn_panel'), "
               "Not(Or(InformationPanelBar.IsAnyPanelOpen, MapListPanelManager.IsVisible)))")
write("gui/anp_spawn_panel.gui", """# Generated by _tools/generate_nations_panel.py: the spawn panel opened by the button under the
# Ledger, a vanilla side panel (default_block_window) placed in ingame_hud.gui's panel row.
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
			text = "ANP_SPAWN_PANEL_TITLE"
		}
		blockoverride "header_back_button" {
			onclick = "[GetVariableSystem.Clear( 'anp_spawn_panel' )]"
			onclick = "[InformationPanelBar.OpenPreviousPanel]"
			input_action = "back"
		}
		blockoverride "header_close_button" {
			onclick = "[GetVariableSystem.Clear( 'anp_spawn_panel' )]"
		}

		blockoverride "fixed_top" {
			tab_buttons = {
%(tabs)s
			}
%(heads)s
%(empty)s
			# a border above the list, as vanilla's panels draw it (the character panel's divider);
			# not on the empty Empires tab, whose section header sits right under the tabs
			divider_clean = {
				size = { 554 4 }
				visible = "[Not(%(emp)s)]"
			}
%(catrows)s
		}

		# a border under the list, then the tag override checkbox: off by default; on, a row whose tag
		# is in use can be placed too, applying the entry to that country (anp_override_<id>); and
		# Place as OPM: off by default; on, rows show and place their one-province land
		blockoverride "fixed_bottom" {
			divider_clean = {
				size = { 554 4 }
			}
			widget = {
				size = { 540 44 }
				button_checkbox_label = {
					position = { 22 0 }
					parentanchor = vcenter
					tooltip = "ANP_OVERRIDE_MODE_TT"
					onclick = "[GetVariableSystem.Toggle( 'anp_override' )]"
					blockoverride "checkbox" {
						checked = "[%(ov)s]"
					}
					blockoverride "text" {
						text = "ANP_OVERRIDE_MODE"
					}
				}
				button_checkbox_label = {
					position = { %(opm_x)d 0 }
					parentanchor = vcenter
					tooltip = "ANP_OPM_MODE_TT"
					onclick = "[GetVariableSystem.Toggle( 'anp_opm' )]"
					blockoverride "checkbox" {
						checked = "[%(opm)s]"
					}
					blockoverride "text" {
						text = "ANP_OPM_MODE"
					}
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
									visible = "[And(Not(%(root)s), Not(%(emp)s))]"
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
""" % dict(types="\n".join(gui_types), shown=PANEL_SHOWN, tabs="\n".join(tabs),
           heads="\n".join(sort_header(t) for t, _ in TABS if any(e["tab"] == t for e in panel_rows.values())),lists="\n".join(tab_lists(t) for t, _ in TABS),
           loads="\n".join(list_load(t) for t in LISTS),
           catrows="\n".join(cat_list(t) for t in LISTS if len(LISTS[t]["cats"]) > 1),
           root=HAS_ROOT, ov=OVERRIDE_ON, opm=OPM_ON, opm_x=OPM_X, empty=empty_tab("emp"), emp=tab_visible("emp")))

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
             ' ANP_TAB_NATIONS: "Nations"',
             ' ANP_TAB_NATIONS_TT: "Nations that were or might have been, with their own borders"',
             ' ANP_TAB_EMPIRES: "Empires"',
             ' ANP_TAB_EMPIRES_TT: "Great empires and their realms"',
             ' ANP_EMPIRES_SOON: "Empires are coming soon"',
             ' ANP_TAB_ALL_TAGS: "All Tags"',
             ' ANP_TAB_ALL_TAGS_TT: "Nations placed on their own releasable land, or, in Decentralised World, on one province to colonise from"',
             ' ANP_NO_COUNTRY: "Play as or observe a country to place nations."',
             ' ANP_EMPTY_LIST: "Nothing to place yet."',
             ' ANP_SORT_BY: "Sort by"', ' ANP_COL_NAME: "Name"', ' ANP_COL_TAG: "Tag"',
             ' ANP_COL_CULTURE: "Culture"', ' ANP_COL_RELIGION: "Religion"',
             ' ANP_STATES_TT: "States it is given land in, whole or in part"',
             ' ANP_STATUS_ON_MAP: "#g Tag in use#!"',
             ' ANP_STATUS_ON_MAP_OVERRIDE: "#r Tag in use#!"',
             ' ANP_OVERRIDE_MODE: "Enable tag override mode"',
             ' ANP_OVERRIDE_MODE_TT: "Lets you place a nation whose tag is already in use. The existing country keeps its land, power bloc, diplomacy and technology, and takes this nation\'s laws, technology and land as well, whoever holds it."',
             ' ANP_OPM_MODE: "Place as single province"',
             ' ANP_OPM_MODE_TT: "Places a nation on one province, its capital, instead of all its land: a one-province minor, to grow or colonise from."'] + panel_loc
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
rep.append("states, provinces, ~pops, claims), each twice: on its whole land (a potential nation's territory,")
rep.append("an All Tags nation's releasable land), then on one province, with Place as OPM (opm):")
for vid, e in panel_rows.items():
    tech = ("tier %d%s" % (e["v"]["tech_tier"], "+%d" % len(e["v"]["extra_technologies"])
                           if e["v"].get("extra_technologies") else "")) if e["v"].get("tech_tier") else "kind"
    for sfx, ld in e["lands"].items():
        rep.append("  %-18s %-4s %s  %-12s %-7s %-24s %s  %3d states %4d provinces  %s  %d claims" % (
            vid + (" opm" if sfx else ""), e["tab"], e["tag"], e["kind"], tech, ld["cap"], ld["cap_p"],
            len(ld["by_state"]), len(ld["provs"]), fmt_pop(ld["pop"]), len(ld["claims"])))
if all_tags_landless:
    rep.append("  No land in v3-all-tags-releasable, so placed on their one province either way: "
               + ", ".join(all_tags_landless))
if panel_no_flag:
    rep.append("  No flag drawn (a colour swatch instead; give a \"flag\" or run _tools/render_flags.py): "
               + ", ".join(panel_no_flag))
write("anp_generation_report.txt", "\n".join(rep) + "\n", bom=False)
print("\n".join(rep[:3]))
