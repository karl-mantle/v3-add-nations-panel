#!/usr/bin/env python3
"""
Add Nations Panel - generator for a Victoria 3 mod.

Reads the vanilla game files and writes the mod files.

Usage:
    python3 generate_nations_panel.py <path to Victoria 3/game> <path to mod folder>

Adds a "Nations" button under the Ledger that opens a side panel for placing nations, meant for
observers. Placed nations come in two kinds (their technology and laws are in nations.py):
  * recognised   - recognised centralised states (technology based on vanilla Great Britain)
  * unrecognised - unrecognised centralised states (technology based on vanilla Great Qing)
The panel lists POTENTIAL_NATIONS, placed with their own borders (taking that land whoever holds
it), and SINGLES, placed on one province with Frontier Colonisation to colonise from. It works on the vanilla map and on map mods that keep vanilla's states and provinces.
"""
import os, re, sys, glob, colorsys, hashlib, collections, shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nations import (KINDS, SINGLE_LAWS, SINGLE_REPUBLICS, SINGLE_SLAVERY_FROM_VANILLA,   # noqa: E402
                     SLAVERY_OVERRIDES, POTENTIAL_NATIONS, SINGLES)

# ----------------------------------------------------------------- settings
# "Embrace Prosperity" decision (placed nations and countries they release): a one-off boost that
# fades each year. Year N uses the year-1 values times (1 - PROSPERITY_DECAY) ** (N - 1).
PROSPERITY_YEARS = 15
PROSPERITY_DECAY = 0.10
PROSPERITY_MODIFIERS = {          # year-1 values
    "state_colony_growth_speed_mult": 1.5,     # +150% colonisation rate
    "state_standard_of_living_add": 10,        # +10 standard of living
    "country_minting_add": 1000,               # minting
}
GOV_ADMIN_LEVEL = 1               # admin building for placed nations whose kind has Bureaucracy
# An observer's scripted GUI commands are ignored, so for observers a row runs its spawn event from
# the console instead: first with no target (the console's own country), then on these tags in case
# that fails. The event ignores its target and checks the tag is still absent, so only one places it.
CONSOLE_FALLBACK_TAGS = ["GBR", "FRA", "RUS", "AUS", "PRU", "USA", "CHI", "TUR", "SPA", "JAP"]
# All Tags (SINGLES): while this global variable is set (Decentralised World sets it at game start) a
# single is placed on one province, to colonise from; otherwise on its land from the
# v3-all-tags-releasable mod's country_creation, read from this file (relative to the mod folder)
# when generating
ONE_PROVINCE_GLOBAL_VARIABLE = "decentralised_world"
ALL_TAGS_RELEASABLE_FILE = "../v3-all-tags-releasable/common/country_creation/00_releasable_countries.txt"
MOD_NAME = "Add Nations Panel"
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

# ---------------------------------------------------------------- claims (singles, added on spawn)
# Potential nations get only their entry's "claims". Singles claim their capital state, plus:
#  - culture-state releasables (no defined state list) and unions (major formables): every
#    homeland state of every primary culture;
#  - formables with a defined state list (e.g. England): those states.
def homeland_states(t):
    cults = set(defs[t]["cultures"])
    return [s for s, v in states.items() if cults & set(v["homeland"])]


def claim_targets(t, capital):
    """(the states tag t claims when it spawns, how they were chosen)"""
    fm = formation.get(t)
    if fm and fm["states"] and not fm["major"]:
        targets, basis = fm["states"], "defined formation states"
    else:
        targets, basis = homeland_states(t), "homelands of " + ", ".join(defs[t]["cultures"])
    return sorted(s for s in set(targets) | {capital} if s in states), basis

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

# ---------------------------------------------------------------- placed nations' setup
COUNTRY_TYPE = {"recognised": "recognized", "unrecognised": "unrecognized"}

# technologies and laws: what each law needs, so placed nations always get the technology their laws
# require (and every prerequisite of it)
tech_prereqs = {}                                 # tech -> its prerequisite techs (all needed)
for f in glob.glob(os.path.join(C, "technology", "technologies", "*.txt")):
    for k, b in blocks(strip_comments(read(f))):
        u = re.search(r"\bunlocking_technologies\s*=\s*\{([^}]*)\}", b)
        tech_prereqs[k] = u.group(1).split() if u else []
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


def kind_lines(kind, setup):
    """Effect lines giving a placed nation its kind's technology and country type, its laws, effects,
    and tax level. setup: a dict with "laws" and optionally "tax_level" and
    "technologies" (instead of the kind's list), e.g. a POTENTIAL_NATIONS entry. It also gets the
    technology its laws need, with every prerequisite."""
    c = KINDS[kind]
    techs = list(setup.get("technologies") or c["technologies"])
    laws = [l for l in setup["laws"] if l not in ("law_colonial_resettlement", "law_colonial_exploitation",
                                                  "law_no_colonial_affairs")]
    if "law_frontier_colonization" not in laws:
        laws.append("law_frontier_colonization")
    # the first technology unlocking each law, unless one of them is already there
    techs += [law_techs[l][0] for l in laws if law_techs.get(l) and not set(law_techs[l]) & set(techs)]
    techs = with_prereqs(techs)
    lines = ["set_country_type = %s" % COUNTRY_TYPE[kind]] + ["add_technology_researched = %s" % x for x in techs]
    lines += ["activate_law = law_type:%s" % l for l in laws]
    lines += ["%s = yes" % e for e in c["effects"]]
    tax = setup.get("tax_level", c.get("tax_level"))
    if tax:
        lines.append("set_tax_level = %s" % tax)
    lines.append("set_variable = anp_placed")   # unlocks the anp decisions; passed on to released countries
    return lines

# ---------------------------------------------------------------- decisions
# Prosperity modifiers: one static modifier per year, swapped yearly by the anp_prosperity_step on_action
prosperity_mods = []
for n in range(1, PROSPERITY_YEARS + 1):
    f = (1 - PROSPERITY_DECAY) ** (n - 1)
    body = "".join("\t%s = %s\n" % (k, round(v * f, 3)) for k, v in PROSPERITY_MODIFIERS.items())
    prosperity_mods.append("anp_prosperity_%d = {\n\ticon = gfx/interface/icons/timed_modifier_icons/modifier_flag_positive.dds\n%s}\n" % (n, body))
write("common/static_modifiers/zz_anp_static_modifiers.txt", "\n".join(prosperity_mods))

write("common/decisions/zz_anp_decisions.txt", """# Embrace Prosperity: once per country, PROSPERITY_YEARS years of fading bonuses
anp_embrace_prosperity_decision = {
	is_shown = {
		has_variable = anp_placed
		NOT = { has_variable = anp_prosperity_taken }
	}
	possible = {
		has_variable = anp_placed
	}
	when_taken = {
		set_variable = anp_prosperity_taken
		set_variable = { name = anp_prosperity_active years = %(years)d }
		set_variable = { name = anp_prosperity_year value = 1 }
		add_modifier = { name = anp_prosperity_1 days = 400 }
		trigger_event = { on_action = anp_prosperity_step years = 1 }
	}
	ai_chance = { value = 1000 }
}

# While prosperous: incorporate every owned state at once
anp_incorporate_states_decision = {
	is_shown = {
		has_variable = anp_prosperity_active
	}
	possible = {
		any_scope_state = { is_incorporated = no }
	}
	when_taken = {
		every_scope_state = {
			limit = { is_incorporated = no }
			set_state_type = incorporated
		}
	}
	ai_chance = { value = 1000 }
}

# Once per country: claim every state region that is a homeland of our primary cultures
anp_homeland_claims_decision = {
	is_shown = {
		has_variable = anp_placed
		NOT = { has_variable = anp_homeland_claims_taken }
	}
	possible = {
		has_variable = anp_placed
	}
	when_taken = {
		set_variable = anp_homeland_claims_taken
		every_state = {
			limit = {
				is_homeland_of_country_cultures = ROOT
				NOT = { owner = ROOT }
			}
			state_region = { add_claim = ROOT }
		}
	}
	ai_chance = { value = 1000 }
}
""" % {"years": PROSPERITY_YEARS})

step = ["anp_prosperity_step = {", "\teffect = {",
        "\t\tchange_variable = { name = anp_prosperity_year add = 1 }"]
step += ["\t\tif = { limit = { has_modifier = anp_prosperity_%d } remove_modifier = anp_prosperity_%d }" % (n, n)
         for n in range(1, PROSPERITY_YEARS + 1)]
step += ["\t\tif = { limit = { var:anp_prosperity_year = %d } add_modifier = { name = anp_prosperity_%d days = 400 } }" % (n, n)
         for n in range(2, PROSPERITY_YEARS + 1)]
step += ["\t\tif = {", "\t\t\tlimit = { var:anp_prosperity_year <= %d }" % PROSPERITY_YEARS,
         "\t\t\ttrigger_event = { on_action = anp_prosperity_step years = 1 }",
         "\t\t}", "\t\telse = { remove_variable = anp_prosperity_year }", "\t}", "}"]
released = "\n".join("%s = {\n\ton_actions = { anp_on_country_released }\n}" % k for k in (
    "on_country_released_as_independent", "on_country_released_as_own_subject",
    "on_country_released_as_overlord_subject", "on_country_released_as_company_subject"))
write("common/on_actions/zz_anp_on_actions.txt", released + """

# Root = releasing country, scope:target = released country.
# A country released by a placed (recognised or unrecognised) country, or one descended from it,
# gets the anp decisions. It starts with its own unused decisions.
anp_on_country_released = {
	effect = {
		if = {
			limit = { has_variable = anp_placed }
			scope:target ?= { set_variable = anp_placed }
		}
	}
}

""" + "\n".join(step) + "\n")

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

loc = ["l_english:"]
loc += [
    ' anp_embrace_prosperity_decision: "Embrace Prosperity"',
    ' anp_embrace_prosperity_decision_desc: "Throw open the granaries and the mints. For %d years our nation will grow and settle as never before, though the boom fades a little each year. This can only be done once."' % PROSPERITY_YEARS,
    ' anp_embrace_prosperity_decision_tooltip: "Grants %d years of Prosperity, weakening by %d%% each year."' % (PROSPERITY_YEARS, round(PROSPERITY_DECAY * 100)),
    ' anp_incorporate_states_decision: "Incorporate Our Lands"',
    ' anp_incorporate_states_decision_desc: "While prosperity lasts, we can bring all our unincorporated lands fully into the nation."',
    ' anp_incorporate_states_decision_tooltip: "All our unincorporated states become incorporated."',
    ' anp_homeland_claims_decision: "Claim Our Homelands"',
    ' anp_homeland_claims_decision_desc: "Declare that every homeland of our people belongs within our borders. This can only be done once."',
    ' anp_homeland_claims_decision_tooltip: "We gain a claim on every state that is a homeland of our primary cultures."',
]
loc += [' anp_prosperity_%d: "Prosperity (Year %d)"' % (n, n) for n in range(1, PROSPERITY_YEARS + 1)]
loc += [' anp_prosperity_%d_desc: "A boom of settlement and wealth, fading with each passing year."' % n for n in range(1, PROSPERITY_YEARS + 1)]
write("localization/english/anp_l_english.yml", "\n".join(loc) + "\n")

# ---------------------------------------------------------------- the spawn panel
# A button under the Ledger opens a panel with three tabs: Recognised and Unrecognised
# (POTENTIAL_NATIONS in nations.py, by kind) and Singles (SINGLES). Clicking a row runs that
# entry's scripted GUI, which fires a hidden event that creates the tag on its capital province and
# gives it the rest of its territory, whoever holds it (singles get just the one province). The GUI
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


# Singles' laws: SINGLE_LAWS by kind, with SINGLE_REPUBLICS' republic law instead of the governance
# law, and the slavery law from SLAVERY_OVERRIDES, else (SINGLE_SLAVERY_FROM_VANILLA) the tag's
# vanilla 1836 slavery law, else the law set's.
SLAVERY_LAWS = set(l for l, g in law_group.items() if g == "lawgroup_slavery")
vanilla_slavery = {}                              # tag -> its vanilla 1836 slavery law
for f in glob.glob(os.path.join(H, "countries", "*.txt")):
    src = strip_comments(read(f))
    heads = list(re.finditer(r"\bc:(\w+)\s*\??=\s*\{", src))
    for i, m in enumerate(heads):
        body = src[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(src)]
        sl = [l for l in re.findall(r"law_type:(\w+)", body) if l in SLAVERY_LAWS]
        if sl:
            vanilla_slavery[m.group(1)] = sl[0]
for _t, _l in list(SINGLE_REPUBLICS.items()) + list(SLAVERY_OVERRIDES.items()):
    assert _l in law_group, "nations.py: %s for %s is not a law" % (_l, _t)


def single_setup(tag, kind):
    s = SINGLE_LAWS[kind]
    laws = list(s["laws"])
    if tag in SINGLE_REPUBLICS:
        laws = [l for l in laws if l not in GOVERNANCE_LAWS] + [SINGLE_REPUBLICS[tag]]
        # subjecthood needs a monarchy: an unrecognised republic gets the recognised set's law instead
        laws = ["law_national_supremacy" if l == "law_subjecthood" else l for l in laws]
    slavery = SLAVERY_OVERRIDES.get(tag) or (SINGLE_SLAVERY_FROM_VANILLA and vanilla_slavery.get(tag))
    if slavery:
        laws = [l for l in laws if l not in SLAVERY_LAWS] + [slavery]
    return dict(s, laws=laws)


def single_province(v):
    """A single's one province: the given "province", else its own 1836 province in its capital state
    ("capital_state" or the vanilla capital), city hub first, else that state's first hub."""
    if v.get("province"):
        return [norm(v["province"])]
    s = v.get("capital_state") or defs[v["tag"]]["capital"]
    assert s in regions, "%s: capital state %s does not exist" % (v["id"], s)
    mine = vanilla_owned.get(v["tag"], [])
    cands = list(dict.fromkeys(regions[s]["hubs"] + regions[s]["provinces"]))
    return [next((p for p in cands if p in mine), cands[0])]


def territory(v):
    """The provinces a panel entry is given, in order."""
    spec, provs = v["territory"], []
    if spec.get("vanilla_1836"):
        assert spec["vanilla_1836"] in vanilla_owned, "%s: %s held no land in 1836" % (v["id"], spec["vanilla_1836"])
        provs += vanilla_owned[spec["vanilla_1836"]]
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


# All Tags land when Decentralised World is not loaded: the v3-all-tags-releasable mod's
# country_creation (provinces, states, or its cultures' homelands for use_culture_states)
all_tags_path = os.path.normpath(os.path.join(MOD, ALL_TAGS_RELEASABLE_FILE))
assert os.path.exists(all_tags_path), "v3-all-tags-releasable not found at %s (ALL_TAGS_RELEASABLE_FILE)" % all_tags_path
all_tags_land = {}       # tag -> provinces
for k, b in blocks(strip_comments(read(all_tags_path))):
    pv = re.search(r"\bprovinces\s*=\s*\{([^}]*)\}", b)
    sl = re.search(r"\bstates\s*=\s*\{([^}]*)\}", b)
    if pv:
        all_tags_land[k] = [norm(x) for x in pv.group(1).split()]
    elif sl:
        all_tags_land[k] = [p for s in sl.group(1).split() if s in regions for p in regions[s]["provinces"]]
    else:
        all_tags_land[k] = [p for s in homeland_states(k) for p in regions[s]["provinces"]]


def land(vid, v, tag, provs, single):
    """The land of one way of placing an entry: its provinces by state, capital state and province,
    rough 1836 population and the claims it gets"""
    provs = [p for p in dict.fromkeys(provs) if p in prov_state]
    assert provs, "%s has no land" % vid
    by_state = collections.OrderedDict()
    for p in provs:
        by_state.setdefault(prov_state[p], []).append(p)
    cap = v.get("capital_state") or defs[tag]["capital"]
    if cap not in by_state:
        assert single or not v.get("capital_state"), "%s: capital_state %s is outside its territory" % (vid, cap)
        cap = max(by_state, key=lambda s: len(by_state[s]))
    cap_p = next(p for p in regions[cap]["hubs"] + by_state[cap] if p in by_state[cap])
    if v.get("capital_province"):           # e.g. Venice instead of its state's city hub, Verona
        cap_p = norm(v["capital_province"])
        assert cap_p in by_state[cap], "%s: capital_province is not in its capital state" % vid
    if single and len(provs) == 1:
        cap_p = provs[0]
    pop = sum(sum(state_culture_pops[s].values()) * len(ps) / len(regions[s]["provinces"])
              for s, ps in by_state.items())
    # singles claim their capital and homelands; potential nations only their own historical
    # claims ("claims": [state, ...])
    claims = claim_targets(tag, cap)[0] if single else sorted(v.get("claims", []))
    bad = [s for s in claims if s not in states]
    assert not bad, "%s: no such claimed state %s" % (vid, bad)
    return dict(provs=provs, by_state=by_state, cap=cap, cap_p=cap_p, pop=pop, claims=claims)


# tabs: Historical and Fantasy (POTENTIAL_NATIONS, by "fantasy"), Empires (nothing yet) and All Tags
# (SINGLES). A row has one way of being placed ("lands"), except an All Tags row, which has two: on
# one province while ONE_PROVINCE_GLOBAL_VARIABLE is set ("" ), else on its releasable land ("_rel").
panel_rows = collections.OrderedDict()     # id -> row data
for group, entries in (("potential", POTENTIAL_NATIONS), ("single", SINGLES)):
    for v in entries:
        vid, tag, kind = v["id"], v["tag"], v.get("kind")
        single = group == "single"
        assert re.match(r"^\w+$", vid) and vid not in panel_rows, "panel id %r is bad or used twice" % vid
        assert tag in defs, "%s: %s is not a vanilla tag" % (vid, tag)
        if single and not kind:      # singles are what vanilla makes them (country_type)
            kind = "recognised" if defs[tag]["type"] in ("recognized", "colonial") else "unrecognised"
        assert kind in ("recognised", "unrecognised"), "%s: kind must be recognised or unrecognised" % vid
        assert v.get("subtitle") or single, "%s: give a subtitle" % vid   # singles show their state
        tab = "all" if single else ("fant" if v.get("fantasy") else "hist")
        setup = single_setup(tag, kind) if single else v
        assert setup.get("laws"), "%s: give its laws" % vid
        check_laws(vid, setup["laws"])
        if v.get("overlord"):
            assert v["overlord"] in defs, "%s: overlord %s is not a vanilla tag" % (vid, v["overlord"])
        if v.get("overlord_subject_of"):
            assert v.get("overlord"), "%s: overlord_subject_of needs an overlord" % vid
            assert v["overlord_subject_of"] in defs, "%s: %s is not a vanilla tag" % (vid, v["overlord_subject_of"])
        if single:
            assert tag in all_tags_land, "%s: %s is not in v3-all-tags-releasable" % (vid, tag)
            one = single_province(v)
            lands = collections.OrderedDict([("", land(vid, v, tag, one, True)),
                                             ("_rel", land(vid, v, tag, all_tags_land[tag], True))])
        else:
            lands = collections.OrderedDict([("", land(vid, v, tag, territory(v), False))])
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
# anp_one_province tells the rows of All Tags which of their two lands they will get.
sgui, panel_events = ["""anp_one_province = {
	scope = country
	is_shown = {
		has_global_variable = %s
	}
}
""" % ONE_PROVINCE_GLOBAL_VARIABLE], ["namespace = anp_panel", ""]
for vid, e in panel_rows.items():
    on = kind_lines(e["kind"], e["setup"])
    if "tech_bureaucracy" in KINDS[e["kind"]]["technologies"]:
        on.append("capital = { create_building = { building = building_government_administration level = %d } }"
                  % GOV_ADMIN_LEVEL)
    on += ["set_variable = %s" % x for x in e["v"].get("variables", [])]   # e.g. for a dynamic name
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
    if src:
        need += "\n\t\tNOT = { exists = c:%s }" % src
    if ov:
        on.append("c:%s = { create_diplomatic_pact = { country = scope:anp_spawned type = %s } }"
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

    if len(e["lands"]) == 1:
        body = "\n".join("\t\t\t" + l for l in create(e["lands"][""]))
    else:                               # All Tags: one province under ONE_PROVINCE_GLOBAL_VARIABLE
        body = "\t\t\tif = {\n\t\t\t\tlimit = { has_global_variable = %s }\n%s\n\t\t\t}\n\t\t\telse = {\n%s\n\t\t\t}" % (
            ONE_PROVINCE_GLOBAL_VARIABLE, "\n".join("\t\t\t\t" + l for l in create(e["lands"][""])),
            "\n".join("\t\t\t\t" + l for l in create(e["lands"]["_rel"])))
    e["event"] = "anp_panel.%d" % len(sgui)
    sgui.append("""anp_spawn_%s = {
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
""" % (vid, e["tag"], e["tag"], need, e["event"]))
    panel_events.append("""%s = {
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
""" % (e["event"], e["tag"], need.replace("\n\t\t", "\n\t\t\t\t"), body))
write("common/scripted_guis/zz_anp_spawn_sguis.txt", "\n".join(sgui))
write("events/anp_panel_spawn_events.txt", "\n".join(panel_events))

# The panel is a vanilla side panel: a default_block_window (block_windows.gui: vanilla's width,
# header, back and close buttons, frame and animations) placed among the vanilla panels in
# ingame_hud.gui's panel row. Rows look like the Ledger's country entries: flag (with vanilla's
# cloth overlay and dark rank frame), name in bold with its subtitle under it, and the state count on
# the right. The tooltip has the rest.
ROW_W = 530                          # vanilla's @panel_width is 540
ROOT = "GetMetaPlayer.GetPlayedOrObservedCountry"
HAS_ROOT = ROOT + ".IsValid"
SG = "GetScriptedGui('anp_spawn_%s').%s( GuiScope.SetRoot( " + ROOT + ".MakeScope ).End )"
ONE_PROVINCE = "GetScriptedGui('anp_one_province').IsShown( GuiScope.SetRoot( " + ROOT + ".MakeScope ).End )"
LAND_SHOWN = {"": ONE_PROVINCE, "_rel": "Not(%s)" % ONE_PROVINCE}
SORTS = [("name", "ANP_COL_NAME", lambda e: e["v"]["name"].lower()),
         ("tag", "ANP_COL_TAG", lambda e: e["tag"]),
         ("culture", "ANP_COL_CULTURE", lambda e: ", ".join(loc_text(c) for c in e["cults"]).lower()),
         ("religion", "ANP_COL_RELIGION", lambda e: loc_text(e["rel"] or "").lower())]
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
    """make(suffix, land, visible) for each of the row's lands; visible is None for a row with one"""
    if len(e["lands"]) == 1:
        return [make("", e["lands"][""], None)]
    return [make(sfx, ld, LAND_SHOWN[sfx]) for sfx, ld in e["lands"].items()]


def vis(cond, base=None):
    """a visible = line for the And of the conditions given"""
    cs = [c for c in (base, cond) if c]
    if not cs:
        return ""
    return 'visible = "[%s]"' % (cs[0] if len(cs) == 1 else "And(%s)" % ", ".join(cs))


gui_types, panel_loc, panel_no_flag = [], [], []
for vid, e in panel_rows.items():
    r, g, b = (int(x) / 255.0 for x in e["rgb"].split())
    # An observer's scripted GUI commands are ignored, so for observers the button runs the console
    # instead: the hidden event with no target, then on CONSOLE_FALLBACK_TAGS in case that fails;
    # the event ignores its target and checks again, so only the first one that runs places it.
    console = ";".join(["event %s" % e["event"]] + ["event %s %s" % (e["event"], t) for t in CONSOLE_FALLBACK_TAGS])
    # The flag: the UI cannot draw a non-existent tag's flag, so _tools/render_flags.py draws each
    # entry's vanilla coat of arms into gfx/interface/anp_flags/<id>.dds; without one, a swatch of
    # the tag's map colour.
    flag_file = "gfx/interface/anp_flags/%s.dds" % vid
    if os.path.exists(os.path.join(MOD, flag_file)):
        flag = 'texture = "%s"\n\t\t\t\tusing = flag_overlay' % flag_file
    else:
        flag = 'texture = "gfx/interface/colors/white.dds"\n\t\t\t\tcolor = { %.3f %.3f %.3f 1 }' % (r, g, b)
        panel_no_flag.append(vid)
    valid, exe, shown = SG % (vid, "IsValid"), SG % (vid, "Execute"), SG % (vid, "IsShown")
    # Observing nothing, there is no country to run the scripted GUI's checks for, so the rows are
    # hidden (the tab shows a note instead). An All Tags row has its buttons (each with the tooltip of
    # its land), its capital and its state count twice, one of each shown for the land it will get.
    buttons = "".join(per_land(e, lambda sfx, ld, c: """		button = {
			using = clean_button
			size = { 100%% 100%% }
			%(vp)s
			enabled = "[%(valid)s]"
			onclick = "[%(exe)s]"
			tooltipwidget = {
				anp_tooltip_%(id)s%(sfx)s = {}
			}
		}
		button = {
			using = clean_button
			size = { 100%% 100%% }
			%(vo)s
			enabled = "[%(valid)s]"
			onclick = "[ExecuteConsoleCommands('%(console)s')]"
			tooltipwidget = {
				anp_tooltip_%(id)s%(sfx)s = {}
			}
		}
""" % dict(id=vid, sfx=sfx, valid=valid, exe=exe, console=console,
           vp=vis(c, "Not(GetMetaPlayer.IsObserver)"), vo=vis(c, "And(GetMetaPlayer.IsObserver, %s)" % HAS_ROOT))))
    # singles show their state like the rank under a name in Diplomacy's Release Subject tab (plain
    # text); potential nations their subtitle, in the weak style
    subs = "".join(per_land(e, lambda sfx, ld, c: """		textbox = {
			position = { 80 29 }
			size = { 360 20 }
			align = nobaseline
			elide = right
			%(style)s
			%(v)s
			alwaystransparent = yes
			text = "anp_pn_%(id)s_sub%(sfx)s"
		}
""" % dict(id=vid, sfx=sfx, v=vis(c), style="" if e["group"] == "single" else 'default_format = "#weak"')))
    counts = "".join(per_land(e, lambda sfx, ld, c: """		textbox = {
			position = { -12 6 }
			parentanchor = right
			size = { 80 24 }
			align = right|nobaseline
			using = fontsize_large
			default_format = "#bold"
			%(v)s
			alwaystransparent = yes
			raw_text = "%(n)d"
			tooltip = "ANP_STATES_TT"
		}
""" % dict(n=len(ld["by_state"]), v=vis(c))))
    gui_types.append("""	type anp_row_%(id)s = widget {
		size = { %(w)d 56 }
%(buttons)s		widget = {
			position = { 10 0 }
			parentanchor = vcenter
			size = { 57 38 }
			alwaystransparent = yes
			icon = {
				size = { 100%% 100%% }
				%(flag)s
				alwaystransparent = yes
			}
			%(frame_row)s
		}
		textbox = {
			position = { 80 6 }
			size = { 360 24 }
			align = nobaseline
			elide = right
			using = fontsize_large
			default_format = "#bold"
			alwaystransparent = yes
			text = "anp_pn_%(id)s"
		}
%(subs)s%(counts)s		widget = {
			position = { -12 29 }
			parentanchor = right
			size = { 80 20 }
			visible = "[%(root)s]"
			alwaystransparent = yes
			textbox = {
				size = { 100%% 100%% }
				align = right|nobaseline
				alwaystransparent = yes
				visible = "[Not(%(shown)s)]"
				text = "ANP_STATUS_ON_MAP"
			}
		}
	}
""" % dict(id=vid, w=ROW_W, buttons=buttons, subs=subs, counts=counts, shown=shown, root=HAS_ROOT,
           flag=flag, frame_row=FLAG_FRAME % (74, 55)))
    # its tooltip, laid out like vanilla's country tooltip (FancyTooltipWidgetType): flag, name and tag
    # in a header tinted with its map colour; government, cultures, religion, capital, states and
    # provinces (game concepts, hoverable); then, for potential nations, a divider, its subtitle and
    # its description. An All Tags row has one per land.
    tt_flag = flag + "\n\t\t\t\t" + FLAG_FRAME % (62, 46)
    laws = e["setup"]["laws"]
    gov = next((l for l in laws if l in GOVERNANCE_LAWS), "law_monarchy")
    power = next((l for l in laws if l in POWER_LAWS), None)
    concept = lambda key, label: "[Concept('%s', '%s')]" % (key, label)    # a hoverable game concept
    panel_loc += [
        ' anp_pn_%s: "%s"' % (vid, e["v"]["name"]),
        ' anp_pn_%s_tag: "#regular_size;bold;white %s#!"' % (vid, e["tag"]),    # bigger, bold and light
        ' anp_pn_%s_desc: "%s"' % (vid, e["v"].get("description", "").replace('"', "'")),
    ]
    for sfx, ld in e["lands"].items():
        gui_types.append("""	type anp_tooltip_%(id)s%(sfx)s = FancyTooltipWidgetType {
		blockoverride "name" {
			text = "anp_pn_%(id)s"
		}
		blockoverride "type" {
			text = "anp_pn_%(id)s_tag"
		}
		blockoverride "color" {
			color = { %(r).3f %(g).3f %(b).3f 1 }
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
				%(flag)s
			}
		}
		blockoverride "tooltip_content_before" {}
		blockoverride "text" {
			text = "anp_pn_%(id)s_tt%(sfx)s"
		}
		blockoverride "tooltip_content_after" {%(after)s}
	}
""" % dict(id=vid, sfx=sfx, r=r, g=g, b=b, flag=tt_flag,
           after="" if e["group"] == "single" else """
			tooltip_divider = {}
			textbox = {
				autoresize = yes
				align = left|nobaseline
				using = fontsize_large
				default_format = "#bold"
				text = "anp_pn_%(id)s_sub"
			}
			textbox = {
				autoresize = yes
				multiline = yes
				maximumsize = { 400 -1 }
				margin_top = 4
				align = left|nobaseline
				text = "anp_pn_%(id)s_desc"
			}
		""" % dict(id=vid)))
        panel_loc += [
            ' anp_pn_%s_sub%s: "%s"' % (vid, sfx, "$%s$" % ld["cap"] if e["group"] == "single"   # singles: their state
                                        else e["v"]["subtitle"].replace('"', "'")),
            # laws, cultures, religion (with its icon) and capital as the game's own objects, so each is
            # hoverable like in vanilla tooltips; "Government" shows its governance law with its
            # distribution of power law in brackets (the game picks the government type, e.g.
            # Kaiserreich, from these and more)
            ' anp_pn_%s_tt%s: "%s%s: #v %s#!%s\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %s#!\\n%s: #v %d#!\\n%s: #v %d#!%s"'
            % (vid, sfx,
               # potential nations' expected rank on top, written like vanilla's country tooltip
               "" if e["group"] == "single" else "[concept_rank]: #variable $%s$#!\\n\\n" % expected_rank(e),
               concept("concept_government_type", "Government"), "[GetLawType('%s').GetName]" % gov,
               " (#v [GetLawType('%s').GetName]#!)" % power if power else "",
               concept("concept_culture", "Cultures"), ", ".join("[GetCulture('%s').GetName]" % c for c in e["cults"]),
               concept("concept_religion", "Religion"), "[GetReligion('%s').GetName]" % e["rel"] if e["rel"] else "-",
               concept("concept_capital_state", "Capital"), "[GetStateRegion('%s').GetName]" % ld["cap"],
               concept("concept_state", "States"), len(ld["by_state"]),
               concept("concept_province", "Provinces"), len(ld["provs"]),
               ("\\n\\n#r Needs $%s$ on the map%s#!, and becomes its %s." % (
                   e["v"]["overlord"],
                   (" as $%s$'s subject" % e["v"]["overlord_subject_of"]) if e["v"].get("overlord_subject_of") else "",
                   concept("concept_subject", e["v"].get("subject_type", "protectorate").replace("_", " "))))
               if e["v"].get("overlord") else ""),
        ]


def sort_var_is(var, val, default):
    c = "GetVariableSystem.HasValue('%s', '%s')" % (var, val)
    return "Or(%s, Not(GetVariableSystem.Exists('%s')))" % (c, var) if default else c


# tabs: Historical (POTENTIAL_NATIONS, the default), Fantasy (those with "fantasy"), Empires
# (nothing yet: it shows ANP_EMPIRES_SOON) and All Tags (SINGLES)
TABS = [("hist", "ANP_TAB_HISTORICAL"), ("fant", "ANP_TAB_FANTASY"), ("emp", "ANP_TAB_EMPIRES"),
        ("all", "ANP_TAB_ALL_TAGS")]


def tab_visible(t):
    if t == TABS[0][0]:
        # the GUI's Or takes exactly two arguments, so the others are nested: Or(a, Or(b, c))
        others = ["GetVariableSystem.HasValue('anp_spawn_tab', '%s')" % o for o, _ in TABS[1:]]
        cond = others[-1]
        for c in reversed(others[:-1]):
            cond = "Or(%s, %s)" % (c, cond)
        return "Not(%s)" % cond
    return "GetVariableSystem.HasValue('anp_spawn_tab', '%s')" % t


def sort_header(tab):
    """One line of sort buttons (SORTS); clicking the shown one again reverses it."""
    var, cells = "anp_%s_sort" % tab, []
    for key, label, keyf in SORTS:
        asc, desc = "%s_asc" % key, "%s_desc" % key
        on_asc = sort_var_is(var, asc, key == "name")
        sel = "Or(%s, GetVariableSystem.HasValue('%s', '%s'))" % (on_asc, var, desc)
        btn = ('\t\t\t\t\t\tsort_button = {\n\t\t\t\t\t\t\tsize = { 100%% 100%% }\n\t\t\t\t\t\t\ttext = "%s"\n'
               '\t\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t\tonclick = "[GetVariableSystem.Set( \'%s\', \'%s\' )]"\n'
               '\t\t\t\t\t\t\tblockoverride "selected_visibility" {\n\t\t\t\t\t\t\t\tvisible = "[%s]"\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}')
        cells.append("\t\t\t\t\twidget = {\n\t\t\t\t\t\tsize = { 100 30 }\n%s\n%s\n\t\t\t\t\t}" % (
            btn % (label, on_asc, var, desc, sel), btn % (label, "Not(%s)" % on_asc, var, asc, sel)))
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


def tab_lists(tab):
    """The pre-sorted row lists of one tab; the sort header picks which is shown."""
    var, rows = "anp_%s_sort" % tab, [e for e in panel_rows.items() if e[1]["tab"] == tab]
    lists = []
    for key, label, keyf in SORTS:
        for d in ("asc", "desc"):
            order = sorted(rows, key=lambda kv: kv[1]["v"]["name"].lower())
            order = sorted(order, key=lambda kv: keyf(kv[1]), reverse=(d == "desc"))
            lists.append("\t\t\t\t\tflowcontainer = {\n\t\t\t\t\t\tdirection = vertical\n\t\t\t\t\t\tvisible = \"[%s]\"\n\t\t\t\t\t\tspacing = 2\n%s\n\t\t\t\t\t}" % (
                sort_var_is(var, "%s_%s" % (key, d), key == "name" and d == "asc"),
                "\n".join("\t\t\t\t\t\tanp_row_%s = {}" % vid for vid, _ in order)))
    if not rows:
        lists.append('\t\t\t\t\ttextbox = {\n\t\t\t\t\t\tsize = { 500 40 }\n\t\t\t\t\t\talign = hcenter|nobaseline\n'
                     '\t\t\t\t\t\ttext = "%s"\n\t\t\t\t\t}' % ("ANP_EMPIRES_SOON" if tab == "emp" else "ANP_EMPTY_LIST"))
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


tabs = []
for n, (t, label) in enumerate(TABS):
    pos = ("first", "second", "third", "fourth")[n]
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
		}

		# vanilla's scroll area asks for its content's height, which with many rows is taller than the
		# screen; this one asks for none and takes the height left under the header, scrolling the rest
		blockoverride "entire_scrollarea" {
			scrollarea = {
				name = "default_block_window_scrollarea"
				size = { 554 0 }
				layoutpolicy_vertical = expanding
				layoutpolicy_horizontal = preferred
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
		}
	}
}
""" % dict(types="\n".join(gui_types), shown=PANEL_SHOWN, tabs="\n".join(tabs),
           heads="\n".join(sort_header(t) for t, _ in TABS if any(e["tab"] == t for e in panel_rows.values())),lists="\n".join(tab_lists(t) for t, _ in TABS),
           root=HAS_ROOT))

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
             ' ANP_TAB_HISTORICAL: "Historical"',
             ' ANP_TAB_HISTORICAL_TT: "Nations that existed, with their own borders"',
             ' ANP_TAB_FANTASY: "Fantasy"',
             ' ANP_TAB_FANTASY_TT: "Nations that never were, with their own borders"',
             ' ANP_TAB_EMPIRES: "Empires"',
             ' ANP_TAB_EMPIRES_TT: "Great empires and their realms"',
             ' ANP_EMPIRES_SOON: "Empires are coming soon."',
             ' ANP_TAB_ALL_TAGS: "All Tags"',
             ' ANP_TAB_ALL_TAGS_TT: "Nations placed on their own releasable land, or, in Decentralised World, on one province to colonise from"',
             ' ANP_NO_COUNTRY: "Play as or observe a country to place nations."',
             ' ANP_EMPTY_LIST: "Nothing to place yet."',
             ' ANP_SORT_BY: "Sort by"', ' ANP_COL_NAME: "Name"', ' ANP_COL_TAG: "Tag"',
             ' ANP_COL_CULTURE: "Culture"', ' ANP_COL_RELIGION: "Religion"',
             ' ANP_STATES_TT: "States it is given land in, whole or in part"',
             ' ANP_STATUS_ON_MAP: "#g Placed#!"'] + panel_loc
write("localization/english/anp_panel_l_english.yml", "\n".join(panel_loc) + "\n")

write(".metadata/metadata.json", """{
  "name": "%s",
  "id": "",
  "version": "1.0.0",
  "supported_game_version": "%s",
  "short_description": "A Nations button under the Ledger opens a panel to place recognised and unrecognised nations, with their own borders or on a single province with Frontier Colonisation. Meant for observers.",
  "tags": [],
  "relationships": [],
  "game_custom_data": {
    "multiplayer_synchronized": true
  }
}
""" % (MOD_NAME, SUPPORTED_VERSION), bom=False)

# ---------------------------------------------------------------- report
rep = ["Add Nations Panel - generation report", ""]
rep.append("Placed from the panel: %d potential nations, %d singles" % (len(POTENTIAL_NATIONS), len(SINGLES)))
rep.append("")
rep.append("Panel rows (id, tab, tag, kind, capital, capital province, states, provinces, ~pops, claims);")
rep.append("All Tags rows twice: on one province (%s set), then on their releasable land (rel):"
           % ONE_PROVINCE_GLOBAL_VARIABLE)
for vid, e in panel_rows.items():
    for sfx, ld in e["lands"].items():
        rep.append("  %-18s %-4s %s  %-12s %-24s %s  %3d states %4d provinces  %s  %d claims" % (
            vid + (" rel" if sfx else ""), e["tab"], e["tag"], e["kind"], ld["cap"], ld["cap_p"],
            len(ld["by_state"]), len(ld["provs"]), fmt_pop(ld["pop"]), len(ld["claims"])))
if panel_no_flag:
    rep.append("  No flag drawn (a colour swatch instead; give a \"flag\" or run _tools/render_flags.py): "
               + ", ".join(panel_no_flag))
write("anp_generation_report.txt", "\n".join(rep) + "\n", bom=False)
print("\n".join(rep[:3]))
