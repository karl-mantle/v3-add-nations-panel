"""
The nations the panel can place, and each kind's technology and laws.
Edit these lists, then rerun _tools/render_flags.py (if panel entries changed) and the generator.

  recognised    - recognised centralised states (All Tags nations' technology based on vanilla Great Britain)
  unrecognised  - unrecognised centralised states (All Tags nations' technology based on vanilla Great Qing,
                  about half as much)

The panel, opened by the button under the Ledger, is meant for observers. It places the
POTENTIAL_NATIONS (with their own borders) and the ALL_TAGS (on their releasable land from the
v3-all-tags-releasable mod, copied to _tools/all_tags_releasable.txt, or _tools/anp_releasable.txt for the
mod's own tags). The All Tags page's options (Status, Territory, Government, Subject) change how an All Tags
nation is placed, e.g. on one province with Territory on Capital province; potential nations always take
their whole land.

"technologies": every technology an All Tags nation of that kind gets when it is placed. Potential nations
        give a vanilla tier instead ("tech_tier", below).
"laws": the law in each law group (one per group; the comment names the group). A group left out
        keeps the game's default. Potential nations give their own laws; All Tags nations use ALL_TAGS_LAWS.
"effects": extra vanilla scripted effects run when placed.
"tax_level": very_low / low / medium / high / very_high, or None for the game default.
"""

# Laws of All Tags nations, by kind (potential nations give their own laws). ALL_TAGS_REPUBLICS and the slavery
# rules below adjust them per tag.
ALL_TAGS_LAWS = {
    "recognised": {"laws": [
        "law_professional_army",             # army_model
        "law_appointed_bureaucrats",         # bureaucracy
        "law_freedom_of_conscience",         # church_and_state
        "law_national_supremacy",            # citizenship
        "law_wealth_voting",                 # distribution_of_power
        "law_interventionism",               # economic_system
        "law_religious_schools",             # education_system
        "law_right_of_assembly",             # free_speech
        "law_monarchy",                      # governance_principles
        "law_charitable_health_system",      # health_system
        "law_anti_strike_laws",              # labour_associations
        "law_tenant_farmers",                # land_reform
        "law_migration_controls",            # migration
        "law_professional_navy",             # navy_model
        "law_dedicated_police",              # policing
        "law_women_own_property",            # rights_of_women
        "law_per_capita_based_taxation",     # taxation
        "law_protectionism",                 # trade_policy
        "law_poor_laws",                     # welfare
        "law_slavery_banned",                # slavery
    ]},
    "unrecognised": {"laws": [
        "law_appointed_bureaucrats",         # bureaucracy
        "law_freedom_of_conscience",         # church_and_state
        "law_subjecthood",                   # citizenship
        "law_autocracy",                     # distribution_of_power
        "law_traditionalism",                # economic_system
        "law_censorship",                    # free_speech
        "law_monarchy",                      # governance_principles
        "law_serfdom",                       # land_reform
        "law_closed_borders",                # migration
        "law_land_based_taxation",           # taxation
        "law_canton_system",                 # trade_policy
    ]},
    # vanilla's effect_starting_politics_traditional for a decentralized country (an Islamic one gets People
    # of the Book instead of State Religion); each tag's own 1836 laws (debt slavery, elder councils...)
    # replace these law by law group, as vanilla's history does
    "decentralised": {"laws": [
        "law_peasant_levies",                # army_model
        "law_hereditary_bureaucrats",        # bureaucracy
        "law_state_religion",                # church_and_state
        "law_subjecthood",                   # citizenship
        "law_autocracy",                     # distribution_of_power
        "law_traditionalism",                # economic_system
        "law_right_of_assembly",             # free_speech
        "law_chiefdom",                      # governance_principles
        "law_serfdom",                       # land_reform
        "law_closed_borders",                # migration
        "law_consumption_based_taxation",    # taxation
        "law_isolationism",                  # trade_policy
        "law_no_workers_rights",             # labor_rights
        "law_guild_system",                  # labour_associations
    ]},
}

# All Tags nations of these tags are republics, not monarchies: the law replaces their law set's governance law.
# Seeded with every vanilla 1836 republic; add any tag a monarchy makes no sense for.
ALL_TAGS_REPUBLICS = {
    "ARG": "law_presidential_republic",
    "ATL": "law_presidential_republic",
    "BHT": "law_parliamentary_republic",
    "BHU": "law_presidential_republic",
    "BOL": "law_presidential_republic",
    "BRE": "law_presidential_republic",
    "CAU": "law_parliamentary_republic",
    "CHL": "law_presidential_republic",
    "CIR": "law_parliamentary_republic",
    "CLM": "law_presidential_republic",
    "CSA": "law_presidential_republic",
    "ECU": "law_presidential_republic",
    "EZO": "law_presidential_republic",
    "FND": "law_presidential_republic",
    "FRM": "law_presidential_republic",
    "FSA": "law_presidential_republic",
    "GCO": "law_presidential_republic",
    "GEN": "law_parliamentary_republic",
    "HAI": "law_presidential_republic",
    "HAM": "law_presidential_republic",
    "IDN": "law_presidential_republic",
    "IDS": "law_parliamentary_republic",
    "ION": "law_presidential_republic",
    "IQU": "law_presidential_republic",
    "KAU": "law_parliamentary_republic",
    "KRA": "law_presidential_republic",
    "LAN": "law_presidential_republic",
    "LIB": "law_presidential_republic",
    "LUB": "law_presidential_republic",
    "MEX": "law_presidential_republic",
    "NPU": "law_presidential_republic",
    "ORA": "law_presidential_republic",
    "ORG": "law_presidential_republic",
    "PAK": "law_parliamentary_republic",
    "PBC": "law_presidential_republic",
    "PLT": "law_presidential_republic",
    "PNI": "law_presidential_republic",
    "PRA": "law_presidential_republic",
    "PRG": "law_presidential_republic",
    "SAA": "law_parliamentary_republic",
    "SEQ": "law_presidential_republic",
    "SPU": "law_presidential_republic",
    "SWI": "law_parliamentary_republic",
    "TEX": "law_presidential_republic",
    "TRN": "law_presidential_republic",
    "UCA": "law_presidential_republic",
    "URU": "law_presidential_republic",
    "USA": "law_presidential_republic",
    "VNZ": "law_presidential_republic",
    "VRM": "law_presidential_republic",
}

# All Tags nations' slavery law: their tag's vanilla 1836 slavery law when vanilla sets one (about 250 tags,
# from slave trade to banned), else their law set's. SLAVERY_OVERRIDES wins over both
# (tag -> law_slave_trade / law_legacy_slavery / law_debt_slavery / law_slavery_banned).
ALL_TAGS_SLAVERY_FROM_VANILLA = True
SLAVERY_OVERRIDES = {
}

KINDS = {
    "recognised": {
        "technologies": [
            # era_1
            "academia",
            "admiralty",
            "army_reserves",
            "artillery",
            "banking",
            "centralization",
            "colonization",
            "cotton_gin",
            "currency_standards",
            "democracy",
            "distillation",
            "drydocks",
            "empiricism",
            "enclosure",
            "gunsmithing",
            "international_relations",
            "international_trade",
            "lathe",
            "law_enforcement",
            "line_infantry",
            "mandatory_service",
            "manufacturies",
            "mass_communication",
            "medical_degrees",
            "military_drill",
            "napoleonic_warfare",
            "navigation",
            "paddle_steamer",
            "prospecting",
            "rationalism",
            "romanticism",
            "sericulture",
            "shaft_mining",
            "standing_army",
            "steelworking",
            "stock_exchange",
            "tech_bureaucracy",
            "urban_planning",
            "urbanization",
            # era_2
            "atmospheric_engine",
            "central_archives",
            "central_banking",
            "corporate_charters",
            "dialectics",
            "egalitarianism",
            "general_staff",
            "intensive_agriculture",
            "joint_stock_companies",
            "labor_movement",
            "mechanical_tools",
            "percussion_cap",
            "power_of_the_purse",
            "railways",
            "screw_frigate",
        ],
        "effects": [],
        "tax_level": "medium",
    },
    "unrecognised": {
        "technologies": [
            # era_1
            "academia",
            "admiralty",
            "artillery",
            "centralization",
            "colonization",
            "democracy",
            "distillation",
            "drydocks",
            "enclosure",
            "gunsmithing",
            "international_relations",
            "international_trade",
            "law_enforcement",
            "manufacturies",
            "military_drill",
            "navigation",
            "prospecting",
            "rationalism",
            "sericulture",
            "shaft_mining",
            "standing_army",
            "steelworking",
            "tech_bureaucracy",
            "urban_planning",
            "urbanization",
        ],
        "effects": [],
        "tax_level": "low",
    },
    # All Tags nations that vanilla's 1836 start has as decentralised (country_type = decentralized and
    # holding land in 1836): placed as decentralised, as vanilla has them, with their own vanilla tier
    # (6 or 7 for most) instead of a list here. A decentralised tag absent in 1836 is unrecognised.
    "decentralised": {
        "technologies": [],
        "effects": [],
    },
}

# The Illyrian Provinces of 1809: Carniola, Gorizia, Trieste and Istria, Croatia south of the Sava, Dalmatia with
# Ragusa, and Kotor, plus Upper Carinthia (Villach) and, from 1810, East Tyrol (Lienz). Austria kept Lower Styria
# (Ptuj, Maribor) and Croatia north of the Sava (Zagreb, Varazdin).
ILLYRIAN_STATES = ["STATE_ISTRIA", "STATE_DALMATIA"]
ILLYRIAN_PROVINCES = [
    "x44F127", "xB0E040", "x792B8A",                          # Slovenia's Ljubljana and Novo Mesto, not Ptuj
    "xF021C0", "xB39050", "xB339EC", "x71A0C0", "x70DF00", "x6D8BC6",   # Croatia south of the Sava: Karlovac, Sisak
    "xB4D292",                                                # Styria's Upper Carinthia (Villach)
    "xF0E0C0",                                                # Tyrol's Lienz
    "x90A0E0",                                                # Montenegro's Cattaro (Kotor)
]

# ---------------------------------------------------------------- the spawn panel
# The mod's own dynamic names (vanilla's common/dynamic_country_names), by tag. The generator writes them
# with the tag's vanilla names (common/dynamic_country_names/zz_anp_dynamic_country_names.txt) and their
# names and adjectives (localization/english/anp_dynamic_names_l_english.yml). "trigger" is vanilla
# script, as in vanilla's file. An optional "flag" (a coat of arms) is flown whenever the trigger holds;
# or "flag_of" (a tag) flies that country's own flag, as its laws give it (the generator copies its vanilla
# flag definitions with their triggers tested on it: the Malvinas and Guayana Esequiba fly their overlord's).
DYNAMIC_NAMES = {
    "LIV": [
        # the user's rules: a theocratic Livonia is the Livonian Order, Germany's subject Livland, and
        # Russia's subject the Governorate of Livonia (the Russian Empire's Livland governorate; the
        # user had suggested Latgale, but that was Polish Livonia, in Vitebsk governorate under Russia)
        {"key": "anp_dyn_c_livonian_order", "name": "Livonian Order", "adjective": "Livonian", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= { has_law_or_variant = law_type:law_theocracy }"""},
        {"key": "anp_dyn_c_livland", "name": "Livland", "adjective": "Livlandish", "priority": 20,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:GER }"""},
        {"key": "anp_dyn_c_livonia_governorate", "name": "Governorate of Livonia", "adjective": "Livonian", "priority": 20,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:RUS }"""},
    ],
    "MOV": [
        # the user's rule: Moravia holding land beyond Moravia is Great Moravia
        {"key": "anp_dyn_c_great_moravia", "name": "Great Moravia", "adjective": "Great Moravian", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= {
	any_scope_state = {
		NOT = { state_region = s:STATE_MORAVIA }
	}
}"""},
    ],
    "VRD": [
        # the user's rule: Vardaria is Macedonia unless Greek Macedonia (MCD) exists
        {"key": "anp_dyn_c_vardar_macedonia", "name": "Macedonia", "adjective": "Macedonian", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= {
	NOT = { exists = c:MCD }
}"""},
    ],
    "GEN": [
        # the user's: Genoa as France's subject republic is the Ligurian Republic (1797-1805)
        {"key": "anp_dyn_c_ligurian_republic", "name": "Ligurian Republic", "adjective": "Ligurian", "priority": 10,
         "flag": "GEN_ligurian",
         "trigger": """exists = scope:actor
scope:actor ?= {
	is_subject_of = c:FRA
	country_has_monarchy_law = no
}"""},
    ],
    "SAA": [
        # the user's: the Saar as France's subject is the Saar Protectorate (1947-1956)
        {"key": "anp_dyn_c_saar_protectorate", "name": "Saar Protectorate", "adjective": "Saarlander", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:FRA }"""},
    ],
    "QUE": [
        # the user's rule: Quebec as France's subject is Canada, as the St Lawrence colony of New France was
        {"key": "anp_dyn_c_french_canada", "name": "Canada", "adjective": "Canadian", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:FRA }"""},
    ],
    "NEW": [
        # the user's rule: Newfoundland as France's subject is Terre-Neuve, the French colony of Plaisance's island
        {"key": "anp_dyn_c_terre_neuve", "name": "Terre-Neuve", "adjective": "Terre-Neuvien", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:FRA }"""},
    ],
    "NOL": [
        # the user's rule: Northumbria as Britain's subject is Northumberland
        {"key": "anp_dyn_c_northumberland", "name": "Northumberland", "adjective": "Northumbrian", "priority": 10,
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:GBR }"""},
    ],
    "GER": [
        # the user's rule: a German republic holding none of the states that made up East Germany
        {"key": "anp_dyn_c_west_germany", "name": "West Germany", "adjective": "West German", "priority": 10,
         "trigger": """scope:actor ?= {
	country_has_monarchy_law = no
	NOT = {
		any_scope_state = {
			OR = {
				state_region = s:STATE_SAXONY
				state_region = s:STATE_ANHALT
				state_region = s:STATE_MECKLENBURG
				state_region = s:STATE_BRANDENBURG
			}
		}
	}
}"""},
    ],
    "SAR": [
        # the user's rule, like vanilla's Sicily and Naples for the Two Sicilies: the island alone is
        # Sardinia (with the island's modern flag), the mainland alone Piedmont
        {"key": "anp_dyn_c_sardinia", "name": "Sardinia", "adjective": "Sardinian", "priority": 0,
         "flag": "anp_SAR_sardinia",
         "trigger": """exists = scope:actor
scope:actor ?= {
	owns_entire_state_region = STATE_SARDINIA
	NOT = { owns_entire_state_region = STATE_PIEDMONT }
}"""},
        {"key": "anp_dyn_c_piedmont", "name": "Piedmont", "adjective": "Piedmontese", "priority": 0,
         "trigger": """exists = scope:actor
scope:actor ?= {
	NOT = { owns_entire_state_region = STATE_SARDINIA }
	owns_entire_state_region = STATE_PIEDMONT
}"""},
    ],
    "FLK": [
        # the user's rule: the Falklands as Argentina's or Spain's subject are the Islas Malvinas, flying
        # their overlord's flag (Buenos Aires' Malvinas of 1829-33, Spain's Puerto Soledad of 1767-1811)
        {"key": "anp_dyn_c_malvinas", "name": "Islas Malvinas", "adjective": "Malvinense", "priority": 10, "flag_of": "ARG",
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:ARG }"""},
        {"key": "anp_dyn_c_malvinas_spa", "name": "Islas Malvinas", "adjective": "Malvinense", "priority": 10, "flag_of": "SPA",
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:SPA }"""},
    ],
    "GUY": [
        # the user's rule: British Guiana as Venezuela's or Spain's subject is Guayana Esequiba, flying its
        # overlord's own flag, whichever its laws give it (as the Malvinas)
        {"key": "anp_dyn_c_guayana_esequiba", "name": "Guayana Esequiba", "adjective": "Esequibano", "priority": 10,
         "flag_of": "VNZ",
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:VNZ }"""},
        {"key": "anp_dyn_c_guayana_esequiba_spa", "name": "Guayana Esequiba", "adjective": "Esequibano", "priority": 10,
         "flag_of": "SPA",
         "trigger": """exists = scope:actor
scope:actor ?= { is_subject_of = c:SPA }"""},
    ],
}

# The mod's own tags, ones vanilla does not define. The generator writes each one's country definition
# (common/country_definitions/anp_countries.txt) and its names (localization/english/
# anp_countries_l_english.yml), and checks the tag is unused in vanilla and its culture, religion,
# capital, tier and country type exist. After that a new tag is used like a vanilla one: give it a
# POTENTIAL_NATIONS entry to place it ("tag": its tag), its coat of arms in _tools/anp_coat_of_arms.txt
# and its flag definitions in _tools/anp_flag_definitions.txt (both hand-edited in vanilla's format and
# copied into the mod; without a flag definition the game makes one up). To make it releasable through
# Diplomacy, v3-all-tags-releasable needs its own copy of the definition (the two mods stay independent).
#   "tag": three capitals or digits, e.g. "XAB"     "name": its name, e.g. "Aberdeen"
#   "adjective": e.g. "Aberdonian"                   "formal_name": optional, its _DEF name
#   "color": (r, g, b), 0-255                        "country_type": recognized, unrecognized, decentralized,
#   "tier": city_state, principality, grand_principality, kingdom, empire or hegemony   colonial or company
#   "cultures": [...]                                "religion": optional (else its first culture's)
#   "capital": a state region, e.g. "STATE_ABERDEENSHIRE"
NEW_TAGS = [
    # the user's: a fantasy Italo-Dalmatian principality
    {"tag": "DAL", "name": "Dalmatia", "adjective": "Dalmatian", "color": (46, 128, 188), "country_type": "recognized",
     "tier": "principality", "cultures": ["north_italian", "croat"], "capital": "STATE_DALMATIA"},
    # the user's: a fantasy Gothic principality in the Crimea (the Crimean Goths were Orthodox)
    {"tag": "FEO", "name": "Theodoro", "adjective": "Theodorite", "color": (61, 8, 81), "country_type": "recognized",
     "tier": "principality", "cultures": ["east_german"], "religion": "orthodox", "capital": "STATE_CRIMEA"},
    # the user's: the Falklands, a British colony (Islas Malvinas under Argentina or Spain, DYNAMIC_NAMES)
    {"tag": "FLK", "name": "Falkland Islands", "adjective": "Falklands", "color": (50, 50, 200), "country_type": "colonial",
     "tier": "city_state", "cultures": ["british"], "capital": "STATE_SOUTH_ATLANTIC_ISLANDS"},
    # the user's: the Genoese trading republic
    {"tag": "GEN", "name": "Genoa", "adjective": "Genoese", "color": (218, 215, 56), "country_type": "recognized",
     "tier": "city_state", "cultures": ["north_italian"], "capital": "STATE_PIEDMONT"},
    # the user's: British Guiana (Guayana Esequiba as Venezuela's or Spain's subject, DYNAMIC_NAMES)
    {"tag": "GUY", "name": "Guyana", "adjective": "Guyanese", "color": (250, 120, 20), "country_type": "colonial",
     "tier": "principality", "cultures": ["afro_caribbean", "afro_antillean"], "capital": "STATE_GUAYANA"},
    # the user's: Herzegovina
    {"tag": "HRZ", "name": "Herzegovina", "adjective": "Herzegovinian", "color": (72, 113, 160), "country_type": "recognized",
     "tier": "principality", "cultures": ["bosniak"], "capital": "STATE_BOSNIA"},
    # the user's: Livonia (the Livonian Order as a theocracy, Livland or the Governorate of Livonia as
    # Germany's or Russia's subject, DYNAMIC_NAMES); vanilla has no STATE_LATVIA, so Riga's state
    {"tag": "LIV", "name": "Livonia", "adjective": "Livonian", "color": (20, 14, 150), "country_type": "recognized",
     "tier": "principality", "cultures": ["east_german", "latvian"], "capital": "STATE_RIGA"},
    # the user's: Greek Macedonia
    {"tag": "MCD", "name": "Macedonia", "adjective": "Macedonian", "color": (230, 0, 38), "country_type": "recognized",
     "tier": "principality", "cultures": ["greek"], "capital": "STATE_MACEDONIA"},
    # the user's: a Moravian principality
    {"tag": "MOV", "name": "Moravia", "adjective": "Moravian", "color": (232, 149, 18), "country_type": "recognized",
     "tier": "principality", "cultures": ["czech"], "capital": "STATE_MORAVIA"},
    # the user's: a fantasy Northumbria (Northumberland as Britain's subject, DYNAMIC_NAMES)
    {"tag": "NOL", "name": "Northumbria", "adjective": "Northumbrian", "color": (83, 149, 105), "country_type": "recognized",
     "tier": "principality", "cultures": ["british", "scottish"], "capital": "STATE_YORKSHIRE"},
    # the user's: an independent Provence (vanilla's Franco-Provencal culture is francoprovencal)
    {"tag": "PRO", "name": "Provence", "adjective": "Provencal", "color": (93, 160, 163), "country_type": "recognized",
     "tier": "principality", "cultures": ["francoprovencal", "occitan"], "capital": "STATE_PROVENCE"},
    # the user's: the Saar (vanilla has no plain german culture; the Saar's homeland culture is north_german)
    {"tag": "SAA", "name": "Saarland", "adjective": "Saarlander", "color": (0, 0, 150), "country_type": "recognized",
     "tier": "city_state", "cultures": ["french", "north_german"], "capital": "STATE_RHINELAND"},
    # the user's: a Silesia (vanilla has no STATE_SILESIA, so Lower Silesia's, with Breslau)
    {"tag": "SLA", "name": "Silesia", "adjective": "Silesian", "color": (84, 166, 93), "country_type": "recognized",
     "tier": "principality", "cultures": ["polish", "north_german"], "capital": "STATE_LOWER_SILESIA"},
    # the user's: Trebizond (Orthodox; not named from its capital, which would make it Trabzon)
    {"tag": "TBZ", "name": "Trebizond", "adjective": "Trapezuntine", "color": (40, 164, 157), "country_type": "recognized",
     "tier": "kingdom", "cultures": ["greek"], "religion": "orthodox", "capital": "STATE_TRABZON"},
    # the user's: Vardaria, a Bulgarian principality on the Vardar
    {"tag": "VRD", "name": "Vardaria", "adjective": "Vardarian", "color": (230, 191, 0), "country_type": "recognized",
     "tier": "principality", "cultures": ["bulgarian"], "capital": "STATE_SKOPIA"},
    # the user's: Vermont
    {"tag": "VRM", "name": "Vermont", "adjective": "Vermonter", "color": (50, 120, 10), "country_type": "colonial",
     "tier": "principality", "cultures": ["yankee"], "capital": "STATE_VERMONT"},
]

# The Nations page's Period filter puts each potential nation in one of PERIODS: a fantasy nation is
# "fictional", any other by its subtitle's (last) year, as for its theme: before 1650 (before the New
# World mattered, the user's line) "medieval", before 1836 "early_modern", else "post_1836". An
# entry whose subtitle has no year must give its "period".
PERIODS = ["medieval", "early_modern", "post_1836", "fictional"]

# Each potential nation's tooltip also shows its theme, last: its "theme" (a key below), else the
# first historical period whose end year is after its subtitle's (last) year ("70 BC" counts as
# -70); an entry with no year must give its "theme". The periods take historians' usual names, the
# later ones Hobsbawm's "Age of" for the long 19th century; an entry of a famous war, upheaval or
# empire has its own theme instead (the Napoleonic Era, the British Empire, the Warlord Era...),
# given by its "theme". A fantasy nation (one that never existed in this form) shows "Fantasy
# nation". key -> (text shown, end year: the period runs up to the year before; None: by "theme" only):
THEMES = [("fantasy", "Fantasy nation", None),
        ("hellenistic", "Hellenistic Period", -30),
        ("roman", "Roman Imperial Period", 476),
        ("late_antiquity", "Late Antiquity", 800),
        ("early_middle_ages", "Early Middle Ages", 1000),
        ("high_middle_ages", "High Middle Ages", 1300),
        ("late_middle_ages", "Late Middle Ages", 1492),
        ("exploration", "Age of Exploration", 1648),
        ("enlightenment", "Age of Enlightenment", 1789),
        ("revolution", "Age of Revolution", 1848),
        # themes for a war, upheaval or empire, given by an entry's "theme" only (no end year):
        ("napoleonic", "Napoleonic Era", None),
        ("congress_of_vienna", "Congress of Vienna", None),
        ("spanish_american_independence", "Spanish American Wars of Independence", None),
        ("ragamuffin_war", "Ragamuffin War", None),
        ("great_trek", "Great Trek", None),
        ("revolutions_1848", "Revolutions of 1848", None),
        ("british_empire", "British Empire", None),
        ("scramble_for_africa", "Scramble for Africa", None),
        ("russian_civil_war", "Russian Revolution and Civil War", None),
        ("warlord", "Warlord Era", None),
        ("nationalism", "Age of Nationalism", 1871),
        ("imperialism", "Age of Imperialism", 1914),
        ("great_war", "First World War", 1918),
        ("interwar", "Interwar Period", 1939),
        ("second_world_war", "Second World War", 1945),
        ("cold_war", "Cold War", 1991),
        ("modern", "Modern Era", 9999)]
# The panel opened by the button under the Ledger lists these; clicking a row places it. Two pages:
# Nations (POTENTIAL_NATIONS, with filters) and All Tags (ALL_TAGS, with options).
# One entry per variant, so a tag can be listed more than once (1836 Russia and the USSR). A row is
# greyed out while its tag exists.
#   "id":        unique key (letters, digits and _). A placed potential nation gets the variable
#                anp_nation_<id in lower case> (e.g. anp_nation_azb_commune), to tell entries apart
#   "tag":       a vanilla tag
#   "flag":      optional: the vanilla coat of arms drawn as its flag (common/coat_of_arms, e.g.
#                "GER_monarchy"); by default the tag's untriggered flag_definitions entry. Flags are
#                drawn by _tools/render_flags.py: rerun it, then the generator, after changing these.
#   "flag_of":   optional, instead of "flag": a tag whose flag at the 1836 start is drawn (for an entry
#                whose dynamic name flies its overlord's flag, "flag_of" in DYNAMIC_NAMES)
#   "flag_canton": optional: the overlord's tag, when the game draws its canton (its flag's
#                subject_canton) in the top-left corner: only when the subject's flag definition has
#                allow_overlord_canton = yes, and the flag is then its coa_with_overlord_canton
#                (e.g. the British Raj: "flag": "BIC_subject", "flag_canton": "GBR")
#   "flag_canton_scale": optional: the definition's overlord_canton_scale, default [0.5, 0.5]
#   "flag_in_game": optional (POTENTIAL_NATIONS): for a tag vanilla gives no such flag, the generator
#                writes a flag definition so the nation placed from this entry flies its "flag" in game
#                too (with the overlord's canton if "flag_canton"), keyed to its anp_nation_<id> variable.
#                Its "flag" may be one of the mod's own coats of arms, _tools/anp_coat_of_arms.txt (real
#                flags only: an entry with no real flag keeps the one the game makes up for its tag)
#   "name":      the name shown in the list
#   "theme":     (POTENTIAL_NATIONS) a key of THEMES, shown in its tooltip; by default worked out
#                from its subtitle's year (see THEMES), needed if it has none; "fantasy": a nation that
#                never existed in this form
#   "subtitle":  (POTENTIAL_NATIONS) any text shown under the name, and as the heading in its
#                tooltip (e.g. "Meiji Restoration, 1868"). All Tags nations show their capital state instead.
#   "description": (POTENTIAL_NATIONS) a few sentences on its context, shown under that heading in
#                its tooltip (All Tags nations' tooltips have no heading or description)
#   "rank":      (POTENTIAL_NATIONS) optional: the rank shown in its tooltip, a common/country_ranks key;
#                by default estimated from the 1836 population of its land
#   "kind":      "recognised" or "unrecognised": its country type. All Tags nations take vanilla's by default.
#   "laws", "tax_level": (POTENTIAL_NATIONS) its own laws and tax level, for its situation
#   "tech_tier": (POTENTIAL_NATIONS) one of vanilla's starting technology tiers
#                (effect_starting_technology_tier_N_tech): 1 the leading Western powers (GBR, FRA,
#                USA, PRU), 2 advanced Europe (AUS, the German states, Scandinavia, British colonies),
#                3 backward Europe and the Americas (SPA, RUS, the Italian states, Latin America),
#                4 most unrecognised nations and the Ottomans, 5 very backward, 6 decentralised with
#                armies, 7 none. Pick the tier vanilla gives the tag in 1836, else its overlord's or
#                its nearest 1836 neighbour's.
#   "extra_technologies": (POTENTIAL_NATIONS) optional: notable technologies beyond its tier (Germany's
#                railways in 1848, Napoleonic Warfare for France's puppets, the Sikh army's line
#                infantry)
#                All Tags nations take their kind's technology and ALL_TAGS_LAWS, adjusted by ALL_TAGS_REPUBLICS
#                and the slavery rules.
#   "territory": (POTENTIAL_NATIONS) the land it gets, whoever holds it. Any of:
#       "vanilla_1836": tag      the provinces that vanilla tag held in 1836 (or a list of tags)
#       "releasable":   tag      the land vanilla releases or forms that tag with (country_creation,
#                                then country_formation, then its cultures' homelands)
#       "states":   [...]        whole state regions
#       "provinces": [...]       single provinces ("x1A2B3C"), e.g. one culture's part of a state
#       "exclude_states": [...], "exclude_provinces": [...]
#                All Tags nations get their land in the v3-all-tags-releasable mod; with the Territory
#                option on Capital province, their own 1836 province in their capital state, city hub
#                first (or "province": "x1A2B3C").
#   "variables": optional country variables set when placed, e.g. ["ROM_united_principality"],
#                which vanilla's dynamic names and flags of WAL test for "United Principalities"
#   "global_variables": optional global variables set when placed, for dynamic names that test one
#                (the warlord cliques need china_shatters, which also gives every Han and Manchu
#                country vanilla's Reunify China journal entry, as in its warlord era: the user's choice)
#   "overlord":  optional tag: the row is only usable while that tag exists, and the nation becomes
#                its subject when placed ("subject_type", default "protectorate")
#   "overlord_subject_of": optional tag: the row is also only usable while the overlord is that tag's
#                direct subject (Upper Peru needs PEU under SPA for its name)
#   "overlord_trigger": optional trigger the overlord must meet for the row to be usable (Alash
#                Autonomy's name needs Russia to be a republic but not a council republic)
#   "overlord_trigger_desc": its words in the row's tooltip, after "Needs <overlord> on the map"
#   A potential nation always gets the technology its laws need (and every prerequisite), and its
#   kind's country type (so e.g. a recognised AZB is not named Shirvan).
#   "capital_state": optional; defaults to the tag's vanilla capital if that is in its territory,
#                otherwise its state with the most provinces. It spawns on that state's city hub
#                (or its first hub or province in its territory).
#   "capital_province": optional, a province of its capital state to spawn on instead (Venice, not Verona)
#   "cultures":  optional, its own primary cultures instead of its tag's (Courland's Eastern Germans)
#   "ruler_culture": optional, a new ruler of that culture when placed (Majapahit needs a Javan king)
#   "religion":  optional, its own state religion (Nuristan's Sunni Islam)
#   "formed_from": optional (untested in game), for names that test was_formed_from (the Durrani
#                Empire from HER): if that tag exists, it forms this one (change_tag, keeping its
#                diplomacy, technology and other land); else it is created as that tag and changed
#   "claims":    optional, its historical claims (state regions). Potential nations get no others,
#                and All Tags nations get none.
# It gets its tier's technology, these laws and the technology they need.
POTENTIAL_NATIONS = [
    # ---- recognised
    {"id": "GER_RELEASE", "theme": "revolutions_1848", "tag": "GER", "name": "German Empire", "subtitle": "Frankfurt National Assembly, 1848",
     "description": "The dream of the Frankfurt Parliament: one German nation from the North Sea to the Alps, Austria's Germans included, under liberal law and the black, red and gold.",
     "kind": "recognised", "tech_tier": 2, "extra_technologies": ["railways"], "territory": {"releasable": "GER"},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_guild_system",                  # labour_associations
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "WAL_1859", "tag": "WAL", "name": "United Principalities", "subtitle": "Union of Moldavia and Wallachia, 1859",
     "description": "Moldavia and Wallachia both elect Alexandru Ioan Cuza as prince, uniting the Danubian principalities in all but name under Ottoman suzerainty: the birth of Romania.",
     "flag": "ROM_united_principalities", "variables": ["ROM_united_principality"],
     "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_WALLACHIA", "STATE_MOLDAVIA"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_guild_system",                  # labour_associations
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "MOL_MOLDOVA", "theme": "cold_war", "tag": "MOL", "name": "Moldova", "subtitle": "Republic of Moldova, 1994",
     "description": "Bessarabia, the land between the Prut and the Dniester that Russia took from Moldavia in 1812, declared its independence from the Soviet Union in 1991 and adopted its constitution in 1994. It holds Bessarabia without the southern Budjak, Izmail, Bolhrad and Akkerman, which went to Ukraine.",
     "flag": "anp_MOL_moldova", "flag_in_game": True,   # its 1990 flag, flown in game too
     "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_BESSARABIA",
     "territory": {"states": ["STATE_BESSARABIA"],
                   # the Budjak, Ukraine's: Sarata and Artsyz, Akkerman, Kiliya and Tatarbunary, Izmail with Reni and
                   # Bolhrad (Moldova's few metres of Danube at Giurgiulesti are in Izmail's province)
                   "exclude_provinces": ["x5F2259", "x23621B", "xB0E0A0", "x6BF7B8"]},
                   # no Transnistria: its left-bank provinces are in Cherson (Odessa's state region)
     "laws": [                                # a republic, which vanilla's Moldova name needs
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_protected_speech",              # free_speech
         "law_presidential_republic",         # governance_principles
         "law_national_guard",                # internal_security
         "law_homesteading",                  # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_womens_suffrage",               # rights_of_women
         "law_slavery_banned",                # slavery
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "ARM_CILICIA", "tag": "ARM", "name": "Armenia", "subtitle": "Kingdom of Cilicia, 1199",
     "description": "Armenian lords who fled the Seljuks built a new state in the Cilician Taurus, and in 1198 Leo I was crowned its king with crowns sent by the Pope and the Holy Roman Emperor. Little Armenia, ruled from Sis and trading through the port of Ayas, allied with the crusaders and later the Mongols until the Mamluks overran it in 1375.",
     "flag": "ARM", "kind": "recognised", "tech_tier": 4,
     "capital_state": "STATE_ADANA", "capital_province": "xA4523A",   # Sis
     "territory": {"states": [
],
                   "provinces": [   # the held parts of Adana, Aleppo (_tools/borders/split.py)
         "x2111E0", "x39CBF7", "x63E9DB", "x8517E9", "x909463", "xA09060", "xA4523A", "xB0E060", "xE8DCC5",
         "xFA9C84", "x14AB01"]},   # split below to Leo I's kingdom
     "laws": [                                # a crusader-style feudal kingdom
         "law_peasant_levies",                # army_model: the barons' levies
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state: the Armenian Church
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy: Ayas, Genoese and Venetian privileges
     ]},
    {"id": "ARM_TIGRANES", "tag": "ARM", "name": "Armenia", "subtitle": "Empire of Tigranes the Great, 70 BC",
     "description": "Tigranes II, the King of Kings, made Armenia for a few years the greatest power in the Near East: from Artaxata he took Sophene, Gordyene and northern Mesopotamia from the Parthians, then Syria, Cilicia and Phoenicia from the fading Seleucids, and built a new capital, Tigranocerta. Lucullus and Pompey cut the empire back to Armenia by 66 BC.",
     "flag": "ARM", "kind": "recognised", "tech_tier": 4,
     "capital_state": "STATE_DIYARBAKIR", "capital_province": "xA57AFA",   # Tigranocerta
     "territory": {"states": [
         "STATE_ARMENIA", "STATE_ERZURUM", "STATE_ALEPPO", "STATE_SYRIA", "STATE_LEBANON"],
                   "provinces": [   # the held parts of Kars, Urmia, Elizavetpol, Diyarbakir, Deir Ez Zor, Mosul, Adana, Palestine (_tools/borders/split.py)
         "x009000", "x327755", "x467F92", "x8A9689", "xB8481F", "xC09080", "x0256AF", "x7F1958", "x9B1366",
         "xA010DF", "xADF8DB", "x0E70E4", "x2F7A57", "x747318", "x809040", "x80D041", "x9195D4", "xDFB2B0",
         "x00D000", "x0FD328", "x1D287B", "x319F6B", "x31F004", "x376F7A", "x3CB54F", "x47DD99", "x510E91",
         "x55EC85", "x60D4AE", "x665380", "x6E2D49", "x86D676", "x8A4F16", "x9457C4", "x95EA60", "x9E2132",
         "xA090E0", "xA57AFA", "xC33C0F", "xD8B670", "xF3EE0A", "xFB66D7", "x19152C", "x1F78F4", "x205956",
         "x56095E", "x97B814", "x9A097B", "xCE5C9A", "x0A79A0", "x130A78", "xA2BD38", "xB09D9C", "xC11149",
         "x2111E0", "x39CBF7", "x4DA0F1", "x63E9DB", "x7DD48B", "x8517E9", "x909463", "xA4523A", "xB0E060",
         "xCCBD19", "xDAD836", "xF657D8", "xFA9C84", "x365E8F"]},
     "laws": [                                # a Hellenistic king of kings
         "law_peasant_levies",                # army_model: the nakharars' levies and cataphracts
         "law_hereditary_bureaucrats",        # bureaucracy: the nakharar houses
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system: the temples and Greek tutors
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration: Tigranes moved whole Greek cities
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "AZB_COMMUNE", "theme": "russian_civil_war", "tag": "AZB", "name": "Baku Commune", "subtitle": "Baku Soviet, 1918",
     "flag": "AZB_communist",
     "description": "Bolsheviks and Left SRs took Baku in the spring of 1918 and ruled the oil city and its governorate as a soviet commune, nationalising the oil fields before the Turkish advance broke them that summer.",
     "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_AZERBAIJAN"]},
     "laws": [
         "law_revolutionary_guard",           # army_model
         "law_communal_administration",       # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_labour_suffrage",               # distribution_of_power
         "law_council_republic",              # governance_principles
         "law_cooperative_ownership",         # economic_system
         "law_public_schools",                # education_system
         "law_charitable_health_system",      # health_system
         "law_extraordinary_commission",      # internal_security
         "law_professional_navy",             # navy_model
         "law_peasant_proprietorship",        # land_reform
         "law_dedicated_police",              # policing
         "law_graduated_taxation",            # taxation
         "law_protectionism",                 # trade_policy
         "law_restricted_child_labor",        # childrens_rights
         "law_censorship",                    # free_speech
         "law_worker_protections",            # labor_rights
         "law_factory_councils",              # labour_associations
         "law_migration_controls",            # migration
         "law_women_in_the_workplace",        # rights_of_women
         "law_slavery_banned",                # slavery
         "law_wage_subsidies",                # welfare
     ]},
    {"id": "AZB_CENTROCASPIAN", "theme": "russian_civil_war", "tag": "AZB", "name": "Centrocaspian Dictatorship", "subtitle": "British-backed Baku, 1918",
     "flag": "AZB_dictatorship", "overlord": "GBR", "subject_type": "protectorate",
     "description": "When the Commune fell in August 1918, the sailors of the Caspian fleet and the anti-Bolshevik parties ruled Baku as a dictatorship under British protection, until the Ottoman Army of Islam took the city in September.",
     "kind": "recognised", "tech_tier": 3, "territory": {"provinces": ["x6EB08E", "x0E8C3E"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_charitable_health_system",      # health_system
         "law_secret_police",                 # internal_security
         "law_professional_navy",             # navy_model
         "law_tenant_farmers",                # land_reform
         "law_dedicated_police",              # policing
         "law_per_capita_based_taxation",     # taxation
         "law_free_trade",                    # trade_policy
         "law_censorship",                    # free_speech
         "law_regulatory_bodies",             # labor_rights
         "law_anti_strike_laws",              # labour_associations
         "law_migration_controls",            # migration
         "law_women_own_property",            # rights_of_women
         "law_slavery_banned",                # slavery
         "law_poor_laws",                     # welfare
         "law_presidential_republic",         # governance_principles
     ]},
    {"id": "AZB_ADR", "theme": "russian_civil_war", "tag": "AZB", "name": "Azerbaijan", "subtitle": "Azerbaijan Democratic Republic, 1918",
     "flag": "AZB",
     "description": "The first parliamentary republic of the Muslim world, declared at Ganja in May 1918 with votes for women, it held Baku, Ganja, Karabakh and Nakhchivan until the Red Army ended it in 1920.",
     "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_AZERBAIJAN", "STATE_ELIZAVETPOL"], "provinces": [   # Armenia's Azerbaijani
             "x30DF60", "x3161E0"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_charitable_health_system",      # health_system
         "law_national_guard",                # internal_security
         "law_diplomatic_navy",               # navy_model
         "law_peasant_proprietorship",        # land_reform
         "law_dedicated_police",              # policing
         "law_proportional_taxation",         # taxation
         "law_protectionism",                 # trade_policy
         "law_restricted_child_labor",        # childrens_rights
         "law_protected_speech",              # free_speech
         "law_regulatory_bodies",             # labor_rights
         "law_right_to_associate",            # labour_associations
         "law_migration_controls",            # migration
         "law_womens_suffrage",               # rights_of_women
         "law_slavery_banned",                # slavery
         "law_poor_laws",                     # welfare
         "law_parliamentary_republic",        # governance_principles
     ]},
    {"id": "FRA_EMPIRE", "theme": "napoleonic", "tag": "FRA", "name": "French Empire", "subtitle": "Empire of the 130 departments, 1812",
     "description": "At its height in 1812 Napoleon's Empire ruled directly from Hamburg and Lubeck to Rome, with the Low Countries, the left bank of the Rhine, Piedmont, Tuscany, Rome and Catalonia made French departments and the Illyrian Provinces ruled from Ljubljana as part of the Empire, and the Confederation of the Rhine, Italy, Naples and the Duchy of Warsaw as its satellites.",
     "flag": "FRA_second_empire", "kind": "recognised", "tech_tier": 1, "capital_state": "STATE_ILE_DE_FRANCE",
     "variables": ["bonapartist_restoration_var", "one_true_french_dynasty"],   # vanilla's French Empire name
     "territory": {"states": [
         "STATE_ILE_DE_FRANCE", "STATE_PROVENCE", "STATE_NORMANDY", "STATE_LANGUEDOC", "STATE_RHONE",
         "STATE_FRENCH_LOW_COUNTRIES", "STATE_PICARDY", "STATE_ALSACE_LORRAINE", "STATE_POITOU", "STATE_GUYENNE",
         "STATE_AUVERGNE_LIMOUSIN", "STATE_BRITTANY", "STATE_BURGUNDY", "STATE_CHAMPAGNE", "STATE_FRANCHE_COMTE",
         "STATE_LORRAINE", "STATE_AQUITAINE", "STATE_ORLEANS", "STATE_MAINE_ANJOU", "STATE_CORSICA",
         "STATE_HOLLAND", "STATE_FRIESLAND", "STATE_GELRE", "STATE_WALLONIA", "STATE_FLANDERS",   # the Low Countries
         "STATE_RHINELAND", "STATE_ELBE",                     # the left bank; Bremen, Hamburg, Stade, Luneburg
         "STATE_PIEDMONT", "STATE_SAVOY", "STATE_TUSCANY", "STATE_LAZIO",
         "STATE_CATALONIA"] + ILLYRIAN_STATES,                # Catalonia annexed in 1812
                   "provinces": [
                           # Hannover's East Frisia, Emsland, Oldenburg, Osnabruck and Hoya (the Hanseatic
                           # departments of 1810)
                           "xF9DCA2", "x784B8E", "x8080E0", "x4D62A0", "x4101E0", "xECC3B4", "xC00161",
                           "xBF00DF", "xBBA504",
                           "x1DD141", "x910095",              # Westphalia's Munster, north of the Lippe
                           "x60809F",                         # Schleswig-Holstein's Lubeck
                           "x486F6A", "x8001E0", "x834B66", "x29CCD6", "x9F4072",   # North Rhine's left bank
                           "xA042B5", "x9041E0", "x7ACC0B", "x9080E0",   # West Switzerland's Geneva, Valais, Jura
                           "x0B3B43", "x700120",              # Emilia's Parma and Piacenza (Taro)
                           # Umbria's Perugia, Foligno and Spoleto (Trasimene); its Marche, Pesaro, Ancona and
                           # Ascoli, went to the Kingdom of Italy
                           "x6E8D07", "xD8F07B", "xE782CC",
                           ] + ILLYRIAN_PROVINCES},
     "laws": [                                # a monarchy with the Bonapartist variables, for its name
         "law_mass_conscription",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_secret_police",                 # internal_security
         "law_peasant_proprietorship",        # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_no_womens_rights",              # rights_of_women
         "law_colonial_slavery",              # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "RHN_1806", "theme": "napoleonic", "tag": "RHN", "name": "Confederation of the Rhine", "subtitle": "Rheinbund, 1806",
     "description": "Napoleon's league of German princes, founded in 1806 under his protection, ended the Holy Roman Empire. At its height it bound every German state outside Austria, Prussia and Holstein to France, from Westphalia and Saxony to a Bavaria that held the Tyrol, while France annexed the left bank of the Rhine.",
     "flag": "RHN", "overlord": "FRA", "subject_type": "puppet",
     "kind": "recognised", "tech_tier": 2, "extra_technologies": ["napoleonic_warfare"],
     "territory": {"states": ["STATE_HESSE", "STATE_SAXONY", "STATE_ANHALT", "STATE_FRANCONIA", "STATE_BAVARIA",
                              "STATE_BRUNSWICK", "STATE_HANNOVER", "STATE_BADEN", "STATE_WURTTEMBERG", "STATE_RUHR",
                              "STATE_WESTPHALIA", "STATE_ELBE", "STATE_MECKLENBURG", "STATE_TYROL", "STATE_SOUTH_TYROL"]},
     "laws": [
         "law_mass_conscription",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_secret_police",                 # internal_security
         "law_guild_system",                  # labour_associations
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "CAU_1918", "theme": "russian_civil_war", "tag": "CAU", "name": "Transcaucasia", "subtitle": "Transcaucasian Democratic Federative Republic, 1918",
     "description": "When Russia left the war, the Seim at Tiflis declared Georgia, Armenia and Azerbaijan one federal republic in April 1918, led by Georgian Mensheviks. It claimed all of Russian Transcaucasia, Baku and Kars included, but the Ottoman advance broke it into its three nations after barely a month.",
     "flag": "CAU",
     "kind": "recognised", "tech_tier": 3, "territory": {"releasable": "CAU"},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_charitable_health_system",      # health_system
         "law_national_guard",                # internal_security
         "law_peasant_proprietorship",        # land_reform
         "law_dedicated_police",              # policing
         "law_proportional_taxation",         # taxation
         "law_protectionism",                 # trade_policy
         "law_restricted_child_labor",        # childrens_rights
         "law_protected_speech",              # free_speech
         "law_regulatory_bodies",             # labor_rights
         "law_right_to_associate",            # labour_associations
         "law_migration_controls",            # migration
         "law_womens_suffrage",               # rights_of_women
         "law_slavery_banned",                # slavery
         "law_poor_laws",                     # welfare
         "law_parliamentary_republic",        # governance_principles
     ]},
    {"id": "AFS_CONGO", "theme": "scramble_for_africa", "tag": "AFS", "name": "Congo Free State", "subtitle": "Leopold II's Free State, 1885",
     "description": "The Berlin Conference recognised the Congo basin as the personal domain of Leopold II of the Belgians, a free-trade state in name. His Force Publique and the concession companies wrung rubber and ivory from its people by forced labour and mutilation, until an international outcry made Belgium annex it in 1908.",
     "flag": "AFS", "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_BAS_CONGO",
     "overlord": "BEL", "subject_type": "personal_union",     # Leopold was king of both, as in vanilla's event
     "territory": {"states": ["STATE_BAS_CONGO", "STATE_KASAI", "STATE_EQUATEUR", "STATE_CONGO_ORIENTALE", "STATE_KATANGA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_no_workers_rights",             # labor_rights
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "BIC_RAJ", "theme": "british_empire", "tag": "BIC", "name": "British Raj", "subtitle": "Indian Empire, 1858",
     "description": "After the Rebellion of 1857 the Crown took India from the Company and ruled it through a Viceroy, directly or through the princely states. At its height it stretched from Baluchistan and the Khyber to Upper Burma, annexed in 1886.",
     "flag": "BIC_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "extra_technologies": ["railways"],
     "territory": {"states": ["STATE_GUJARAT", "STATE_SINDH", "STATE_CENTRAL_PROVINCES", "STATE_AWADH", "STATE_MALWA",
                              "STATE_AGRA", "STATE_BUNDELKHAND", "STATE_BIHAR", "STATE_EAST_BENGAL", "STATE_WEST_BENGAL",
                              "STATE_ASSAM", "STATE_ORISSA", "STATE_PUNJAB", "STATE_HILL_PUNJAB", "STATE_DELHI",
                              "STATE_RAJPUTANA", "STATE_CIRCARS", "STATE_MYSORE", "STATE_TRAVANCORE", "STATE_MADRAS",
                              "STATE_HYDERABAD", "STATE_KURNOOL", "STATE_BOMBAY", "STATE_KASHMIR", "STATE_PASHTUNISTAN",
                              "STATE_BALUCHISTAN", "STATE_QUETTA", "STATE_ARAKAN", "STATE_PEGU", "STATE_MANDALAY",
                              "STATE_KACHIN", "STATE_SHAN_STATES"],
                   "provinces": [   # Tenasserim's Mon, Tenasserim's Karen, Tenasserim's Burmese
                           "xFE3639", "x9381F1", "xB36203", "x3911C1", "x94B7B9", "xD0EF60", "x1BB979",
                           "x169A4D", "x9F6BAC", "x958E99", "x59E0CA", "x3F4145"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "BIC_EIC", "theme": "british_empire", "tag": "BIC", "name": "British East India Company", "subtitle": "Company rule, 1857",
     "description": "A trading company with its own army and civil service, the Honourable East India Company ruled most of the subcontinent for the Crown by 1857, directly or through allied princes, from Sindh and the Punjab to Lower Burma. The Rebellion of that year ended its rule.",
     "flag": "BIC_republic", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "chartered_company",
     "kind": "recognised", "tech_tier": 2,
     "territory": {"states": ["STATE_GUJARAT", "STATE_SINDH", "STATE_CENTRAL_PROVINCES", "STATE_AWADH", "STATE_MALWA",
                              "STATE_AGRA", "STATE_BUNDELKHAND", "STATE_BIHAR", "STATE_EAST_BENGAL", "STATE_WEST_BENGAL",
                              "STATE_ASSAM", "STATE_ORISSA", "STATE_PUNJAB", "STATE_HILL_PUNJAB", "STATE_DELHI",
                              "STATE_RAJPUTANA", "STATE_CIRCARS", "STATE_MYSORE", "STATE_TRAVANCORE", "STATE_MADRAS",
                              "STATE_HYDERABAD", "STATE_KURNOOL", "STATE_BOMBAY", "STATE_KASHMIR", "STATE_PASHTUNISTAN",
                              "STATE_ARAKAN", "STATE_PEGU"],
                   "provinces": [   # Tenasserim's Mon, Tenasserim's Karen, Tenasserim's Burmese
                           "xFE3639", "x9381F1", "xB36203", "x3911C1", "x94B7B9", "xD0EF60", "x1BB979",
                           "x169A4D", "x9F6BAC", "x958E99", "x59E0CA", "x3F4145"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BIC_BENGAL", "tag": "BIC", "theme": "fantasy", "name": "Bengal Free State", "subtitle": "Independent British Bengal",
     "description": "If Indian nationalists ever broke Company rule, the British of Calcutta might hold on to Bengal alone: an independent free state of merchants and planters over Bengal, Bihar, Assam and Arakan, cut loose from London.",
     "flag": "BIC_republic", "variables": ["bengal_free_state"],
     "kind": "recognised", "tech_tier": 2,
     "territory": {"states": ["STATE_WEST_BENGAL", "STATE_EAST_BENGAL", "STATE_BIHAR", "STATE_ASSAM", "STATE_ARAKAN"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "BNT_VOIVODESHIP", "theme": "revolutions_1848", "tag": "BNT", "name": "Serbian Voivodship", "subtitle": "Voivodeship of Serbia and Banat of Temeschwar, 1849",
     "description": "Proclaimed by the Serbs of southern Hungary in the revolution of 1848, the Voivodeship was made an Austrian crown land in 1849, ruled from Temeschwar over the Banat, the Batschka and Srem, until Vienna gave it back to Hungary in 1860.",
     "flag": "BNT", "variables": ["serbian_voivoideship_var"], "overlord": "AUS", "subject_type": "crown_land",
     "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_BANAT",
     "territory": {"states": ["STATE_BANAT", "STATE_DELVIDEK"], "provinces": [   # Slavonia's Serb
             "x902161", "x1A4DF9"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "CAM_KHMER", "tag": "CAM", "name": "Khmer Empire", "subtitle": "Angkor, c. 1200",
     "description": "From Angkor the god-kings of the Khmer ruled the Mekong and the Chao Phraya, building the greatest temples of Southeast Asia. Under Jayavarman VII, around 1200, the empire reached from the Mekong delta across the Khorat plateau and Laos to the plains of central Siam.",
     "flag": "CAM", "kind": "recognised", "tech_tier": 4,
     "territory": {"states": ["STATE_CAMBODIA", "STATE_MEKONG", "STATE_NAKHON_RATCHASIMA", "STATE_BANGKOK", "STATE_LAOS"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SIC_REPUBLIC", "theme": "revolutions_1848", "tag": "SIC", "name": "Sicily", "subtitle": "Sicilian Revolution, 1848",
     "description": "Palermo rose against the Bourbons in January 1848, the first of that year's revolutions. The island restored its own parliament and national guard and declared the Bourbon king deposed, until Neapolitan troops retook it in 1849.",
     "flag": "SIC_republic", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_SICILY"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_national_guard",                # internal_security
         "law_latifundias",                   # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "SIC_TWO_SICILIES", "theme": "congress_of_vienna", "tag": "SIC", "name": "Two Sicilies", "subtitle": "Kingdom of the Two Sicilies, 1816",
     "description": "The Bourbons of Naples joined their two crowns in 1816, ruling all of southern Italy and Sicily from Naples, the largest city in Italy. Reactionary and wary of reform, the kingdom fell to Garibaldi's Thousand in 1860.",
     "flag": "SIC", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_SICILY", "STATE_CAMPANIA", "STATE_ABRUZZO", "STATE_CALABRIA", "STATE_APULIA"]},
     "laws": [                                # vanilla's 1836 Two Sicilies (reactionary politics)
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_workers_rights",             # labor_rights
         "law_guild_system",                  # labour_associations
         "law_latifundias",                   # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "VEN_REPUBLIC", "tag": "VEN", "name": "Most Serene Republic of Venice", "subtitle": "Serenissima, c. 1500",
     "description": "Ruled by its Doge, Great Council and the feared Council of Ten, Venice was the great sea power of the Mediterranean. Around 1500 it held the Terraferma from Friuli to Bergamo and Brescia, and a Stato da Mar of Istria, Dalmatia, the Ionian Islands, Crete and Cyprus.",
     "flag": "VEN", "kind": "recognised", "tech_tier": 3, "capital_province": "xB001A0",
     "territory": {"states": ["STATE_VENETIA", "STATE_DALMATIA", "STATE_IONIAN_ISLANDS", "STATE_CRETE", "STATE_CYPRUS"],
                   "provinces": ["x3060BF", "x36B2E3", "xB061C0",      # Istria: Koper, Pula, Cres and Losinj
                                 "x108021",                            # Friuli's Udine (Gorizia was Habsburg)
                                 "x90A0E0",                            # Cattaro (Kotor), Venetian Albania
                                 "x867A90", "x4713EE", "x9AC196"]},    # Brescia, Bergamo, Valcamonica,
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_secret_police",                 # internal_security
         "law_professional_navy",             # navy_model
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "HBC_COMPANY", "theme": "british_empire", "tag": "HBC", "name": "Hudson’s Bay Company", "subtitle": "Rupert's Land and the Columbia District, 1821",
     "description": "Chartered in 1670 over every river draining into Hudson Bay, the Company absorbed its rival North West Company in 1821 and ran the fur trade from Labrador to the Pacific, Oregon included, under the British crown, until it sold Rupert's Land to Canada in 1870.",
     "flag": "HBC_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "chartered_company",
     "kind": "recognised", "tech_tier": 2,
     "territory": {"vanilla_1836": "HBC", "states": ["STATE_WASHINGTON", "STATE_OREGON", "STATE_IDAHO"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SAF_CAPE", "theme": "british_empire", "tag": "SAF", "name": "Cape Colony", "subtitle": "Colony of the Cape of Good Hope, 1895",
     "description": "Taken from the Dutch in 1806, the Cape grew from Table Bay to the Orange River and beyond, a self-governing colony from 1872 with a franchise open to men of every colour who met its property test. By 1895 it had absorbed the Transkei, Griqualand West and British Bechuanaland.",
     "flag": "SAF_ensign", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2,
     "territory": {"states": ["STATE_CAPE_COLONY", "STATE_EASTERN_CAPE", "STATE_NORTHERN_CAPE"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "TRN_SUID_AFRIKA", "tag": "TRN", "theme": "fantasy", "name": "Suid-Afrika", "subtitle": "The Boer union of South Africa",
     "description": "Had the Boers won the struggle for the highveld, the trekker republics might have united all of South Africa under one Afrikaner crown, from the Cape to the Limpopo, ruled by its burghers for themselves.",
     "flag": "TRN_boer_state", "variables": ["highest_on_highveld"],
     "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_TRANSVAAL", "STATE_VRYSTAAT", "STATE_ZULULAND", "STATE_CAPE_COLONY",
                              "STATE_EASTERN_CAPE", "STATE_NORTHERN_CAPE"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "TRN_ZAR", "theme": "great_trek", "tag": "TRN", "name": "South African Republic", "subtitle": "Zuid-Afrikaansche Republiek, 1852",
     "description": "The Voortrekkers beyond the Vaal won their independence from Britain at the Sand River Convention of 1852 and united as the South African Republic, ruled from Pretoria by its burghers' Volksraad and, from 1883, President Paul Kruger. The gold of the Witwatersrand made it rich, and Britain conquered it in the Boer War of 1899-1902.",
     "flag": "TRN_boer_state", "variables": ["highest_on_highveld"],   # vanilla's name: a republic with this variable
     "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_TRANSVAAL",
     "territory": {"states": ["STATE_TRANSVAAL"],   # the Transvaal, Zoutpansberg included
                   "exclude_provinces": ["x884936", "x90A090", "xA30505"]},   # Swaziland's, never the Republic's
     "laws": [
         "law_national_militia",              # army_model: the burgher commandos
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state: the Dutch Reformed Church
         "law_racial_segregation",            # citizenship: only white burghers were citizens
         "law_landed_voting",                 # distribution_of_power: the burghers' franchise
         "law_presidential_republic",         # governance_principles
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_national_guard",                # internal_security
         "law_homesteading",                  # land_reform: the trekkers' farms
         "law_migration_controls",            # migration: the uitlanders
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery: banned in name by the Sand River Convention
         "law_per_capita_based_taxation",     # taxation
         "law_protectionism",                 # trade_policy: Kruger's concessions
     ]},
    {"id": "AFS_ORANGE", "theme": "great_trek", "tag": "AFS", "name": "Orange Free State", "subtitle": "Oranje-Vrijstaat, 1854",
     "description": "Britain gave up the Orange River Sovereignty at the Bloemfontein Convention of 1854, and the Boers between the Orange and the Vaal became the Orange Free State, a model republic ruled from Bloemfontein by its Volksraad and presidents such as Johannes Brand. It bought the Griquas' Philippolis in 1861, won the Basotho's Conquered Territory in 1866, lost the diamond fields of Kimberley to Britain in 1871, and fell with the South African Republic in the Boer War.",
     "flag": "AFS_orange",   # vanilla's name and flag for AFS with a southern African capital
     "cultures": ["boer"], "religion": "protestant",
     "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_VRYSTAAT", "capital_province": "xF95B36",   # Bloemfontein
     "territory": {"states": [
         "STATE_VRYSTAAT"],
                   "provinces": [   # the held parts of Northern Cape (_tools/borders/split.py)
         "x0847D0", "x20F4FE", "x934389"]},   # split: _tools/borders/split.py
     "laws": [
         "law_national_militia",              # army_model: the burgher commandos
         "law_elected_bureaucrats",           # bureaucracy: elected landdrosts and veldkornets
         "law_state_religion",                # church_and_state: the Dutch Reformed Church
         "law_racial_segregation",            # citizenship: only white burghers were citizens
         "law_landed_voting",                 # distribution_of_power: the burghers' franchise
         "law_presidential_republic",         # governance_principles
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_protected_speech",              # free_speech: a free press, the "model republic"
         "law_national_guard",                # internal_security
         "law_homesteading",                  # land_reform: the trekkers' farms
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery: banned by the Bloemfontein Convention
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy: the customs union with the Cape from 1889
     ]},
    {"id": "ORA_SOVEREIGNTY", "theme": "great_trek", "tag": "ORA", "name": "Orange River Sovereignty", "subtitle": "British rule beyond the Orange, 1848",
     "description": "Governor Harry Smith proclaimed British sovereignty over the land between the Orange and the Vaal in 1848 and beat the Boers at Boomplaats. Run by a British Resident at Bloemfontein, it was given up in 1854 to become the Orange Free State.",
     "flag": "ORA_subject_GBR", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_VRYSTAAT"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "ORG_COLUMBIA", "theme": "british_empire", "tag": "ORG", "name": "Columbia District", "subtitle": "Hudson's Bay Company department, 1821",
     "description": "West of the Rockies, the Hudson's Bay Company ran the fur trade of the Oregon Country from Fort Vancouver on the Columbia under Chief Factor John McLoughlin, from the Snake River to New Caledonia, until the Oregon Treaty of 1846 split it at the 49th parallel.",
     "flag": "ORG_subject_GBR", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "territory": {"vanilla_1836": "ORG", "states": ["STATE_IDAHO"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    # Upper and Lower Canada: vanilla 1836 has both as Britain's colonies (ONT and QUE, named so while they
    # are), with these laws (common/history/countries) and exactly this land.
    {"id": "ONT_UPPER_CANADA", "theme": "british_empire", "tag": "ONT", "name": "Upper Canada", "subtitle": "Province of Upper Canada, 1791",
     "description": "The Constitutional Act of 1791 split the old Province of Quebec at the Ottawa River, giving the Loyalist settlements of the upper St Lawrence and the lakes an English province of their own, ruled from York by a lieutenant governor and the Family Compact until the rebellion of 1837 and union with Lower Canada in 1841.",
     "flag": "ONT_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "territory": {"vanilla_1836": "ONT"},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_landed_voting",                 # distribution_of_power: the elected assembly of the Constitutional Act
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_homesteading",                  # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_women_own_property",            # rights_of_women
         "law_slavery_banned",                # slavery: the Slavery Abolition Act, 1834
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "QUE_LOWER_CANADA", "theme": "british_empire", "tag": "QUE", "name": "Lower Canada", "subtitle": "Province of Lower Canada, 1791",
     "description": "Below the Ottawa River, the French Canadian heartland of the St Lawrence kept its seigneuries, Catholic Church and French civil law as the Province of Lower Canada, ruled from Quebec by a British governor against an elected assembly led by Papineau's Patriotes, who rose in 1837 before the union of 1841.",
     "flag": "QUE_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "territory": {"vanilla_1836": "QUE"},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_landed_voting",                 # distribution_of_power: the elected assembly of the Constitutional Act
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_homesteading",                  # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_women_own_property",            # rights_of_women
         "law_slavery_banned",                # slavery: the Slavery Abolition Act, 1834
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "QUE_NEW_FRANCE", "tag": "QUE", "name": "Canada", "subtitle": "Canada, New France, 1750",
     "description": "Before the Conquest, the St Lawrence valley from Gaspe to Montreal was Canada, the heart of New France: a royal colony ruled from Quebec by a governor and an intendant for the King, with its seigneuries, Catholic clergy and fur trade, until Wolfe took Quebec in 1759 and the Treaty of Paris gave it to Britain in 1763.",
     "flag": "QUE_subject_FRA", "overlord": "FRA", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "territory": {"vanilla_1836": "QUE"},
     "laws": [
         "law_national_militia",              # army_model: the Canadian militia
         "law_appointed_bureaucrats",         # bureaucracy: the governor and the intendant
         "law_state_religion",                # church_and_state: Catholic only
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power: no assembly
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech: no printing press
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform: the seigneurial system
         "law_migration_controls",            # migration: no Huguenots
         "law_local_police",                  # policing
         "law_colonial_slavery",              # slavery: legal in the colonies, on a small scale here
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "NEW_TERRE_NEUVE", "tag": "NEW", "theme": "fantasy", "name": "Terre-Neuve", "subtitle": "French Newfoundland",
     "description": "From 1662 France held Newfoundland's south coast from Plaisance, its fortified harbour on Placentia Bay, and in 1696 d'Iberville burned nearly every English settlement on the Avalon; had Utrecht gone the other way in 1713, the whole island and its fisheries might have stayed French.",
     "flag": "NEW_subject", "flag_canton": "FRA", "overlord": "FRA", "subject_type": "colony", "kind": "recognised", "tech_tier": 2,
     # the whole island (the user's choice, a fantasy entry): STATE_NEWFOUNDLAND without Labrador,
     # picked on the province map (locate.py's fit is poor here); its capital Plaisance, on the Avalon's west shore
     "capital_province": "x74E14D",
     "territory": {"provinces": ["x087678", "x0C0CCC", "x0DB516", "x10A000", "x1FA5AC", "x23500D", "x24AD62", "x2D3204", "x326D52", "x37D0BC",
                                 "x48F357", "x563A89", "x68F55E", "x74E14D", "x798C8E", "x79AB95", "x7C0D56", "x7FA89F", "x818D9D", "x8588BF",
                                 "x8C6B34", "x8D790B", "xA148A8", "xA82803", "xBACEF7", "xC6E552", "xCB412F", "xD1D79F", "xD6143F", "xDE7BE8",
                                 "xDE7D17", "xEB2540", "xEE4F4F", "xF7CF7E"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy: the governor at Plaisance
         "law_state_religion",                # church_and_state: Catholic only
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power: no assembly
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_colonial_slavery",              # slavery: legal in the colonies
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SAF_DUTCH", "tag": "SAF", "name": "Cape of Good Hope", "subtitle": "Dutch Cape Colony, 1795",
     "description": "The Dutch East India Company's refreshment station at Table Bay grew into a colony of free burghers, slaves and Khoikhoi servants, its trekboers pushing out to the Buffels River, the Nieuwveld and the Great Fish River, where they met the Xhosa. Britain took it in 1795, gave it back to the Batavian Republic in 1803, and took it for good in 1806.",
     "flag": "SAF_ensign", "flag_canton": "NET", "overlord": "NET", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "cultures": ["boer"],
     "territory": {"states": [
],
                   "provinces": [   # the held parts of Cape Colony, Eastern Cape, Northern Cape (_tools/borders/split.py)
         "x0D23B6", "x10CCF3", "x1F8B77", "x2392F9", "x306050", "x31E050", "x3560D3", "x39A19A", "x3D70BA",
         "x407453", "x43FDEA", "x55A52C", "x59D2D7", "x6ABC89", "x6C917D", "x826376", "x8A5F5F", "x8C303E",
         "x964401", "xA18690", "xA4187E", "xB06050", "xC400D3", "xC9BCA7", "xCA52E6", "xD13AD2", "xD497D5",
         "xE156BB", "xEF2B27", "xEF4150", "x1A6FE4", "x23F468", "x3160D0", "x3DB9B6", "x527410", "x641309",
         "x6E36BF", "x91C345", "xA25B89", "xC84364", "xCE073B", "xD8C05A", "xFBBD05", "xFC7DA6", "x0214EF",
         "x085035", "x249AFA", "x42408D", "x42E06B", "x60DD97", "x7040D0", "x70C050", "x81E032", "x8CB7F1",
         "xB0E050", "xB1E8B2", "xB86E73", "xB99A59", "xBD4BDE", "xC4DD4E", "xD355EF", "xD7C096", "xE03EC5",
         "xF153FA"]},
     "laws": [
         "law_national_militia",              # army_model: the burgher commandos
         "law_appointed_bureaucrats",         # bureaucracy: the Company's governor and Council of Policy
         "law_state_religion",                # church_and_state: the Dutch Reformed Church
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power: Company rule
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_homesteading",                  # land_reform: the trekboers' loan farms
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slave_trade",                   # slavery: slaves shipped in until 1807
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy: the Company's monopoly
     ]},
    {"id": "IDN_MAJAPAHIT", "tag": "IDN", "name": "Majapahit", "subtitle": "Kingdom of Majapahit, c. 1350",
     "description": "From Trowulan in East Java, the Hindu-Buddhist kings of Majapahit and their minister Gajah Mada brought Bali, Madura and Palembang under their rule in the 14th century and claimed tribute from across the archipelago.",
     "flag": "IDN", "kind": "recognised", "tech_tier": 4, "capital_state": "STATE_EAST_JAVA", "ruler_culture": "javan",
     "territory": {"states": ["STATE_EAST_JAVA", "STATE_CENTRAL_JAVA", "STATE_WEST_JAVA", "STATE_SUNDA_ISLANDS",
                              "STATE_SOUTH_SUMATRA"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "IDN_SRIVIJAYA", "tag": "IDN", "name": "Srivijaya", "subtitle": "Thalassocracy of Srivijaya, c. 1000",
     "description": "From Palembang, the Buddhist maharajas of Srivijaya commanded the Straits of Malacca and Sunda for four centuries, taxing the sea road between India and China and ruling Sumatra, western Java and the Malay peninsula up to the Isthmus of Kra.",
     "flag": "IDN", "kind": "recognised", "tech_tier": 4, "capital_state": "STATE_SOUTH_SUMATRA", "ruler_culture": "malay",
     "territory": {"states": ["STATE_SOUTH_SUMATRA", "STATE_NORTH_SUMATRA", "STATE_ACEH", "STATE_WEST_JAVA", "STATE_MALAYA"],
                   "provinces": [   # Tenasserim's Malay, Tenasserim's Thai
                           "x8000B0", "xA060D0", "x9E6CEE", "xFB4ADA", "xBE9208", "x47B039", "x2160CF",
                           "xD070DF", "xC0362D", "x289F37", "x5070E0", "x31852E", "xC6D6FB", "x7F8C95",
                           "x6D56E2", "x173AAB", "x2231CD"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "LAT_COURLAND", "period": "early_modern", "theme": "enlightenment", "tag": "LAT", "name": "Courland", "subtitle": "Duchy of Courland and Semigallia",
     "description": "The Baltic German dukes of Courland ruled the Latvian lands south and west of the Daugava from Mitau, a Polish fief from 1561 that even founded colonies on Tobago and the Gambia. In 1918 its German knighthood revived the duchy under the Kaiser.",
     "flag": "RUS_courland", "overlord": "GER", "subject_type": "puppet", "cultures": ["east_german", "latvian"],
     "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_COURLAND"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "NEJ_SAUDI", "tag": "NEJ", "name": "Saudi Arabia", "subtitle": "Kingdom of Saudi Arabia, 1932",
     "description": "Ibn Saud took back Riyadh in 1902, then Hail and the Hejaz with its holy cities, and in 1932 joined his realms as the Kingdom of Saudi Arabia, an absolute monarchy bound to the Wahhabi clergy.",
     "flag": "NEJ", "kind": "recognised", "tech_tier": 4,
     "territory": {"states": ["STATE_NEJD", "STATE_HAIL", "STATE_HEDJAZ"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "UNL_1815", "theme": "congress_of_vienna", "tag": "UNL", "name": "United Netherlands", "subtitle": "United Kingdom of the Netherlands, 1815",
     "description": "The Congress of Vienna joined the Dutch Republic's heirs and the old Austrian Netherlands under William I, who ruled with a States General chosen by the provincial estates, founding banks and canals as the 'Merchant King', until the Belgian Revolution of 1830 broke the union.",
     "flag": "UNL", "kind": "recognised", "tech_tier": 2,
     "territory": {"states": ["STATE_HOLLAND", "STATE_FRIESLAND", "STATE_GELRE", "STATE_FLANDERS", "STATE_WALLONIA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_professional_navy",             # navy_model
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "UNL_BURGUNDY", "tag": "UNL", "theme": "fantasy", "name": "Burgundy", "subtitle": "Charles the Bold's kingdom",
     "description": "In 1473 Charles the Bold met Emperor Frederick III at Trier to be crowned King of Burgundy, but the Emperor slipped away by night and Charles fell at Nancy four years later. Here the crown came: a feudal kingdom of the Low Countries, its lords holding their peasants as serfs, that still claims the duchy, the Franche-Comté, the Somme towns and Lorraine.",
     "flag": "UNL_burgundy", "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_FLANDERS",   # Brussels
     "territory": {"states": ["STATE_HOLLAND", "STATE_FRIESLAND", "STATE_GELRE", "STATE_FLANDERS", "STATE_WALLONIA"]},
     # the Valois dukes' lands beyond the Low Countries: the duchy, the county, the Somme towns,
     # Lorraine (conquered 1475) and Upper Alsace (pledged 1469)
     "claims": ["STATE_BURGUNDY", "STATE_FRANCHE_COMTE", "STATE_PICARDY", "STATE_LORRAINE", "STATE_ALSACE_LORRAINE"],
     "laws": [                                # an absolute monarchy, which vanilla's Burgundy name needs
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "PAP_ROMAN_REPUBLIC", "theme": "revolutions_1848", "tag": "PAP", "name": "Roman Republic", "subtitle": "Triumvirate of Mazzini, 1849",
     "description": "After Pius IX fled Rome, an assembly elected by universal male suffrage proclaimed the Roman Republic in February 1849, ended the Pope's temporal power and granted freedom of worship. Led by Mazzini and defended by Garibaldi, it fell to a French army that July.",
     "flag": "PAP_republic", "kind": "recognised", "tech_tier": 3, "territory": {"vanilla_1836": "PAP"},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_public_schools",                # education_system
         "law_protected_speech",              # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "SCH_1848", "theme": "revolutions_1848", "tag": "SCH", "name": "Schleswig-Holstein", "subtitle": "Provisional Government at Kiel, 1848",
     "description": "When Denmark moved to absorb Schleswig in 1848, the German duchies rose and set up a provisional government at Kiel under a liberal constitution, fighting the Danes for three years with the German Confederation's help until the powers restored Danish rule in 1851.",
     "flag": "SCH", "kind": "recognised", "tech_tier": 2, "territory": {"states": ["STATE_SCHLESWIG_HOLSTEIN"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_census_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "PRU_PROPER", "tag": "PRU", "name": "Prussia", "subtitle": "Province of Prussia, 1829",
     "description": "Prussia proper, the old Duchy and Royal Prussia on the Baltic from Danzig to Memel, which gave its name to the Hohenzollern kingdom. East and West Prussia were joined as a single province from 1829 to 1878, with Konigsberg, the coronation city, as its capital.",
     "flag": "PRU_absolute_monarchy", "kind": "recognised", "tech_tier": 1, "capital_state": "STATE_EAST_PRUSSIA",
     "territory": {"states": ["STATE_EAST_PRUSSIA", "STATE_WEST_PRUSSIA"]},
     "laws": [                                # vanilla's 1836 Prussia
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_women_own_property",            # rights_of_women
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BYZ_565", "tag": "BYZ", "name": "Byzantium", "subtitle": "Empire of Justinian, 565",
     "description": "When Justinian died in 565 his generals Belisarius and Narses had won back Africa from the Vandals, Italy from the Ostrogoths and the south of Spain from the Visigoths, and the Mediterranean was again a Roman lake. He codified Roman law, raised the Hagia Sophia and closed the Academy at Athens; three years later the Lombards poured into Italy.",
     "flag": "BYZ", "kind": "recognised", "tech_tier": 3,
     "capital_state": "STATE_EASTERN_THRACE", "capital_province": "xF0A020",   # Constantinople
     # the Mediterranean rim just before the Lombards came in 568: all of Italy and its islands with
     # Istria and Dalmatia, the Balkans to the Danube (Pannonia's Sirmium was still the Gepids'),
     # Greece and the islands, Anatolia to Theodosiopolis and Amida (Kars was Persarmenia's), Syria,
     # Palestine and Arabia Petraea, Egypt's Nile valley, Cyrenaica, Tripolitania, Africa and Numidia
     # (the Mauretanian coast was held only in forts), Spania (Andalusia and Cartagena, the states being
     # coarser than its coast) and the Balearics, and the Crimea's Chersonesus and Bosporus
     "territory": {"states": [
         "STATE_EASTERN_THRACE", "STATE_NORTHERN_THRACE", "STATE_WESTERN_THRACE", "STATE_BULGARIA",
         "STATE_DOBRUDJA", "STATE_MACEDONIA", "STATE_SKOPIA", "STATE_ALBANIA", "STATE_KOSOVO",
         "STATE_EASTERN_SERBIA", "STATE_WESTERN_SERBIA", "STATE_BOSNIA", "STATE_MONTENEGRO",
         "STATE_DALMATIA", "STATE_ISTRIA", "STATE_THESSALIA", "STATE_ATTICA", "STATE_PELOPONNESE",
         "STATE_IONIAN_ISLANDS", "STATE_WEST_AEGEAN_ISLANDS", "STATE_EAST_AEGEAN_ISLANDS", "STATE_CRETE",
         "STATE_VENETIA", "STATE_PIEDMONT", "STATE_EMILIA", "STATE_ROMAGNA", "STATE_TUSCANY",
         "STATE_UMBRIA", "STATE_LAZIO", "STATE_ABRUZZO", "STATE_CAMPANIA", "STATE_APULIA",
         "STATE_CALABRIA", "STATE_SICILY", "STATE_SARDINIA", "STATE_CORSICA", "STATE_MALTA",
         "STATE_HUDAVENDIGAR", "STATE_AYDIN", "STATE_KONYA", "STATE_KASTAMONU", "STATE_ANKARA",
         "STATE_TRABZON", "STATE_ADANA", "STATE_ALEPPO", "STATE_LEBANON", "STATE_PALESTINE", "STATE_SINAI",
         "STATE_CYPRUS", "STATE_MIDDLE_EGYPT", "STATE_BALEARIC_ISLANDS"],
                   "provinces": [   # the held parts of Lower Andalusia, Upper Andalusia, Murcia, Al Rif, Croatia, Tunisia, Constantine, Tripoli, Libya, Matruh, Upper Egypt, Egyptian Desert, Transjordan, Syria, Deir Ez Zor, Diyarbakir, Erzurum, Crimea (_tools/borders/split.py)
         "x4E5464", "xB1108A", "x099199", "x2030C0", "x20B040", "x27E575", "xA0B040", "xBC6ED3", "xEE7F54",
         "x626878", "x71158B", "xB03776", "xA0B0C0", "x71A0C0", "xB339EC", "xB39050", "xF021C0", "x063C9A",
         "x063CAB", "x15695C", "x1799E8", "x18A545", "x1C0C13", "x237231", "x3DAE05", "x40D021", "x491AE9",
         "x4DF111", "x6016DA", "x67FF86", "x751D37", "x7A3A59", "x7B9842", "x80D0A0", "x8923FD", "x988C08",
         "x9F15B8", "xA42759", "xA77517", "xC05020", "xC9AE6E", "xCF7B71", "xF69D0A", "x0050A0", "x0090A0",
         "x01D0A0", "x0C5C65", "x137E91", "x1AF7B7", "x265E07", "x2DF9DB", "x3A0E38", "x3AD789", "x429B12",
         "x7C6240", "x8050A0", "x8090DF", "x8E7690", "x9AF6A4", "xA12B39", "xA31194", "xA39A15", "xB5486B",
         "xC65997", "xDC0687", "xDF1F38", "xFCF985", "x00AA38", "x1E8A25", "x3293BF", "x37034A", "x40CFA0",
         "x43C678", "x4C7050", "x505BF8", "x77D1BA", "x84D04D", "x85204C", "x8E70B1", "x8EDC4D", "x909C77",
         "x96B6AF", "x976D70", "xA3B5DA", "xACF78C", "xADD677", "xB01814", "xBD52A2", "xC050A0", "xC49FA7",
         "xC6722B", "xFAB002", "x025170", "x04DAA1", "x1189D2", "x13063D", "x1898D8", "x209020", "x2B40DE",
         "x31EA8A", "x34A20C", "x40D0E0", "x4FB39B", "x55361C", "x574B81", "x800FBB", "x8D408F", "x97E206",
         "x99D6C9", "xA01020", "xA645B8", "xAD6337", "xB0EEAE", "xBCB1A5", "xBDFE7F", "xC74D58", "xCC14A4",
         "xD7040F", "xDF191B", "xE123F5", "xE19FB8", "xE2D391", "xEEE9E6", "xFA4247", "x06DF39", "x0C6712",
         "x20CF20", "x25523D", "x87D6C4", "x8AC4E0", "x93D215", "xA05020", "xB5420C", "xB5969E", "xBFC9C0",
         "xD83883", "x01735F", "x04D622", "x0E8E92", "x25D78E", "x2A731C", "x3B8FDC", "x3EE61D", "x44702D",
         "x465ACA", "x675F3B", "x7B5BED", "x7B75E6", "x7E0628", "x906720", "xA75EBA", "xB22B9E", "xC83592",
         "xD0D060", "xD26E7A", "xE0A0AC", "xEDE183", "xF32C0A", "x1106F7", "x1403CE", "x150086", "x1741F9",
         "x1B8AFB", "x1C0C7D", "x1CDFF0", "x1F1C45", "x20FBA0", "x221888", "x22B654", "x2578C4", "x27571E",
         "x27C39D", "x2B6F28", "x2FA8B3", "x331A56", "x36E64E", "x3940DA", "x3C21A0", "x3FFE56", "x448F8B",
         "x46C8F9", "x48152A", "x559DD9", "x5D6A34", "x66AEE5", "x6AF576", "x6C5890", "x6D12E3", "x741E9E",
         "x7514D7", "x7CEEDA", "x807EFF", "x811823", "x83E020", "x88E19F", "x8BEC52", "x8F31B0", "x9130F8",
         "x91BF54", "x941E53", "x99610C", "x9A6DB5", "x9D3831", "xA14C64", "xA8FA0A", "xAA1826", "xACEBEA",
         "xB23CCA", "xB2E150", "xB32C4A", "xB5BED4", "xB9EBE6", "xBA5529", "xBBEAA1", "xBCE332", "xBD1C16",
         "xBD5993", "xC48A06", "xC87A53", "xC943B1", "xCA855F", "xCAE0D2", "xCC0432", "xCE519C", "xD91602",
         "xE03FA1", "xE12C26", "xE18FD5", "xE1F55D", "xE21A78", "xE565E4", "xE853CA", "xF0B8A3", "xF21A84",
         "xF3B9CD", "xF55182", "xF63E3C", "xF87E36", "xFA85DD", "xFF4484", "x0C8C1E", "x104A1B", "x32C1E8",
         "x599378", "x5BDBD7", "x60D0E0", "x720E3F", "xA25988", "xC2B483", "xE050E0", "x0F0BCB", "x186A43",
         "x2FDA89", "x3E0347", "x499A08", "x6905BC", "x7A1679", "x80B020", "x8EF895", "x99646E", "x9A258F",
         "xCB0113", "xD1C9DA", "xE009D7", "xE011E0", "xE09060", "xE2C7D1", "x19152C", "x1ECFDA", "x24B968",
         "x6BDF5C", "x849047", "x969057", "x97B814", "x9A097B", "xBF549D", "xC414B6", "xF5D646", "x0FD328",
         "x1D287B", "x319F6B", "x376F7A", "x3CB54F", "x55EC85", "x5E4B3A", "x60D4AE", "x665380", "x86D676",
         "x8A4F16", "x9457C4", "x95EA60", "xA090E0", "xA57AFA", "xC9CF24", "xD8B670", "xF3EE0A", "xFB66D7",
         "x52EB9A", "x59E513", "x669A31", "x740ED1", "x795751", "x895074", "x8F5A6A", "x90BA49", "xC01080",
         "xC41BC3", "x31E0E0", "x706060", "xB0DFDF"]},
     "laws": [                                # Justinian's autocracy
         "law_professional_army",             # army_model: the paid field armies
         "law_appointed_bureaucrats",         # bureaucracy: salaried officials
         "law_caesaropapism",                 # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech: pagans, heretics and the Academy
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform: the coloni
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery: legal, but the Code eased manumission
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BYZ_1180", "tag": "BYZ", "name": "Byzantium", "subtitle": "Empire of Manuel I Komnenos, 1180",
     "description": "The Komnenian emperors rebuilt the empire after Manzikert: when Manuel I died in 1180 it held the Balkans from Sirmium and Dalmatia to Greece, Crete and Cyprus, and wrapped round Anatolia's western and northern coasts, while the Seljuk Sultanate of Rum held the plateau from Iconium and the Armenians the Cilician Taurus. Within a generation the Fourth Crusade took Constantinople.",
     "flag": "BYZ", "kind": "recognised", "tech_tier": 3,
     "capital_state": "STATE_EASTERN_THRACE", "capital_province": "xF0A020",   # Constantinople
     # at Manuel's death: the Balkans to the Danube and the Sava with Bosnia, Sirmium and Dalmatia
     # (Hungary took them back in 1181; Raska and Duklja were Serbian vassals), Greece, the islands,
     # Crete and Cyprus, and Anatolia's coasts (see the split states below)
     "territory": {"states": [
         "STATE_EASTERN_THRACE", "STATE_NORTHERN_THRACE", "STATE_WESTERN_THRACE", "STATE_BULGARIA",
         "STATE_DOBRUDJA", "STATE_MACEDONIA", "STATE_SKOPIA", "STATE_ALBANIA", "STATE_KOSOVO",
         "STATE_EASTERN_SERBIA", "STATE_BOSNIA", "STATE_THESSALIA", "STATE_ATTICA", "STATE_PELOPONNESE",
         "STATE_IONIAN_ISLANDS", "STATE_WEST_AEGEAN_ISLANDS", "STATE_EAST_AEGEAN_ISLANDS", "STATE_CRETE",
         "STATE_CYPRUS", "STATE_HUDAVENDIGAR", "STATE_AYDIN"],
                   "provinces": [   # the held parts of Dalmatia, Slavonia, Konya, Kastamonu, Trabzon, Crimea (_tools/borders/split.py)
         "x11A0E0", "xF9421B", "x1A4DF9", "x902161", "x04C595", "x1D4A61", "x375BA2", "x401060", "x47B8CA",
         "x55148F", "x56087A", "x601020", "x661DB3", "x669397", "x76C0DF", "x8505DE", "x8F7C3D", "xA4ED5C",
         "xB54481", "xC0A9EB", "xCB2093", "xE090A0", "xE8D503", "xF28CC2", "xF7871B", "xFA1AEF", "x449057",
         "x747BB5", "x7A7E06", "xBEBB3F", "xC1C893", "xE1E090", "xF040E0", "x001080", "x146DD9", "x9655BD",
         "xB526B3", "xB0DFDF"]},
     "laws": [                                # the Komnenian family state
         "law_peasant_levies",                # army_model: pronoia holders and mercenaries
         "law_hereditary_bureaucrats",        # bureaucracy: the Komnenian clan and its kin
         "law_caesaropapism",                 # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform: the paroikoi
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BYZ_HELLENES", "tag": "BYZ", "theme": "fantasy", "name": "Empire of the Hellenes", "subtitle": "Catherine the Great's Greek Project, 1782",
     "description": "In 1782 Catherine the Great proposed to Joseph II that they drive the Ottomans from Europe and restore the Byzantine Empire at Constantinople under her grandson Constantine, named and schooled in Greek for the throne. Austria was to take Serbia, Bosnia and Dalmatia, and the new Greek empire everything south of them, bound to Russia under the Romanovs.",
     # vanilla's own version: Russia's Greek Project (tsarpoints_events.7) creates BYZ with Russian as a
     # second primary culture and empire_of_the_hellenes_var, in personal union with Russia, which
     # makes the monarchy "Empire of the Hellenes" with the Russian-eagle flag BYZ_rus
     "flag": "BYZ_rus", "variables": ["empire_of_the_hellenes_var"], "cultures": ["greek", "russian"],
     "overlord": "RUS", "subject_type": "personal_union",
     "kind": "recognised", "tech_tier": 3,
     "capital_state": "STATE_EASTERN_THRACE", "capital_province": "xF0A020",   # Constantinople
     # the plan's share of European Turkey: Rumelia, Bulgaria, Macedonia, Albania, Greece and the
     # Ottoman islands; Serbia, Bosnia and Kosovo were Austria's share, the Ionian Islands Venice's
     "territory": {"states": [
         "STATE_EASTERN_THRACE", "STATE_NORTHERN_THRACE", "STATE_WESTERN_THRACE", "STATE_BULGARIA",
         "STATE_DOBRUDJA", "STATE_MACEDONIA", "STATE_SKOPIA", "STATE_ALBANIA", "STATE_THESSALIA",
         "STATE_ATTICA", "STATE_PELOPONNESE", "STATE_WEST_AEGEAN_ISLANDS", "STATE_EAST_AEGEAN_ISLANDS",
         "STATE_CRETE"]},
     "laws": [                                # Catherine's Russia
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_caesaropapism",                 # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "ZAN_1856", "tag": "ZAN", "name": "Zanzibar", "subtitle": "Sultanate of Zanzibar, 1856",
     "description": "Sultan Said of Oman moved his court to Zanzibar in 1840 to rule the clove plantations and the caravan trade of the Swahili coast. When he died in 1856 his sons split the realm: Majid took Zanzibar and the African coast, an Omani Arab sultanate over a Swahili land, and Britain confirmed the partition in 1861.",
     "flag": "ZAN", "kind": "unrecognised", "tech_tier": 4,
     # as vanilla's zanzibar.1 makes it: Oman's African land (its 1836 parts of the Zanzibar and Kenya
     # states; it held none of Tanganyika, Lindi or the Rift Valley), an Arab Ibadi ruling class
     "cultures": ["bedouin"], "religion": "ibadi",
     "capital_state": "STATE_ZANZIBAR", "capital_province": "xE020B0",   # Zanzibar town
     "territory": {"provinces": [
         "x16F859", "x414325", "x438029", "x6021AF", "x60A0AF", "x65FD48", "x6B7D25", "x7D05E3", "x93DC46",
         "xA06030", "xA50F53", "xE020B0", "xE0D920", "xE60324", "xF87B77",   # Zanzibar
         "x21A090", "x6B52F1", "x9E9F57", "xA02190", "xC52E48", "xC53497", "xE23000"]},   # the Kenyan coast
     "laws": [                                # Oman's 1836 laws, which create_country's origin passes on
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slave_trade",                   # slavery: the East African slave trade
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "PRC_1871", "tag": "PRC", "name": "Paris Commune", "subtitle": "Commune of Paris, 1871",
     "description": "After France's defeat by Prussia, the National Guard of Paris refused to give up its cannon and the city elected its own Commune in March 1871. For two months it separated church and state, ran abandoned workshops as cooperatives and let women organise, until the Versailles army retook Paris in the Bloody Week of May.",
     "flag": "PRC_communist", "kind": "recognised", "tech_tier": 1,
     # as vanilla's paris_commune.1 makes it: the city's two provinces and the Commune's laws
     "capital_state": "STATE_ILE_DE_FRANCE", "capital_province": "x71DA2E",
     "territory": {"provinces": ["x71DA2E", "x906000"]},
     "laws": [
         "law_revolutionary_guard",           # army_model: the National Guard
         "law_communal_administration",       # bureaucracy
         "law_total_separation",              # church_and_state
         "law_national_supremacy",            # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_council_republic",              # governance_principles: the socialist council (vanilla's
                                              # event makes it one during a socialist revolution)
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_national_guard",                # internal_security
         "law_commercialized_agriculture",    # land_reform
         "law_dedicated_police",              # policing
         "law_proportional_taxation",         # taxation
         "law_protectionism",                 # trade_policy
         "law_compulsory_primary_school",     # childrens_rights
         "law_right_of_assembly",             # free_speech
         "law_regulatory_bodies",             # labor_rights
         "law_factory_councils",              # labour_associations
         "law_closed_borders",                # migration
         "law_women_in_the_workplace",        # rights_of_women
         "law_slavery_banned",                # slavery
     ]},
    {"id": "MCH_CLIQUE", "theme": "warlord", "tag": "MCH", "name": "Fengtian Clique", "subtitle": "Warlord Era, 1916",
     "description": "Zhang Zuolin's Manchurian army ruled the Three Eastern Provinces from Mukden, fought its way into Beijing twice and fell apart when the Japanese killed him in 1928.",
     "flag": "MCH", "kind": "unrecognised", "tech_tier": 4,
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_SOUTHERN_MANCHURIA", "STATE_SHENGJING"]},   # the name needs Mukden's state
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "ZHI_CLIQUE", "theme": "warlord", "tag": "ZHI", "name": "Zhili Clique", "subtitle": "Warlord Era, 1916",
     "description": "Feng Guozhang's and Cao Kun's generals of the Beiyang Army held the capital province round Beijing and, between 1920 and 1924, the Beiyang government itself.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_ZHILI"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "AHU_CLIQUE", "theme": "warlord", "tag": "AHU", "name": "Anhui Clique", "subtitle": "Warlord Era, 1916",
     "description": "Duan Qirui's faction of the Beiyang Army ran the Beijing government with Japanese loans until the Zhili-Anhui War of 1920 broke it.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_SOUTHERN_ANHUI"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "SHN_CLIQUE", "theme": "warlord", "tag": "SHN", "name": "Shanxi Clique", "subtitle": "Warlord Era, 1916",
     "description": "Yan Xishan, the 'model governor', ruled mountainous Shanxi from 1911 to 1949, the longest of all the warlords, building railways and arsenals of his own.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_SHANXI"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "SHA_CLIQUE", "theme": "warlord", "tag": "SHA", "name": "Shandong Clique", "subtitle": "Warlord Era, 1916",
     "description": "Zhang Zongchang, the 'Dogmeat General', held Shandong for the Fengtian Clique in the mid-1920s, notorious even among warlords.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_SHANDONG"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "GNG_CLIQUE", "theme": "warlord", "tag": "GNG", "name": "Guangxi Clique", "subtitle": "Warlord Era, 1916",
     "description": "Lu Rongting's Old Guangxi Clique and then Li Zongren's and Bai Chongxi's New one made Guangxi the strongest army of the south.",
     "flag": "CHI_dictatorship", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Kuomintang's flag, of the New Guangxi Clique
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_GUANGXI"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "YUE_CLIQUE", "theme": "warlord", "tag": "YUE", "name": "Guangdong Clique", "subtitle": "Warlord Era, 1916",
     "description": "Chen Jiongming's Guangdong army made Canton the base of Sun Yat-sen's southern governments, then turned on Sun in 1922.",
     "flag": "CHI_dictatorship", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Kuomintang's flag, of the Canton government
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_GUANGDONG"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "YUN_CLIQUE", "theme": "warlord", "tag": "YUN", "name": "Yunnan Clique", "subtitle": "Warlord Era, 1916",
     "description": "Cai E and Tang Jiyao's Yunnan army rose against Yuan Shikai's empire in 1915 and kept the southwest province its own.",
     "flag": "BEI_dictatorship", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the 18-star Iron Blood flag of Yunnan's 1915-16 National Protection Army
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_YUNNAN"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "GUI_CLIQUE", "theme": "warlord", "tag": "GUI", "name": "Guizhou Clique", "subtitle": "Warlord Era, 1916",
     "description": "Guizhou's poor highland generals, often clients of Yunnan, ruled the province through the opium trade.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_GUIZHOU"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "SIH_CLIQUE", "theme": "warlord", "tag": "SIH", "name": "Sichuan Clique", "subtitle": "Warlord Era, 1916",
     "description": "Liu Xiang, Liu Wenhui and a dozen rival generals divided rich Sichuan among themselves and fought over it for twenty years.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_SICHUAN"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "HNA_CLIQUE", "theme": "warlord", "tag": "HNA", "name": "Hunan Clique", "subtitle": "Warlord Era, 1916",
     "description": "Tan Yankai's and Zhao Hengti's Hunan, caught between north and south, declared its own provincial constitution in 1922.",
     "flag": "CHI_republic", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 4,   # the Beiyang Five-Coloured flag, flown by the northern cliques
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_HUNAN"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "XIN_CLIQUE", "theme": "warlord", "tag": "XIN", "name": "Xinjiang Clique", "subtitle": "Warlord Era, 1916",
     "description": "Yang Zengxin ruled Xinjiang from Urumqi as a near-independent satrapy from 1912, keeping it out of the civil wars until his murder in 1928.",
     "flag": "XIN", "kind": "unrecognised", "tech_tier": 4,
     # as vanilla's warlord_china_events.100 makes it: its home state, a general's presidential
     # republic, and china_shatters, which the clique names need
     "global_variables": ["china_shatters"],
     "territory": {"states": ["STATE_TIANSHAN"]},
     "laws": [                                # as vanilla's warlord_setup_effect leaves them: Qing's laws under a general
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "COM_COMANCHERIA", "tag": "COM", "theme": "fantasy", "name": "Comancheria", "subtitle": "The Comanche empire as a state",
     "description": "At their height in the 1840s the Comanche ruled the southern plains from the Arkansas River to the Texas hill country, raiding deep into Mexico and trading horses, captives and buffalo hides across the West. Here the bands' council becomes a standing state, recognised by no one but its own.",
     "flag": "COM", "kind": "unrecognised", "tech_tier": 6,
     # its name needs only a country that is not decentralised; its land is vanilla's 1836 Comancheria
     "territory": {"vanilla_1836": "COM"},
     "laws": [
         "law_peasant_levies",                # army_model: the warriors
         "law_hereditary_bureaucrats",        # bureaucracy: the chiefs' kin
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                      # governance_principles (vanilla's chiefdom is for
                                              # decentralised countries only)
         "law_serfdom",                       # land_reform
         "law_closed_borders",                # migration
         "law_consumption_based_taxation",    # taxation
         "law_isolationism",                  # trade_policy
         "law_slave_trade",                   # slavery: the captive trade
     ]},
    {"id": "HRO_MAHARERO", "tag": "HRO", "name": "Hereroland", "subtitle": "Maharero's paramountcy, 1870",
     "description": "After the Herero broke the Nama Orlam's hold at Otjimbingwe in 1863, Maharero of Okahandja made himself paramount chief over the cattle-herding Herero of central Namibia, the strongest power between the Kunene and the Orange until he signed a German treaty of protection in 1885.",
     "flag": "HRO", "kind": "unrecognised", "tech_tier": 7,
     # its name needs only a country that is not decentralised; its land is vanilla's 1836 Herero
     "capital_state": "STATE_HEREROLAND",
     "territory": {"vanilla_1836": "HRO"},
     "laws": [
         "law_peasant_levies",                # army_model: the warriors
         "law_hereditary_bureaucrats",        # bureaucracy: the chiefs' kin
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                      # governance_principles (vanilla's chiefdom is for
                                              # decentralised countries only)
         "law_serfdom",                       # land_reform
         "law_closed_borders",                # migration
         "law_consumption_based_taxation",    # taxation
         "law_isolationism",                  # trade_policy
         "law_debt_slavery",                  # slavery: as vanilla's 1836 history
     ]},
    {"id": "TSW_BOTSWANA", "tag": "TSW", "name": "Botswana", "subtitle": "Republic of Botswana, 1966",
     "description": "The Bechuanaland Protectorate, which Khama III and the Tswana chiefs had asked Britain for in 1885 to keep out the Boers and Rhodes, became independent as the Republic of Botswana in 1966 under Seretse Khama, a multiracial democracy that found diamonds a year later.",
     "flag": "anp_TSW_botswana", "flag_in_game": True, "kind": "recognised", "tech_tier": 7,
     "capital_state": "STATE_BOTSWANA",
     "territory": {"states": ["STATE_BOTSWANA"],   # without the Caprivi Strip (Katima Mulilo), South West Africa's
                   "exclude_provinces": ["x3D4350", "x773A13", "x4401C5", "x6001D0", "xF92485", "x0DDFB8"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship: Seretse Khama's non-racialism
         "law_universal_suffrage",            # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_protected_speech",              # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_peasant_proprietorship",        # land_reform: tribal land held in common
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy: the Southern African Customs Union
         "law_slavery_banned",                # slavery
     ]},
    {"id": "RUS_USSR", "tag": "RUS", "name": "Union of Soviet Socialist Republics", "subtitle": "Soviet Union, 1945",
     "description": "Victory over Germany left the Soviet Union at its greatest extent: the Baltic states, eastern Poland, Bessarabia and northern Bukovina, Carpathian Ruthenia, the north of East Prussia, Finland's Karelia, Tuva and all of Sakhalin, ruled from Moscow by Stalin's one-party state and its planned economy.",
     "flag": "RUS_soviet_union", "kind": "recognised", "tech_tier": 3, "rank": "great_power",
     # vanilla names a council-republic Russia the Soviet Union once it is a Great Power holding 15
     # states outside Russian homelands, which its land soon makes it
     "capital_state": "STATE_MOSCOW",
     "territory": {"states": [
         "STATE_TALINN", "STATE_TARTU", "STATE_RIGA", "STATE_COURLAND", "STATE_VILNIUS",
         "STATE_EAST_KARELIA", "STATE_KOLA", "STATE_INGRIA", "STATE_MOSCOW", "STATE_VOLHYNIA",
         "STATE_KIEV", "STATE_ORYOL", "STATE_SMOLENSK", "STATE_MOGILEV", "STATE_ARKHANGELSK",
         "STATE_NOVGOROD", "STATE_CRIMEA", "STATE_KHARKOV", "STATE_KURSK", "STATE_TVER", "STATE_CHERSON",
         "STATE_VOLOGDA", "STATE_MINSK", "STATE_ROSTOV", "STATE_PERM", "STATE_KAZAN", "STATE_URALSK",
         "STATE_KHIVA", "STATE_SEMIRECHE", "STATE_JETISY", "STATE_AKMOLINSK", "STATE_FERGANA",
         "STATE_MERZ", "STATE_SYRDARYA", "STATE_AKTOBE", "STATE_KALMYKIA", "STATE_NORTH_CAUCASUS",
         "STATE_TAURIDA", "STATE_TAMBOV", "STATE_RYAZAN", "STATE_VITEBSK", "STATE_PSKOV",
         "STATE_YAROSLAVL", "STATE_NIZHNY_NOVGOROD", "STATE_VYATKA", "STATE_UFA", "STATE_SURGUT",
         "STATE_KRASNOYARSK", "STATE_ALTAI", "STATE_BURYATIA", "STATE_KOLYMA", "STATE_AMUR",
         "STATE_CHELYABINSK", "STATE_ELIZAVETPOL", "STATE_STAVROPOL", "STATE_CHUVASHIA", "STATE_CHERNIHIV",
         "STATE_NENETSIA", "STATE_TULA", "STATE_KOSTROMA", "STATE_URAL", "STATE_TOMSK", "STATE_TUVA",
         "STATE_TOBOLSK", "STATE_UPPER_YENISEYSK", "STATE_OB", "STATE_KAMCHATKA", "STATE_OKHOTSK",
         "STATE_YAKUTSK", "STATE_TRANS_BAIKAL", "STATE_IRKUTSK", "STATE_DAGESTAN", "STATE_KUBAN",
         "STATE_ARMENIA", "STATE_AZERBAIJAN", "STATE_GREATER_CAUCASUS", "STATE_SAMARA", "STATE_SARATOV",
         "STATE_ASTRAKHAN", "STATE_UZBEKIA", "STATE_TAJIKISTAN", "STATE_KIRGHIZIA", "STATE_TURKMENIA",
         "STATE_OUTER_MANCHURIA", "STATE_SAKHALIN", "STATE_EAST_GALICIA", "STATE_BESSARABIA"],
                   "provinces": [   # the held parts of West Karelia, Oulu, Brest, Lithuania, East Prussia, Bukovina, Ruthenia (_tools/borders/split.py)
         "x0A00AC", "x1E964A", "x208001", "x315CDB", "x3CFB81", "x43E91D", "x63EE78", "x65EF3B", "x74C1F3",
         "x85EBD4", "xAB4A30", "xAD3FF9", "xBB0055", "xBC376C", "xD093D4", "xBCEB2E", "xCCDC03", "x157352",
         "x18020B", "x1917E9", "x241A22", "x66FB56", "x6D7F7E", "x75F1B4", "x7E7F58", "x806161", "x84294C",
         "x84FE3D", "x862F77", "x8ABE62", "x936BF9", "xA201E3", "xA6BED3", "xA93262", "xAB3AC5", "xAC6FAE",
         "xB338E8", "xBCB94C", "xBFDF20", "xC15AD8", "xC1D9C0", "xC3FA73", "xCB21FD", "xCCD197", "xDE471E",
         "xE06176", "xE87D11", "xF02643", "x0980C8", "x0B6577", "x21F318", "x232B98", "x406DC9", "x4177AF",
         "x4678E5", "x577C69", "x6175AD", "x629C46", "x7A5D64", "x8060A0", "x80D858", "x95171C", "xA8FF51",
         "xA916E3", "xAF73F2", "xBFE867", "xC0A0A0", "xCC4C28", "xCD7291", "xE0B943", "x1E73B9", "x2399A2",
         "x40A0A0", "x4121A0", "x72FDF3", "x975566", "x981EBE", "xC020A0", "x31A0A0", "x7E6263", "xFFCCDA",
         "x359378", "xA0531B", "xC85CD0", "xD0E061"]},
     "laws": [
         "law_mass_conscription",
         "law_appointed_bureaucrats",
         "law_state_atheism",
         "law_multicultural",
         "law_single_party_state",
         "law_council_republic",
         "law_command_economy",
         "law_public_schools",
         "law_public_health_insurance",
         "law_secret_police",
         "law_collectivized_agriculture",
         "law_militarized_police",
         "law_graduated_taxation",
         "law_isolationism",
         "law_compulsory_primary_school",
         "law_outlawed_dissent",
         "law_worker_protections",
         "law_corporatized_unions",
         "law_closed_borders",
         "law_women_in_the_workplace",
         "law_slavery_banned",
     ]},
    {"id": "CHI_PRC", "tag": "CHI", "name": "People’s Republic of China", "subtitle": "Founded 1949",
     "description": "Mao Zedong proclaimed the People's Republic from the Gate of Heavenly Peace on 1 October 1949, as the Communist armies drove the Nationalists from the mainland to Taiwan. By the year's end it held China from Manchuria to Xinjiang; Hainan fell the next spring and Tibet in 1950-51.",
     "flag": "CHI_communist", "kind": "recognised", "tech_tier": 4,
     "capital_state": "STATE_BEIJING",
     # mainland China at the end of 1949: not Taiwan, Hong Kong, Macau, Hainan, Tibet, Mongolia or the
     # lands Russia took in 1858-60
     "territory": {"states": [
         "STATE_DZUNGARIA", "STATE_TIANSHAN", "STATE_SICHUAN", "STATE_YUNNAN", "STATE_GUIZHOU",
         "STATE_ALXA", "STATE_HINGGAN", "STATE_GUANGXI", "STATE_BEIJING", "STATE_SHENGJING",
         "STATE_SOUTHERN_MANCHURIA", "STATE_NORTHERN_MANCHURIA", "STATE_SHANXI", "STATE_NINGXIA",
         "STATE_GANSU", "STATE_XIAN", "STATE_QINGHAI", "STATE_CHONGQING", "STATE_FUJIAN", "STATE_ZHEJIANG",
         "STATE_JIANGSU", "STATE_NANJING", "STATE_HENAN", "STATE_ZHILI", "STATE_JIANGXI",
         "STATE_SOUTHERN_ANHUI", "STATE_NORTHERN_ANHUI", "STATE_WESTERN_HUBEI", "STATE_EASTERN_HUBEI",
         "STATE_HUNAN", "STATE_SHANDONG", "STATE_SUZHOU"],
                   "provinces": [   # the held parts of Guangdong, Shaozhou (_tools/borders/split.py)
         "x19FD82", "x260389", "x2BDE7B", "x2C4C48", "x3131E0", "x475968", "x477755", "x489AB0", "x4E581C",
         "x7131E0", "x85E0D4", "x8C9358", "x9A21B1", "xA9B6D4", "xB0B061", "xC77200", "xF0B061", "xF98B04",
         "xFEBFD5", "x07C8D6", "x12DF0F", "x12F28E", "x242A48", "x31B061", "x40D43A", "x4CF229", "x845B19",
         "x8D6A1E", "x9C3F91", "xA0C90D", "xA613C9", "xAADB15", "xACD8B5", "xCD4039", "xD2A4C7", "xDFB220",
         "xE6F815", "xEA597E", "xEAB2D0", "xF070E0", "xF7C5ED"]},
     "laws": [
         "law_mass_conscription",
         "law_appointed_bureaucrats",
         "law_state_atheism",
         "law_multicultural",
         "law_single_party_state",
         "law_council_republic",
         "law_command_economy",
         "law_public_schools",
         "law_secret_police",
         "law_peasant_proprietorship",
         "law_militarized_police",
         "law_graduated_taxation",
         "law_isolationism",
         "law_outlawed_dissent",
         "law_corporatized_unions",
         "law_closed_borders",
         "law_women_in_the_workplace",
         "law_slavery_banned",
     ]},
    {"id": "KAZ_ALASH", "theme": "russian_civil_war", "tag": "KAZ", "name": "Alash Autonomy", "subtitle": "Alash Orda, 1917",
     "description": "After the February Revolution the Kazakh intelligentsia of the Alash party, Alikhan Bokeikhanov at their head, declared an autonomous Kazakh state within a democratic Russian republic in December 1917. It sided with the Whites in the civil war and was dissolved by the Bolsheviks in 1920.",
     "flag": "KAZ_republic", "kind": "recognised", "tech_tier": 3,
     "overlord": "RUS", "subject_type": "protectorate",
     # vanilla's name needs Russia to be neither a monarchy nor a council republic, as in 1917
     "overlord_trigger": "NOT = { country_has_monarchy_law = yes } NOT = { has_law_or_variant = law_type:law_council_republic }",
     "overlord_trigger_desc": "as a republic, but not a council republic",
     "territory": {"releasable": "KAZ"},
     "laws": [
         "law_national_militia",
         "law_elected_bureaucrats",
         "law_freedom_of_conscience",
         "law_national_supremacy",
         "law_universal_suffrage",
         "law_parliamentary_republic",
         "law_interventionism",
         "law_religious_schools",
         "law_national_guard",
         "law_tenant_farmers",
         "law_local_police",
         "law_per_capita_based_taxation",
         "law_protectionism",
         "law_right_of_assembly",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_slavery_banned",
     ]},
    {"id": "POR_UK", "theme": "congress_of_vienna", "tag": "POR", "name": "United Kingdom", "subtitle": "Portugal, Brazil and the Algarves, 1815",
     "description": "The Portuguese court fled Napoleon to Rio de Janeiro in 1808, and in 1815 the Prince Regent raised Brazil to a kingdom equal to Portugal, ruling both and the Algarves from Rio as one United Kingdom until Brazil declared its independence in 1822.",
     "flag": "POR_absolute_monarchy_uk", "kind": "recognised", "tech_tier": 3,
     # vanilla names a Portuguese monarchy the United Kingdom while it holds all of Rio and Sao Paulo
     # and there is no Brazil: Portugal's and Brazil's 1836 land, ruled from Rio (on vanilla, placing
     # it with tag override mode takes all of Brazil's land, which ends Brazil)
     "capital_state": "STATE_RIO_DE_JANEIRO",
     "territory": {"vanilla_1836": ["POR", "BRZ"]},
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_national_supremacy",
         "law_autocracy",
         "law_monarchy",
         "law_interventionism",
         "law_religious_schools",
         "law_national_guard",
         "law_latifundias",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_no_workers_rights",
         "law_combination_acts",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_slave_trade",
     ]},
    {"id": "FRA_BOURBON", "theme": "congress_of_vienna", "tag": "FRA", "name": "Kingdom of France", "subtitle": "Bourbon Restoration, 1815",
     "description": "After Waterloo Louis XVIII returned to rule France under the Charter of 1814, a constitutional monarchy with a chamber elected by the richest hundred thousand men and Catholicism as the religion of state. His brother Charles X pushed it back towards absolutism until the July Revolution of 1830 swept the senior Bourbons away.",
     "flag": "FRA_bourbon", "kind": "recognised", "tech_tier": 1,
     "variables": ["legitimist_restoration_var", "one_true_french_dynasty"],   # vanilla's Kingdom of France
     "capital_state": "STATE_ILE_DE_FRANCE",
     # France's 1836 land without the Algerian ports taken in 1830
     "territory": {"vanilla_1836": "FRA", "exclude_states": ["STATE_ALGIERS", "STATE_ORAN", "STATE_CONSTANTINE"]},
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_cultural_exclusion",
         "law_wealth_voting",
         "law_monarchy",
         "law_interventionism",
         "law_religious_schools",
         "law_national_guard",
         "law_peasant_proprietorship",
         "law_dedicated_police",
         "law_per_capita_based_taxation",
         "law_protectionism",
         "law_censorship",
         "law_combination_acts",
         "law_migration_controls",
         "law_women_own_property",
         "law_colonial_slavery",
         "law_poor_laws",
     ]},
    {"id": "LOM_1815", "theme": "congress_of_vienna", "tag": "LOM", "name": "Lombardy-Venetia", "subtitle": "Austrian kingdom, 1815",
     "description": "The Congress of Vienna gave Austria Lombardy and the former Venetian Republic as one Kingdom of Lombardy-Venetia, ruled for the Emperor by a viceroy in Milan and Venice. It rose in 1848, lost Lombardy to Piedmont in 1859 and Venetia to Italy in 1866.",
     "flag": "LOM", "kind": "recognised", "tech_tier": 2, "overlord": "AUS", "subject_type": "crown_land",
     "territory": {"states": ["STATE_LOMBARDY", "STATE_VENETIA"]},   # its name needs all of Venetia
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_interventionism",
         "law_religious_schools",
         "law_secret_police",
         "law_tenant_farmers",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_no_workers_rights",
         "law_guild_system",
         "law_migration_controls",
         "law_women_own_property",
         "law_slavery_banned",
     ]},
    {"id": "POL_CONGRESS", "theme": "congress_of_vienna", "tag": "POL", "name": "Congress Poland", "subtitle": "Kingdom of Poland, 1815",
     "description": "The Congress of Vienna made most of Napoleon's Duchy of Warsaw a Kingdom of Poland joined to Russia, the Tsar its king. It kept its own constitution, army and Sejm until the November Uprising of 1830, after which Russia ruled it ever more directly.",
     "flag": "POL_congress", "kind": "recognised", "tech_tier": 2, "overlord": "RUS", "subject_type": "personal_union",
     "territory": {"vanilla_1836": "POL"},   # vanilla's 1836 Congress Poland
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_freedom_of_conscience",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_manorialism",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_no_workers_rights",
         "law_combination_acts",
         "law_migration_controls",
         "law_women_own_property",
         "law_slavery_banned",
     ]},
    {"id": "FIN_GRAND_DUCHY", "theme": "napoleonic", "tag": "FIN", "name": "Grand Duchy of Finland", "subtitle": "Russian grand duchy, 1809",
     "description": "Russia took Finland from Sweden in 1809, and at the Diet of Porvoo Alexander I promised to keep its laws, Lutheran church and Swedish-speaking institutions. As a grand duchy with the Tsar as grand duke, it kept its own senate, currency and later its own army until 1917.",
     "flag": "FIN_subject_RUS", "flag_canton": "RUS", "kind": "recognised", "tech_tier": 2, "overlord": "RUS", "subject_type": "personal_union",
     "territory": {"vanilla_1836": "FIN"},   # vanilla's 1836 grand duchy, Old Finland included
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_national_supremacy",
         "law_oligarchy",
         "law_monarchy",
         "law_interventionism",
         "law_religious_schools",
         "law_tenant_farmers",
         "law_local_police",
         "law_per_capita_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_no_workers_rights",
         "law_combination_acts",
         "law_migration_controls",
         "law_slavery_banned",
     ]},
    {"id": "TSW_BECHUANALAND", "theme": "scramble_for_africa", "tag": "TSW", "name": "Bechuanaland", "subtitle": "British protectorate, 1885",
     "description": "To keep out the Transvaal Boers and Rhodes's companies, Khama III of the Bangwato and the other Tswana chiefs asked for British protection, and Britain declared the Bechuanaland Protectorate in 1885. The chiefs kept their own rule under a light British hand until independence as Botswana in 1966.",
     "flag": "anp_TSW_bechuanaland", "flag_canton": "GBR", "flag_in_game": True, "kind": "unrecognised", "tech_tier": 7, "overlord": "GBR", "subject_type": "protectorate",
     "capital_state": "STATE_BOTSWANA",
     "territory": {"states": ["STATE_BOTSWANA"],   # without the Caprivi Strip (Katima Mulilo), South West Africa's
                   "exclude_provinces": ["x3D4350", "x773A13", "x4401C5", "x6001D0", "xF92485", "x0DDFB8"]},
     "laws": [
         "law_peasant_levies",
         "law_hereditary_bureaucrats",
         "law_state_religion",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_right_of_assembly",
         "law_serfdom",
         "law_closed_borders",
         "law_consumption_based_taxation",
         "law_isolationism",
         "law_slavery_banned",
     ]},
    {"id": "FND_UNITED_PROVINCES", "theme": "spanish_american_independence", "tag": "FND", "name": "United Provinces of South America", "subtitle": "Congress of Tucuman, 1816",
     "description": "The Congress of Tucuman declared the independence of the United Provinces of South America in 1816, claiming the whole Viceroyalty of the Rio de la Plata from Buenos Aires: the Argentine provinces, the Banda Oriental, Paraguay and Upper Peru, most of which went their own ways within a decade.",
     "flag": "FND_united_provinces", "kind": "recognised", "tech_tier": 3,
     "formed_from": "ARG",   # vanilla's name needs it formed from Argentina (or the River Plate, Uruguay or Paraguay)
     "capital_state": "STATE_BUENOS_AIRES",
     # the Viceroyalty of the Rio de la Plata, as its successors held it in 1836
     "territory": {"vanilla_1836": ["ARG", "URU", "PRG", "BOL"]},
     "laws": [
         "law_national_militia",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_national_supremacy",
         "law_oligarchy",
         "law_presidential_republic",
         "law_interventionism",
         "law_religious_schools",
         "law_national_guard",
         "law_latifundias",
         "law_local_police",
         "law_per_capita_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_no_workers_rights",
         "law_combination_acts",
         "law_migration_controls",
         "law_legacy_slavery",
     ]},
    {"id": "ALD_REGENCY", "tag": "ALD", "name": "Regency of Algiers", "subtitle": "Deylik of Algiers, 1830",
     "description": "For three centuries the Regency of Algiers was an Ottoman province in name and a corsair state in fact, ruled by a dey chosen by the janissary corps over the beyliks of Oran, Titteri and Constantine. A French expedition took Algiers in 1830 and ended it.",
     "flag": "ALD_deylik", "kind": "unrecognised", "tech_tier": 4, "variables": ["algeria_deylik_restored"],
     # the Regency's three beyliks: all of the Algiers, Oran and Constantine states, which vanilla's
     # 1836 successors (Mascara, Constantine, the Ait Abbas and French Algiers) hold between them
     "capital_state": "STATE_ALGIERS",
     "territory": {"states": ["STATE_ALGIERS", "STATE_ORAN", "STATE_CONSTANTINE"]},
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_people_of_the_book",
         "law_subjecthood",
         "law_oligarchy",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_tenant_farmers",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_slave_trade",
     ]},
    {"id": "BUL_1230", "tag": "BUL", "name": "Bulgarian Empire", "subtitle": "Empire of Ivan Asen II, 1230",
     "description": "After his victory over Epirus at Klokotnitsa in 1230, Tsar Ivan Asen II ruled from Tarnovo an empire of three seas, 'from Adrianople to Durazzo', with Macedonia, Albania and the Belgrade lands, the greatest extent of the Second Bulgarian Empire.",
     "flag": "BUL_rome", "kind": "recognised", "tech_tier": 3, "variables": ["bul_proclaimed_bulgarian_empire"],
     "capital_state": "STATE_BULGARIA", "capital_province": "x71A0A0",   # Tarnovo
     "territory": {"states": [
         "STATE_BULGARIA", "STATE_DOBRUDJA", "STATE_NORTHERN_THRACE", "STATE_WESTERN_THRACE",
         "STATE_SKOPIA", "STATE_EASTERN_SERBIA"],
                   "provinces": [   # the held parts of Eastern Thrace, Macedonia, Albania (_tools/borders/split.py)
         "x115006", "x2073F0", "x01D060", "x506020", "x75CAD1", "x90E0A0", "xBA7B5B", "x51A061", "x5A148F",
         "x71C0E0", "x7BE071", "xC42EC6", "xC771E0", "xD0A061"]},
     "laws": [
         "law_peasant_levies",
         "law_hereditary_bureaucrats",
         "law_caesaropapism",
         "law_national_supremacy",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_serfdom",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_legacy_slavery",
     ]},
    {"id": "SRK_MATARAM", "tag": "SRK", "name": "Mataram", "subtitle": "Sultanate of Sultan Agung, 1645",
     "description": "Sultan Agung made Mataram the master of Java: from his court near Yogyakarta he conquered the east Javan ports, Surabaya and Madura, and the Sundanese highlands, failing only before Dutch Batavia and Banten. Its later quarrels let the Dutch split it into Surakarta and Yogyakarta in 1755.",
     "flag": "SRK", "kind": "unrecognised", "tech_tier": 4,
     "capital_state": "STATE_CENTRAL_JAVA",
     "territory": {"states": [
         "STATE_CENTRAL_JAVA", "STATE_EAST_JAVA"],
                   "provinces": [   # the held parts of West Java (_tools/borders/split.py)
         "x71D392", "x975BCA", "xA0DFEF", "xCE4107", "xD70117"]},   # its name needs all of Central Java
     "laws": [
         "law_peasant_levies",
         "law_hereditary_bureaucrats",
         "law_state_religion",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_serfdom",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_debt_slavery",
     ]},
    {"id": "GEO_KARTLI", "tag": "GEO", "name": "Kartli-Kakheti", "subtitle": "Kingdom of Heraclius II, 1783",
     "description": "Heraclius II united Kartli and Kakheti in 1762 and ruled eastern Georgia from Tiflis, placing it under Russian protection by the Treaty of Georgievsk in 1783. Persia sacked Tiflis in 1795, and Russia annexed the kingdom in 1801.",
     "flag": "GEO", "kind": "unrecognised", "tech_tier": 4,
     # vanilla names an unrecognised Georgia without Nationalism (no tier up to 4 has it) Kartli-Kakheti
     "capital_state": "STATE_GREATER_CAUCASUS",
     "territory": {"states": [
],
                   "provinces": [   # the held parts of Greater Caucasus (_tools/borders/split.py)
         "x3537D5", "x4A4DF9", "x9BC69B", "xC0CF80", "xD15CBD", "xD62036", "xF0E0DF", "xFB38B0", "xFB53B8"]},   # split: east of the Likhi range
     "laws": [
         "law_peasant_levies",
         "law_hereditary_bureaucrats",
         "law_caesaropapism",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_serfdom",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_censorship",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_slavery_banned",
     ]},
    {"id": "KAS_1822", "tag": "KAS", "name": "Jammu", "subtitle": "Gulab Singh's Jammu, 1822",
     "description": "Ranjit Singh made his Dogra general Gulab Singh raja of Jammu in 1822. Ruling for the Sikh Empire, he and his general Zorawar Singh conquered Ladakh and Baltistan, before Britain sold him the Vale of Kashmir in 1846.",
     "flag": "KAS", "kind": "unrecognised", "tech_tier": 4, "overlord": "PAN", "subject_type": "vassal",
     "territory": {"vanilla_1836": "KAS"},   # vanilla's 1836 Jammu, the Sikhs' vassal
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_freedom_of_conscience",
         "law_subjecthood",
         "law_autocracy",
         "law_monarchy",
         "law_traditionalism",
         "law_right_of_assembly",
         "law_tenant_farmers",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_no_workers_rights",
         "law_guild_system",
         "law_migration_controls",
         "law_no_womens_rights",
         "law_slavery_banned",
     ]},
    {"id": "AUS_1934", "tag": "AUS", "name": "Federal State of Austria", "subtitle": "Standestaat, 1934",
     "description": "Chancellor Engelbert Dollfuss shut down parliament, crushed the Social Democrats and in May 1934 made Austria a corporate state under the single Fatherland Front, Catholic and authoritarian. It lasted until Hitler's Anschluss in 1938.",
     "flag": "AUS_dictatorship", "kind": "recognised", "tech_tier": 2,
     "capital_state": "STATE_AUSTRIA",
     # the First Republic: Austria, Tyrol with Salzburg and Vorarlberg, Styria with Carinthia, and Burgenland
     "territory": {"states": ["STATE_AUSTRIA", "STATE_TYROL", "STATE_STYRIA"],
                   "provinces": ["x30A020", "xF0E001"]},   # Burgenland: Neusiedl and Mattersburg, Gussing
     "laws": [
         "law_professional_army",
         "law_appointed_bureaucrats",
         "law_state_religion",
         "law_national_supremacy",
         "law_single_party_state",
         "law_corporate_state",
         "law_interventionism",
         "law_religious_schools",
         "law_secret_police",
         "law_peasant_proprietorship",
         "law_dedicated_police",
         "law_proportional_taxation",
         "law_protectionism",
         "law_censorship",
         "law_regulatory_bodies",
         "law_corporatized_unions",
         "law_compulsory_primary_school",
         "law_migration_controls",
         "law_women_own_property",
         "law_slavery_banned",
         "law_public_health_insurance",
     ]},
    {"id": "GER_WEST", "theme": "cold_war", "tag": "GER", "name": "West Germany", "subtitle": "Bonn Republic, 1957-1990",
     "description": "The Federal Republic was founded in 1949 from the American, British and French zones, with its capital at Bonn. The Saar, a French protectorate, joined it in 1957. Its economic miracle made it Western Europe's largest economy, and it joined NATO and the European communities while the East stayed under Soviet rule.",
     "flag": "GER_modern", "kind": "recognised", "tech_tier": 2,
     "capital_state": "STATE_NORTH_RHINE", "capital_province": "x518021",   # Bonn
     # the Federal Republic with the Saar (1957-1990): not West Berlin, an exclave under the Western
     # Allies; North Schleswig was Denmark's and Eupen-Malmedy Belgium's from 1920
     "territory": {"states": [
         "STATE_RUHR", "STATE_RHINELAND", "STATE_WESTPHALIA", "STATE_HANNOVER", "STATE_ELBE",
         "STATE_HESSE", "STATE_BADEN", "STATE_WURTTEMBERG", "STATE_FRANCONIA", "STATE_BAVARIA"],
                   "provinces": [   # the held parts of Schleswig Holstein, Brunswick, North Rhine (_tools/borders/split.py)
         "x00C060", "x60809F", "x64824C", "x804160", "xBFCC21", "xE000A0", "x2180E0", "xA001E0", "xA61E6E",
         "x29CCD6", "x518021", "x8001E0", "x834B66", "x9F4072"]},
     "laws": [
         "law_mass_conscription",
         "law_elected_bureaucrats",
         "law_freedom_of_conscience",
         "law_cultural_exclusion",
         "law_universal_suffrage",
         "law_parliamentary_republic",
         "law_interventionism",
         "law_public_schools",
         "law_guaranteed_liberties",
         "law_commercialized_agriculture",
         "law_dedicated_police",
         "law_graduated_taxation",
         "law_free_trade",
         "law_protected_speech",
         "law_worker_protections",
         "law_right_to_associate",
         "law_compulsory_primary_school",
         "law_migration_controls",
         "law_womens_suffrage",
         "law_slavery_banned",
         "law_public_health_insurance",
         "law_old_age_pension",
     ]},
    {"id": "GER_REUNIFIED", "theme": "cold_war", "tag": "GER", "name": "Germany", "subtitle": "Reunified Germany, 1990",
     "description": "The Berlin Wall fell in November 1989, and on 3 October 1990 the five states of the East joined the Federal Republic. The Two Plus Four Treaty fixed its borders on the Oder and Neisse, and Berlin became its capital again.",
     "flag": "GER_modern", "kind": "recognised", "tech_tier": 2,
     # the Federal Republic and the former East: Germany within its 1990 borders, east to the Oder and Neisse
     "territory": {"states": [
         "STATE_RUHR", "STATE_RHINELAND", "STATE_WESTPHALIA", "STATE_HANNOVER", "STATE_ELBE",
         "STATE_BRUNSWICK", "STATE_HESSE", "STATE_BADEN", "STATE_WURTTEMBERG", "STATE_FRANCONIA",
         "STATE_BAVARIA", "STATE_SAXONY", "STATE_ANHALT", "STATE_MECKLENBURG"],
                   "provinces": [   # the held parts of Schleswig Holstein, North Rhine, Brandenburg, Pomerania, Lower Silesia (_tools/borders/split.py)
         "x00C060", "x60809F", "x64824C", "x804160", "xBFCC21", "xE000A0", "x29CCD6", "x518021", "x8001E0",
         "x834B66", "x9F4072", "x069CFB", "x61C0A0", "x76EF4E", "x82F9A8", "x83B1A8", "x9B9076", "x9E7304",
         "xA040A0", "xA65DA6", "xDF4020", "xF8D457", "x19AE19", "x567452", "xA04121", "xE1A03A", "x272E48",
         "x614121"]},
     "laws": [
         "law_mass_conscription",
         "law_elected_bureaucrats",
         "law_freedom_of_conscience",
         "law_cultural_exclusion",
         "law_universal_suffrage",
         "law_parliamentary_republic",
         "law_interventionism",
         "law_public_schools",
         "law_guaranteed_liberties",
         "law_commercialized_agriculture",
         "law_dedicated_police",
         "law_graduated_taxation",
         "law_free_trade",
         "law_protected_speech",
         "law_worker_protections",
         "law_right_to_associate",
         "law_compulsory_primary_school",
         "law_migration_controls",
         "law_womens_suffrage",
         "law_slavery_banned",
         "law_public_health_insurance",
         "law_old_age_pension",
     ]},
    {"id": "POL_PRL", "tag": "POL", "name": "Poland", "subtitle": "Polish People's Republic, 1952",
     "description": "Poland was moved west at the end of the Second World War: the Soviet Union kept its eastern lands to the Curzon line, and Poland took Germany's lands east of the Oder and Neisse, Danzig and the south of East Prussia, expelling their Germans. Its Communist rulers named it the Polish People's Republic in 1952; it lasted until 1989.",
     "flag": "POL_republic", "kind": "recognised", "tech_tier": 2,
     # Poland's post-1945 borders: the Oder-Neisse line, with Stettin and Swinemunde west of the Oder,
     # and the Curzon line in the east (Bialystok and Przemysl kept; Grodno, Brest and Lwow Soviet)
     "territory": {"states": [
         "STATE_GREATER_POLAND", "STATE_MAZOVIA", "STATE_LESSER_POLAND", "STATE_WEST_GALICIA",
         "STATE_POSEN", "STATE_WEST_PRUSSIA", "STATE_UPPER_SILESIA"],
                   "provinces": [   # the held parts of East Prussia, Pomerania, Brandenburg, Lower Silesia (_tools/borders/split.py)
         "x47C900", "x5428E6", "x6E8875", "x7A6061", "x7D6DC3", "x9FD037", "xABC4AE", "xAEA6D6", "xBF9F20",
         "xC04521", "xEEF586", "x0180A0", "x3C26DD", "x3E3572", "x6A53CF", "x8001A0", "x86E6F2", "x89A2A9",
         "x8C6982", "x8D1E12", "xA0C020", "xA9BD82", "xCDEAE4", "xD4C37D", "xEF5730", "x28CEC2", "x514C51",
         "x60BF20", "xB90BFF", "xF77289", "x1B72C9", "x6E617F", "x732DC0", "x94D624", "xC00121", "xC108EA",
         "xCE74AB"]},
     "laws": [
         "law_mass_conscription",
         "law_appointed_bureaucrats",
         "law_total_separation",
         "law_national_supremacy",
         "law_single_party_state",
         "law_council_republic",
         "law_command_economy",
         "law_public_schools",
         "law_secret_police",
         "law_peasant_proprietorship",
         "law_militarized_police",
         "law_graduated_taxation",
         "law_protectionism",
         "law_outlawed_dissent",
         "law_corporatized_unions",
         "law_closed_borders",
         "law_women_in_the_workplace",
         "law_slavery_banned",
         "law_public_health_insurance",
         "law_old_age_pension",
     ]},
    {"id": "POL_1922", "tag": "POL", "name": "Poland", "subtitle": "Second Polish Republic, 1922",
     "description": "Reborn in 1918, Poland fought its way to its borders: Greater Poland rose against Germany, the Treaty of Riga split Belarus and Ukraine with the Soviets in 1921, Upper Silesia was divided after a plebiscite, and Wilno was annexed in 1922. Danzig was a free city outside it. It lasted until the German and Soviet invasions of 1939.",
     "flag": "POL_republic", "kind": "recognised", "tech_tier": 2,
     # Poland's 1922-1939 borders: the Posen and West Prussian lands (the Corridor, without Danzig and
     # without the strips Germany kept), East Upper Silesia, Galicia, Volhynia, the Wilno lands and
     # western Belarus to the Riga line
     "territory": {"states": [
         "STATE_GREATER_POLAND", "STATE_MAZOVIA", "STATE_LESSER_POLAND", "STATE_WEST_GALICIA",
         "STATE_EAST_GALICIA", "STATE_VOLHYNIA", "STATE_VILNIUS", "STATE_BREST"],
                   "provinces": [   # the held parts of Posen, West Prussia, Upper Silesia, Minsk, Vitebsk, Riga (_tools/borders/split.py)
         "x1FA1E1", "x2141A0", "x2E6001", "x41E0A0", "x635336", "x999CEE", "xC02121", "xE513C0", "xF962B2",
         "xFCC7B7", "x178C99", "x374AC3", "x41A021", "x55FD02", "x611F2F", "x945000", "xBAF66D", "x5E9091",
         "x7B2F62", "x821F52", "x28C9D9", "x2FD0B1", "x416161", "x4B3105", "x80E0A0", "x6CEBE0", "x9126B4",
         "xA42E0B", "xD4812D", "xBF2060"]},
     "laws": [
         "law_mass_conscription",
         "law_appointed_bureaucrats",
         "law_freedom_of_conscience",
         "law_national_supremacy",
         "law_universal_suffrage",
         "law_parliamentary_republic",
         "law_interventionism",
         "law_public_schools",
         "law_right_of_assembly",
         "law_tenant_farmers",
         "law_dedicated_police",
         "law_graduated_taxation",
         "law_protectionism",
         "law_worker_protections",
         "law_right_to_associate",
         "law_compulsory_primary_school",
         "law_migration_controls",
         "law_womens_suffrage",
         "law_slavery_banned",
         "law_public_health_insurance",
     ]},
    {"id": "PLC_1619", "tag": "PLC", "name": "Poland-Lithuania", "subtitle": "Polish-Lithuanian Commonwealth, 1619",
     "description": "The Commonwealth of the Two Nations joined the Kingdom of Poland and the Grand Duchy of Lithuania under one elected king and a Sejm of the nobility. After the Truce of Deulino in 1619 it reached its greatest extent, from the Baltic to the Dnieper's left bank and from Livonia to the Black Sea steppe.",
     "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_GREATER_POLAND",   # Warsaw, the royal seat from 1596
     # the Crown and the Grand Duchy after the Truce of Deulino: Royal Prussia with Warmia and Elbing,
     # Livonia with Riga and Dorpat (Pernau Swedish from 1617), Smolensk, Seversk and the left-bank
     # Ukraine to Poltava; not the fiefs of Ducal Prussia and Courland
     "territory": {"states": [
         "STATE_GREATER_POLAND", "STATE_MAZOVIA", "STATE_LESSER_POLAND", "STATE_WEST_GALICIA",
         "STATE_EAST_GALICIA", "STATE_VOLHYNIA", "STATE_POSEN", "STATE_WEST_PRUSSIA", "STATE_LITHUANIA",
         "STATE_VILNIUS", "STATE_BREST", "STATE_MINSK", "STATE_MOGILEV", "STATE_VITEBSK",
         "STATE_CHERNIHIV", "STATE_KIEV", "STATE_RIGA"],
                   "provinces": [   # the held parts of East Prussia, Smolensk, Pskov, Oryol, Kharkov, Tartu (_tools/borders/split.py)
         "x5428E6", "x6E8875", "x7A6061", "xEEF586", "x03673A", "x1A2893", "x219D59", "x25D843", "x534355",
         "x6100EC", "x74F08E", "x93DF31", "x9BF7E1", "xACF404", "xC0A060", "xD8537A", "xECBC4D", "xFBBA8C",
         "x4C8BB8", "x6D38D7", "x9ECE91", "xD1D45B", "x53EF9C", "x93157C", "xC0DF60", "xFEFF16", "x1458A6",
         "x270CD8", "x2C6090", "x3ACCE8", "x7EAE07", "x817D22", "xBCC260", "xC482AD", "xCB4129", "xCD72A1",
         "xDAAE11", "xE08061", "xE682D3", "xE6CADD", "x0121A0", "x01A021", "x297D54", "x6D20F8", "xB9FF4E",
         "xBCF2BB", "xBF6060", "xD5B5D2"]},
     "laws": [
         "law_peasant_levies",
         "law_hereditary_bureaucrats",
         "law_freedom_of_conscience",
         "law_national_supremacy",
         "law_landed_voting",
         "law_monarchy",
         "law_traditionalism",
         "law_religious_schools",
         "law_serfdom",
         "law_local_police",
         "law_land_based_taxation",
         "law_mercantilism",
         "law_no_workers_rights",
         "law_slavery_banned",
     ]},
    {"id": "SER_2003", "tag": "SER", "name": "Serbia and Montenegro", "subtitle": "State Union, 2003",
     "description": "In 2003 the Federal Republic of Yugoslavia became the State Union of Serbia and Montenegro, a loose union of two republics with Kosovo under UN administration. Montenegro voted to leave in 2006, ending the last remnant of Yugoslavia.",
     "flag": "SER", "kind": "recognised", "tech_tier": 3, "variables": ["serbian_montenegro"],
     # Serbia with Vojvodina and Kosovo, and Montenegro; vanilla puts Vojvodina's Srem in Slavonia
     "territory": {"states": ["STATE_EASTERN_SERBIA", "STATE_WESTERN_SERBIA", "STATE_KOSOVO", "STATE_MONTENEGRO",
                              "STATE_DELVIDEK"],
                   "provinces": ["x902161"]},   # Srem: Sremska Mitrovica and Zemun
     "laws": [
         "law_professional_army",
         "law_elected_bureaucrats",
         "law_total_separation",
         "law_multicultural",
         "law_universal_suffrage",
         "law_parliamentary_republic",
         "law_interventionism",
         "law_public_schools",
         "law_guaranteed_liberties",
         "law_peasant_proprietorship",
         "law_dedicated_police",
         "law_graduated_taxation",
         "law_protectionism",
         "law_protected_speech",
         "law_worker_protections",
         "law_right_to_associate",
         "law_compulsory_primary_school",
         "law_migration_controls",
         "law_womens_suffrage",
         "law_slavery_banned",
         "law_public_health_insurance",
         "law_old_age_pension",
     ]},
    {"id": "SAF_UNION", "theme": "british_empire", "tag": "SAF", "name": "Union of South Africa", "subtitle": "British dominion, 1910",
     "description": "After the Boer War, Britain joined the Cape, Natal and the two conquered Boer republics into one self-governing dominion in 1910, ruled by a white electorate. It took German South West Africa in 1915 and governed it as a mandate.",
     "flag": "SAF", "variables": ["highest_on_highveld"], "overlord": "GBR", "subject_type": "dominion",
     "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_CAPE_COLONY",
     "territory": {"states": ["STATE_CAPE_COLONY", "STATE_EASTERN_CAPE", "STATE_NORTHERN_CAPE", "STATE_VRYSTAAT",
                              "STATE_TRANSVAAL", "STATE_ZULULAND", "STATE_NAMAQUALAND", "STATE_HEREROLAND"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "TRN_COLONY", "theme": "british_empire", "tag": "TRN", "name": "Transvaal Colony", "subtitle": "Crown colony, 1902",
     "description": "Britain annexed the South African Republic in the Boer War and ruled it as a crown colony from Pretoria under Lord Milner, rebuilding the gold mines of the Rand with imported Chinese labour, until it joined the Union in 1910.",
     "flag": "TRN_subject_GBR", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "territory": {"states": ["STATE_TRANSVAAL"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "TAS_VDL", "theme": "british_empire", "tag": "TAS", "name": "Van Diemen’s Land", "subtitle": "Penal colony, 1825",
     "description": "Separated from New South Wales in 1825, Van Diemen's Land was Britain's harshest penal colony, run by Governor Arthur with convict labour and a police state, while settlers dispossessed the Palawa in the Black War. It took the name Tasmania in 1856.",
     "flag": "TAS_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_TASMANIA", "territory": {"states": ["STATE_TASMANIA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_secret_police",                 # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SAR_SARDINIA", "theme": "napoleonic", "tag": "SAR", "name": "Sardinia", "subtitle": "The court at Cagliari, 1799",
     "description": "When France took Piedmont in 1798, King Charles Emmanuel IV fled to his island of Sardinia, the one part of his realm the French never reached. The House of Savoy ruled from Cagliari under British naval protection until Napoleon's fall restored it to Turin in 1814.",
     "flag": "anp_SAR_sardinia", "kind": "recognised", "tech_tier": 2, "territory": {"states": ["STATE_SARDINIA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                       # land_reform: Sardinia's feudal rights lasted to the 1830s
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "DAL_DALMATIA", "tag": "DAL", "theme": "fantasy", "name": "Dalmatia", "subtitle": "Italo-Dalmatian principality",
     "description": "A principality of the Adriatic's Romance-speaking coast: the old Dalmatian cities of Zara, Spalato and Ragusa and the Bocche di Cattaro, whose Latin townsmen and Croat hinterland never fell under one crown of their own.",
     "kind": "recognised", "tech_tier": 2,   # Austria's, which holds Dalmatia in 1836
     # Dalmatia with Ragusa, and the Bocche di Cattaro (Kotor), Austria's one province in Montenegro's state in 1836
     "territory": {"states": ["STATE_DALMATIA"], "provinces": ["x90A0E0"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "FEO_THEODORO", "tag": "FEO", "theme": "fantasy", "name": "Theodoro", "subtitle": "Principality of the Crimean Goths",
     "description": "The Gothic principality of Theodoro held Mangup and the Crimea's southern mountains until the Ottomans took it in 1475. Here it survived and spread over most of the peninsula, an Orthodox realm of the last Goths between the steppe and the sea.",
     "kind": "recognised", "tech_tier": 3,   # Russia's, which holds the Crimea in 1836
     "capital_province": "xB0DFDF",           # Sevastopol's, with Mangup
     # the Crimea without its northern steppe (Perekop) and Kerch itself: the mountains, the south
     # coast, Simferopol, Yevpatoriia and Feodosiia
     "territory": {"provinces": ["x87516C", "x1C2E4D", "x9426E7", "x61F467", "xF56D13", "x31E0E0", "xB0DFDF"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "FLK_FALKLANDS", "theme": "british_empire", "tag": "FLK", "name": "Falkland Islands", "subtitle": "British crown colony, 1841",
     "description": "Britain reasserted its claim to the islands in 1833, driving out the Argentine garrison, and made them a crown colony in 1841 with its capital at Stanley. Sheep farming by the Falkland Islands Company became their living.",
     "flag": "FLK", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 1,   # Britain's
     "territory": {"states": ["STATE_SOUTH_ATLANTIC_ISLANDS"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "FLK_MALVINAS", "tag": "FLK", "name": "Islas Malvinas", "subtitle": "Vernet's settlement, 1829",
     "description": "Buenos Aires named Luis Vernet the islands' Political and Military Commander in 1829, over his settlement at Puerto Soledad. His seizure of American sealers brought the USS Lexington down on it in 1831, and Britain took the islands in 1833.",
     "flag_of": "ARG", "overlord": "ARG", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 3,   # Argentina's
     "territory": {"states": ["STATE_SOUTH_ATLANTIC_ISLANDS"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "GEN_REPUBLIC", "tag": "GEN", "name": "Genoa", "subtitle": "Most Serene Republic, 1768",
     "description": "Ruled by its Doge and the great banking families, Genoa had been one of the great sea powers of the Middle Ages. By 1768, when it sold Corsica to France, it was left with Liguria, from Ventimiglia to Sarzana, until Napoleon made it the Ligurian Republic in 1797.",
     "kind": "recognised", "tech_tier": 2,   # Sardinia's, which holds Liguria in 1836
     "capital_province": "x904061",
     # Liguria: Genoa, Savona and the Riviera di Ponente to Ventimiglia, the Riviera di Levante to Sarzana
     "territory": {"provinces": ["x904061", "x5F6BAA", "x54728A", "xF08021"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "GEN_LIGURIAN", "theme": "napoleonic", "tag": "GEN", "name": "Ligurian Republic", "subtitle": "French sister republic, 1797",
     "description": "Bonaparte's Italian campaign ended the old Republic of Genoa in 1797, and the Convention of Mombello remade it as the Ligurian Republic on the French model, a sister republic of France. Napoleon annexed it to the French Empire in 1805.",
     "flag": "GEN_ligurian", "overlord": "FRA", "subject_type": "puppet", "kind": "recognised", "tech_tier": 2, "extra_technologies": ["napoleonic_warfare"],
     "capital_province": "x904061",
     "territory": {"provinces": ["x904061", "x5F6BAA", "x54728A", "xF08021"]},   # Liguria, as the old republic's
     "laws": [
         "law_professional_army",             # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_total_separation",              # church_and_state
         "law_national_supremacy",            # citizenship
         "law_census_voting",                 # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "GUY_BRITISH", "theme": "british_empire", "tag": "GUY", "name": "Guyana", "subtitle": "British Guiana, 1831",
     "description": "Britain took Demerara, Essequibo and Berbice from the Dutch in the Napoleonic Wars and joined them as British Guiana in 1831, a sugar colony worked by slaves until 1834 and then by indentured labourers from India. Venezuela claimed everything west of the Essequibo.",
     "flag": "GUY_british", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 1,   # Britain's
     # Britain's 1836 part of the Guianas
     "territory": {"provinces": [
         "x1F5190", "x218011", "x24A66B", "x350473", "x3A069F", "x41552E", "x4AE8F7", "x518580", "x63ABD4",
         "x6816FF", "x6B802F", "x6C6251", "x719492", "x734F81", "x7B4B5E", "x805A8C", "x8E31E8", "x9A88B5",
         "x9FEDF7", "xA00111", "xA22A4C", "xA350D5", "xA52CE3", "xAA1153", "xADE6C2", "xB1960A", "xB21306",
         "xB3512B", "xBB88B5", "xC0C0D0", "xD0678B", "xD0BA2B", "xE600F3", "xE7864B", "xE85635", "xFAE8C5"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "GUY_ESEQUIBA", "period": "post_1836", "tag": "GUY", "name": "Guayana Esequiba", "subtitle": "Venezuela's claim west of the Essequibo",
     "description": "Venezuela has claimed everything west of the Essequibo river since the 1840s, as the old Spanish border. An arbitral award gave almost all of it to Britain in 1899, which Venezuela rejected in 1962; the Geneva Agreement of 1966 left the dispute open, and it remains so.",
     "flag_of": "VNZ", "overlord": "VNZ", "subject_type": "colony", "theme": "cold_war",
     "kind": "recognised", "tech_tier": 3,   # Venezuela's
     "capital_province": "x6C6251",          # the Essequibo coast (Anna Regina)
     # Britain's 1836 Guiana west of the Essequibo river
     "territory": {"states": [
],
                   "provinces": [   # the held parts of Guayana (_tools/borders/split.py)
         "x24A66B", "x350473", "x41552E", "x4AE8F7", "x518580", "x6816FF", "x6C6251", "x805A8C", "x9A88B5",
         "x9FEDF7", "xA350D5", "xAA1153", "xADE6C2", "xB21306", "xB3512B", "xC0C0D0", "xD0678B", "xD0BA2B",
         "xE7864B", "xE85635", "xFAE8C5"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_colonial_administration",       # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "HRZ_EYALET", "tag": "HRZ", "name": "Herzegovina", "subtitle": "Eyalet of Ali Pasha Rizvanbegovic, 1833",
     "description": "Ali Pasha Rizvanbegovic, the Herzegovinian captain who stood by the Sultan against Husein Gradascevic's Bosnian uprising, was rewarded in 1833 with Herzegovina as an eyalet of its own, ruled from Mostar. He governed it almost as a hereditary prince until Omer Pasha's army deposed and killed him in 1851.",
     "flag": "HRZ_monarchy", "overlord": "TUR", "subject_type": "puppet",   # a vassal needs an unrecognized overlord
     "kind": "recognised", "tech_tier": 4,   # the Ottomans'
     "capital_province": "x5F13FD",          # Mostar
     # the Herzegovina sanjak: Mostar, Stolac and Nevesinje, Trebinje and Gacko, Ljubuski, Kalinovik's
     # uplands and Niksic; not the Bosnian Sanjak's Konjic and Foca or the Sandzak's Pljevlja
     "territory": {"provinces": ["x5F13FD", "x9021E0", "xAC2DD3", "x1121E0", "xF5F6C2"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "LIV_ORDER", "tag": "LIV", "name": "Livonian Order", "subtitle": "Terra Mariana, 1435",
     "description": "The Livonian branch of the Teutonic Knights conquered the pagan Livs, Latvians and Estonians in the 13th century and ruled Old Livonia as Terra Mariana, the Virgin's land, beside the bishops of Riga, Dorpat and Osel-Wiek. In 1435 they joined in the Livonian Confederation, which lasted until the Livonian War broke it up in 1561.",
     "flag": "LIV_theocracy", "kind": "recognised", "tech_tier": 3,   # Russia's, which holds Livonia in 1836
     "religion": "catholic", "cultures": ["east_german", "latvian", "estonian"],
     # Old Livonia: Courland and Semigallia, Livonia with Riga and Dunaburg, Dorpat and Estonia to Narva
     "territory": {"states": ["STATE_COURLAND", "STATE_RIGA", "STATE_TARTU", "STATE_TALINN"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power: the knights elect their Master
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_theocracy",                     # governance_principles
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "MCD_MACEDON", "tag": "MCD", "name": "Macedonia", "subtitle": "Kingdom of Macedon, 336 BC",
     "description": "Philip II made Macedon the master of Greece: he built the phalanx, took Amphipolis and the gold mines of Philippi, ruled Thessaly as its archon, conquered Thrace to the Haemus and crushed Athens and Thebes at Chaeronea in 338 BC. He was murdered at Aigai in 336, and his son Alexander set out for Persia two years later.",
     "flag": "MCD", "kind": "recognised", "tech_tier": 4,   # the Ottomans', which hold Macedonia in 1836
     # Lower and Upper Macedonia with Lynkestis (Bitola), Chalcidice, the Strymon and Philippi to the Nestos,
     # Thessaly (not Epirus) and Thrace to the Haemus with Philippopolis; not Paeonia, a vassal, or
     # the Greek cities of the Black Sea and Thasos
     "territory": {"states": [
         "STATE_MACEDONIA"],
                   "provinces": [   # the held parts of Thessalia, Western Thrace, Northern Thrace, Skopia (_tools/borders/split.py)
         "x80D060", "xACFFA7", "xE6E868", "x0261AB", "x6181D2", "xB2249C", "xBE51B7", "xEDECFB", "xF02020",
         "x0DE556", "x15CDCD", "x6E7192", "x95BCE8", "x9D0D6C", "xC7D441", "xF021A0", "xF0A0E0", "xE0118B"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_tenant_farmers",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "MOV_GREAT_MORAVIA", "tag": "MOV", "name": "Great Moravia", "subtitle": "Mojmir's principality, 833",
     "description": "Mojmir I drove Pribina out of Nitra in 833 and joined his Moravians and the Nitra principality into Great Moravia, the first great Slav state. Cyril and Methodius brought it Slavonic letters in 863, and under Svatopluk it ruled from Bohemia to the Vistula before the Magyars destroyed it around 907.",
     "flag": "MOV_monarchy", "kind": "recognised", "tech_tier": 2,   # Austria's, which holds Moravia in 1836
     "cultures": ["czech", "slovak"],
     # Moravia and the Nitra principality: western and central Slovakia to the Hron
     "territory": {"states": [
         "STATE_MORAVIA"],
                   "provinces": [   # the held parts of Slovakia (_tools/borders/split.py)
         "x082416", "x51306A", "x516161", "x695F42", "x853117", "x90E0E0", "xB386BA", "xCA932B", "xD06161",
         "xFC6F14"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "NOL_NORTHUMBERLAND", "tag": "NOL", "theme": "fantasy", "name": "Northumberland", "subtitle": "Principality under the British crown",
     "description": "A Northumbria restored as a principality of its own beneath the British crown: the old kingdom's lands from the Humber to the Tweed, Deira and Bernicia, York and Durham, its coal, wool and shipyards ruled by its own prince at York.",
     "flag": "NOL_monarchy", "overlord": "GBR", "subject_type": "protectorate",   # a vassal needs an unrecognized overlord
     "kind": "recognised", "tech_tier": 1,   # Britain's
     "territory": {"states": ["STATE_YORKSHIRE"]},   # Yorkshire and the North East, from the Humber to the Tweed
     "laws": [
         "law_professional_army",             # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_monarchy",                                # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "NOL_REPUBLIC", "tag": "NOL", "theme": "fantasy", "name": "Northumbria", "subtitle": "Northumbrian Republic",
     "description": "An independent Northumbria within the old kingdom's widest bounds, from the Humber and the Mersey to the Forth, as in the days of Edwin and Oswald: a republic of the industrial North, governed from York by the mill towns, coalfields and shipyards of Yorkshire, Lancashire, Tyneside, Lothian and the Clyde.",
     "flag": "NOL_republic", "kind": "recognised", "tech_tier": 1,   # Britain's
     # the Anglo-Saxon kingdom at its widest: Deira and Bernicia, Lancashire and Cumbria north of the
     # Mersey, and southern Scotland to the Forth and Clyde (Lothian, the Borders, Galloway and
     # Strathclyde); Alba's land north of them excluded
     "territory": {"states": [
         "STATE_YORKSHIRE", "STATE_LANCASHIRE"],
                   "provinces": [   # the held parts of Lowlands (_tools/borders/split.py)
         "x0B53FA", "x20E080", "x363883", "x676072", "x80F634", "xA06080", "xA0E080", "xB2A15E", "xD01BE2",
         "xDCD566"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_state_religion",                # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",                  # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "PRO_COUNTY", "tag": "PRO", "name": "Provence", "subtitle": "County of Provence, 1480",
     "description": "Under the Angevin counts Provence was a land of its own, ruled from Aix with Marseille as its port, until Good King Rene died in 1480. His nephew Charles of Maine left it to Louis XI the next year, and in 1486 it was joined to France.",
     "flag": "PRO_monarchy", "kind": "recognised", "tech_tier": 1,   # France's, which holds Provence in 1836
     # Provence west of the Var; Nice and Barcelonnette were Savoy's from 1388
     "territory": {"states": [
],
                   "provinces": [   # the held parts of Provence (_tools/borders/split.py)
         "x3040E0", "x31C0DF", "x6D5E3F", "xB040E0", "xB0C060", "xB0C0E0", "xC03918"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                      # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SAA_PROTECTORATE", "tag": "SAA", "name": "Saar Protectorate", "subtitle": "French protectorate, 1947",
     "description": "France detached the Saar from its zone of occupied Germany in 1947 as a protectorate in customs and currency union with France, under a French High Commissioner and its own government. In 1955 its voters rejected a European statute, and it joined West Germany in 1957.",
     "flag": "SAA", "overlord": "FRA", "subject_type": "protectorate",
     "kind": "recognised", "tech_tier": 2,   # Prussia's, which holds the Saar in 1836
     "territory": {"provinces": ["x904020"]},   # Saarbrucken, Saarlouis and Neunkirchen
     "laws": [
         "law_professional_army",             # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_commercialized_agriculture",    # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_graduated_taxation",            # taxation
         "law_protectionism",                 # trade_policy
         "law_worker_protections",            # labor_rights
         "law_womens_suffrage",               # rights_of_women
         "law_public_health_insurance",       # health_system
     ]},
    {"id": "SLA_DUCHY", "tag": "SLA", "theme": "fantasy", "name": "Silesia", "subtitle": "Duchy of Silesia",
     "description": "A Silesia that never passed to Bohemia, Austria or Prussia: the Piast duchies of the Oder united into one Polish-German duchy, from the Lusatian marches through Breslau and the Upper Silesian coalfield to Troppau and Teschen, ruled from Breslau.",
     "flag": "SLA_monarchy", "kind": "recognised", "tech_tier": 2,   # Prussia's, which holds Silesia in 1836
     # Lower and Upper Silesia, with Austrian Silesia (Troppau, Teschen)
     "territory": {"states": ["STATE_LOWER_SILESIA", "STATE_UPPER_SILESIA"], "provinces": ["xF0E080", "x10DFDF"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_tenant_farmers",               # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "TBZ_EMPIRE", "tag": "TBZ", "name": "Trebizond", "subtitle": "Empire of the Grand Komnenoi, c. 1350",
     "description": "Founded in 1204 by Alexios Komnenos as Constantinople fell to the Crusaders, the Empire of Trebizond held the Pontic coast for two and a half centuries, rich on the silk road through Tabriz. It was the last Byzantine state to fall, to Mehmed II in 1461.",
     "flag": "TBZ_monarchy", "kind": "recognised", "tech_tier": 4,   # the Ottomans', which hold the Pontus in 1836
     "capital_province": "x9655BD",          # Trabzon's
     # the Pontic coast from Oinaion (Unye) to Lazia, with Chaldia; not Samsun and Sinope, lost in 1214,
     # or the Turkmen-held inland (Sebinkarahisar, Bayburt)
     "territory": {"provinces": ["x146DD9", "x9655BD", "xAE07E3", "xA88EEC", "x001080", "xB526B3"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_serfdom",                      # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "VRD_PRINCIPALITY", "tag": "VRD", "theme": "fantasy", "name": "Macedonia", "subtitle": "Bulgarian principality on the Vardar",
     "description": "A Macedonia the Bulgarian Exarchate and the Internal Macedonian Revolutionary Organization might have won: the Vardar valley from Skopje to Bitola and Ohrid made a Bulgarian principality of its own, as the Treaty of San Stefano briefly promised in 1878.",
     "kind": "recognised", "tech_tier": 4,   # the Ottomans', which hold the Vardar in 1836
     "territory": {"states": ["STATE_SKOPIA"]},   # the Vardar valley: Skopje, Veles, Shtip, Bitola, Ohrid
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "VRD_REPUBLIC", "tag": "VRD", "name": "Macedonia", "subtitle": "Republic of Macedonia, 1995",
     "description": "Vardar Macedonia left Yugoslavia peacefully in 1991. Greece objected to its name and its first flag, the Vergina Sun, so it joined the United Nations in 1993 as the Former Yugoslav Republic of Macedonia and in 1995 adopted a new flag, the eight-rayed sun. The Prespa Agreement of 2018 made it North Macedonia.",
     "flag": "VRD_republic", "kind": "recognised", "tech_tier": 4,   # the Ottomans', which hold the Vardar in 1836
     "territory": {"states": ["STATE_SKOPIA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_universal_suffrage",            # distribution_of_power
         "law_parliamentary_republic",        # governance_principles
         "law_interventionism",               # economic_system
         "law_public_schools",                # education_system
         "law_guaranteed_liberties",          # internal_security
         "law_protected_speech",              # free_speech
         "law_commercialized_agriculture",    # land_reform
         "law_dedicated_police",              # policing
         "law_graduated_taxation",            # taxation
         "law_protectionism",                 # trade_policy
         "law_worker_protections",            # labor_rights
         "law_compulsory_primary_school",     # children's rights
         "law_migration_controls",            # migration
         "law_womens_suffrage",               # rights_of_women
         "law_slavery_banned",                # slavery
         "law_public_health_insurance",       # health_system
         "law_old_age_pension",               # welfare
     ]},
    {"id": "VRM_REPUBLIC", "tag": "VRM", "name": "Vermont", "subtitle": "Vermont Republic, 1777",
     "description": "The settlers of the New Hampshire Grants, led by Ethan Allen's Green Mountain Boys, declared Vermont an independent republic in 1777, claimed by both New York and New Hampshire. Its constitution was the first to abolish adult slavery and to give the vote to men without property. It joined the Union as the fourteenth state in 1791.",
     "flag": "VRM", "kind": "recognised", "tech_tier": 1,   # the United States', which hold Vermont in 1836
     "territory": {"states": ["STATE_VERMONT"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_universal_suffrage",            # distribution_of_power: every man, property or not
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_presidential_republic",         # governance_principles: an elected governor
         "law_homesteading",                  # land_reform
         "law_no_migration_controls",         # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery: the 1777 constitution banned adult slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "TUS_ETRURIA", "theme": "napoleonic", "tag": "TUS", "name": "Etruria", "subtitle": "Napoleonic kingdom, 1801",
     "description": "Napoleon turned the Grand Duchy of Tuscany into the Kingdom of Etruria in 1801 and gave it to the Bourbon princes of Parma in exchange for Louisiana, a French client until he annexed it outright in 1807.",
     "flag": "TUS_subject", "flag_canton": "FRA", "flag_canton_scale": [0.337, 0.337], "overlord": "FRA", "subject_type": "puppet",
     "kind": "recognised", "tech_tier": 3, "extra_technologies": ["napoleonic_warfare"], "territory": {"states": ["STATE_TUSCANY"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "UKR_FREE_TERRITORY", "theme": "russian_civil_war", "tag": "UKR", "name": "Free Territory", "subtitle": "Makhnovshchina, 1918",
     "description": "Nestor Makhno's Revolutionary Insurgent Army held the steppe around Huliaipole from 1918 to 1921 as a stateless territory of free soviets and peasant communes, fighting Whites, nationalists and finally the Bolsheviks who destroyed it.",
     "flag": "UKR_free_state", "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_TAURIDA",
     # as in vanilla's Russian civil war, which gives the anarchists all of Cherson and Taurida
     # (rcw_reserve_black_heartland in 05_russian_civil_war_scripted_effects)
     "territory": {"states": ["STATE_CHERSON", "STATE_TAURIDA"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_total_separation",              # church_and_state
         "law_multicultural",                 # citizenship
         "law_anarchy",                       # distribution_of_power
         "law_cooperative_ownership",         # economic_system
         "law_public_schools",                # education_system
         "law_protected_speech",              # free_speech
         "law_council_republic",              # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_peasant_proprietorship",        # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_women_in_the_workplace",        # rights_of_women
         "law_slavery_banned",                # slavery
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "SCA_KALMAR", "tag": "SCA", "name": "Kalmar Union", "subtitle": "Union of the three crowns, 1397",
     "description": "Queen Margaret of Denmark united the crowns of Denmark, Norway and Sweden at Kalmar in 1397, ruling from Copenhagen over Scandinavia, Finland, Iceland and Greenland. Swedish revolts strained it for a century until Gustav Vasa broke away in 1523.",
     "flag": "SCA_kalmar_union", "formed_from": "DEN", "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_ZEALAND",
     "territory": {"states": ["STATE_ZEALAND", "STATE_JUTLAND", "STATE_SCANIA", "STATE_GOTLAND", "STATE_GOTALAND",
                              "STATE_SVEALAND", "STATE_NORRLAND", "STATE_EASTERN_NORWAY", "STATE_WESTERN_NORWAY",
                              "STATE_NORTHERN_NORWAY", "STATE_ICELAND", "STATE_GREENLAND", "STATE_UUSIMAA",
                              "STATE_OSTROBOTHNIA", "STATE_KUOPIO", "STATE_OULU", "STATE_ALAND", "STATE_WEST_KARELIA",
                              "STATE_SCHLESWIG_HOLSTEIN"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_professional_navy",             # navy_model
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SAV_LYON", "tag": "SAV", "theme": "fantasy", "name": "Lyon", "subtitle": "The Franco-Provençal lands",
     "description": "The Franco-Provençal country between the Saône, the Alps and Lake Geneva once formed the Kingdom of Burgundy, but never a nation of its own. Here it is one republic around Lyon, the silk capital of Europe, with Savoy, the Aosta valley and French Switzerland.",
     "flag": "SAV", "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_RHONE",
     "territory": {"states": ["STATE_SAVOY"],
                   "provinces": [   # Rhone's Francoprovencal, Piedmont's Francoprovencal, West Switzerland's Francoprovencal, Franche Comte's Francoprovencal
                           "x1B4B66", "x30C060", "x3369C6", "x71A804", "x7516B6", "x8E88DA", "xB04060",
                           "xEF4060", "x90C060", "xD08060", "xA042B5", "x117FE0", "xF00060"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "SAV_ROMANDY", "theme": "napoleonic", "tag": "SAV", "name": "Romandy", "subtitle": "Lemanic Republic, 1798",
     "description": "In January 1798 the Vaudois threw off the rule of Bern and, with French troops at hand, proclaimed the Lemanic Republic on the shores of Lake Geneva. It lasted three months before joining the Helvetic Republic as the canton of Léman.",
     "flag": "SAV", "kind": "recognised", "tech_tier": 2, "capital_state": "STATE_WEST_SWITZERLAND",
     "territory": {"provinces": [   # West Switzerland's Francoprovencal
             "xD08060", "xA042B5", "x117FE0"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_national_supremacy",            # citizenship
         "law_census_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "PNI_RIOGRANDENSE", "theme": "ragamuffin_war", "tag": "PNI", "name": "Riograndense Republic", "subtitle": "Ragamuffin War, 1836",
     "description": "The ranchers of Rio Grande do Sul rose against the Empire in the Ragamuffin War and declared a republic at Piratini in 1836 under Bento Gonçalves. With freedmen lancers and Garibaldi at sea, it held out for nearly ten years until the peace of Ponche Verde in 1845.",
     "flag": "PNI", "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_RIO_GRANDE_DO_SUL"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_presidential_republic",         # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "CTR_JULIANA", "theme": "ragamuffin_war", "tag": "CTR", "name": "Catharinense Republic", "subtitle": "Juliana Republic, 1839",
     "description": "In July 1839 the Ragamuffins and Garibaldi took the port of Laguna and proclaimed the Juliana Republic, confederated with Rio Grande, over the Santa Catarina coast. Imperial forces retook Laguna that November.",
     "flag": "CTR", "kind": "recognised", "tech_tier": 3, "territory": {"provinces": [   # Santa Catarina's Sulista
             "xC550DC", "x8A5C63", "x8D6AA3", "xDF5E13", "x09803F", "x9937ED", "x9DE26B", "x3066EF",
             "x02483B", "x06999F", "x2DA91C", "xC7B370", "x600573", "xEDCD15", "xA57238"]},
     "laws": [
         "law_national_militia",              # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_presidential_republic",         # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "ARG_RIVER_PLATE", "theme": "napoleonic", "tag": "ARG", "name": "River Plate", "subtitle": "British invasions, 1806",
     "description": "In 1806 and 1807 British expeditions seized Buenos Aires and then Montevideo, hoping to open the Spanish River Plate to British trade. The creole militias drove them out, and the victory fed the push for independence.",
     "flag": "ARG_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     # what the British held, Buenos Aires (1806) and Montevideo, Maldonado and Colonia (1807), widened into two
     # solid blocks for play: the city's hinterland from San Isidro and Lujan to Quilmes and Ensenada, and the
     # Uruguayan coast from Colonia through San Jose, Montevideo and Canelones to Maldonado
     "territory": {"provinces": [
             "x365A5B", "xB42CFD", "xB0C090", "x43859F", "x257F09", "xAF5FC7", "x9FC353", "xCA746C", "x3724A0",
             "xBE8BB1",
             "x302DDA", "x4934E2", "xA46ED2", "x490187", "x449F06", "x4E1442", "x49D0F9", "xE69F06", "x3588C8",
             "xFEBAD0", "x3EA75C", "xE25670", "x104529", "x3F05CB", "xD45E0C", "x754BF8"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "ECU_QUITO", "period": "early_modern", "theme": "enlightenment", "tag": "ECU", "name": "Quito", "subtitle": "Royal Audiencia of Quito",
     "description": "Spain ruled the northern Andes from Quito through a royal audiencia from 1563, reaching from Pasto and Popayán in the north to the Amazon missions of Maynas, a land of highland haciendas and Indian tribute.",
     "flag": "ECU_subject", "flag_canton": "SPA", "overlord": "SPA", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_ECUADOR", "STATE_PASTAZA", "STATE_CAUCA"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "URU_CISPLATINA", "theme": "spanish_american_independence", "tag": "URU", "name": "Cisplatina", "subtitle": "Province of the Empire of Brazil, 1821",
     "description": "Portugal annexed the Banda Oriental in 1821 as the Cisplatine Province, kept by Brazil after independence. The Thirty-Three Orientals rose in 1825 and, after a war with Argentina, Uruguay won its independence in 1828.",
     "flag": "URU_subject_BRZ", "overlord": "BRZ", "subject_type": "puppet", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_URUGUAY"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "URU_BANDA_ORIENTAL", "period": "early_modern", "theme": "enlightenment", "tag": "URU", "name": "Banda Oriental", "subtitle": "Spanish east bank of the Uruguay",
     "description": "The east bank of the Uruguay river was a Spanish borderland against Portuguese Brazil, ruled from Montevideo, founded in 1724, and under the 1777 treaty of San Ildefonso it reached north over the plains of the Ibicuí to the Jesuit Seven Missions, until Portugal took them in 1801.",
     "flag": "URU_subject_SPA", "overlord": "SPA", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_URUGUAY"], "provinces": [   # the Seven Missions, Sao Borja to Santo Angelo
             "x783434", "x38A72A", "x7678F5", "x5F39AB", "x161E6F", "x16C462", "x7F701B",
             # and between them and the Uruguay state, the land the 1777 treaty of San Ildefonso gave Spain, which
             # drains to the Uruguay: Itaqui, Uruguaiana, Alegrete, Manoel Viana, Santiago, Sao Francisco de Assis,
             # Jaguari, Quarai, Rosario do Sul, Santana do Livramento, Dom Pedrito, Sao Gabriel (Spain's Batovi),
             # Bage (Santa Tecla) and Acegua; not Santa Maria, Lavras, Cacapava or Jaguarao, on Portugal's side
             "x8F1635", "x0445FE", "x9D8150", "x6E0564", "xB88B11", "xE5C3BD", "xE933B3", "xA41E15",
             "xED55D2", "xF0F96F", "x38328C", "x118F07", "x1956D3", "x5F9728", "xD9D235"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BOL_CHARCAS", "period": "early_modern", "theme": "enlightenment", "tag": "BOL", "name": "Charcas", "subtitle": "Royal Audiencia of Charcas",
     "description": "From La Plata (Sucre) the Audiencia of Charcas governed Upper Peru and the silver mountain of Potosí, the richest mine in the world, with the Tucumán country to the south under its rule until 1783.",
     "flag": "BOL_subject_SPA", "overlord": "SPA", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "territory": {"vanilla_1836": "BOL", "states": ["STATE_TUCUMAN", "STATE_JUJUY"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "PEU_VICEROYALTY", "tag": "PEU", "name": "Peru", "subtitle": "Viceroyalty of Peru, 1784",
     "description": "Shorn of New Granada in 1739 and of Charcas and the River Plate in 1776, the viceroyalty kept Lima, the old capital of Spanish South America. After Túpac Amaru II's great rising of 1780 was crushed, the Bourbon reforms of 1784 divided it into intendancies under the viceroy.",
     "flag": "PEU_subject_SPA", "overlord": "SPA", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "capital_state": "STATE_LIMA", "territory": {"releasable": "PEU"},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "BOL_UPPER_PERU", "period": "early_modern", "theme": "spanish_american_independence", "tag": "BOL", "name": "Upper Peru", "subtitle": "Highlands under Lima",
     "description": "The Spanish called the highlands of Charcas Upper Peru, ruled from Lima until 1776 and again during the wars of independence, when royalist armies from Peru held La Paz and Potosí until Sucre's victory in 1825.",
     "flag": "BOL_subject", "flag_canton": "PEU", "overlord": "PEU", "subject_type": "colony",
     "kind": "recognised", "tech_tier": 3,
     "overlord_subject_of": "SPA",   # vanilla's Upper Peru name needs PEU to be SPA's direct subject
     "territory": {"vanilla_1836": "BOL"},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_legacy_slavery",                # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "VNZ_KLEIN_VENEDIG", "tag": "VNZ", "name": "Klein-Venedig", "subtitle": "Welser colony, 1528",
     "description": "Charles V pledged Venezuela to the Welser banking house of Augsburg in 1528. From Coro its German governors hunted for El Dorado across the Llanos and traded in slaves, until the Crown revoked the grant in 1546.",
     "flag": "VNZ_monarchy", "overlord": "AUS", "subject_type": "chartered_company", "kind": "recognised", "tech_tier": 3,
     "capital_state": "STATE_ZULIA", "territory": {"states": ["STATE_ZULIA", "STATE_MIRANDA"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slave_trade",                   # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "ALK_ALYASKA", "tag": "ALK", "theme": "fantasy", "name": "Alyaska", "subtitle": "Independent Russian America",
     "description": "Had the Russian settlers of Novo-Arkhangelsk broken from St Petersburg instead of being sold to the United States in 1867, Russian America might have lived on as a free Russian republic on the Pacific.",
     "flag": "ALK", "kind": "recognised", "tech_tier": 3, "territory": {"states": ["STATE_ALASKA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "ALK_YANKEE", "tag": "ALK", "theme": "fantasy", "name": "Alaska", "subtitle": "Yankee Alaska",
     "description": "Bought from Russia in 1867 and filled by the Klondike and Nome gold rushes, Alaska was settled by Americans from the lower states. Here its Yankee settlers govern it as a republic of their own.",
     "flag": "ALK", "cultures": ["yankee"], "kind": "recognised", "tech_tier": 2, "territory": {"states": ["STATE_ALASKA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_racial_segregation",            # citizenship
         "law_wealth_voting",                 # distribution_of_power
         "law_laissez_faire",                 # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_presidential_republic",         # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "ALK_RAC", "tag": "ALK", "name": "Russian American Company", "subtitle": "Russian America, 1799",
     "description": "Chartered by Paul I in 1799, the Russian-American Company ran the fur trade of Alaska from Novo-Arkhangelsk, forcing Aleut hunters into its service, until Russia sold Alaska to the United States in 1867.",
     "flag": "ALK_russian_company", "overlord": "RUS", "subject_type": "chartered_company", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_ALASKA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "CRO_SLAVONIA", "tag": "CRO", "name": "Croatia-Slavonia", "subtitle": "Kingdom of Croatia-Slavonia, 1868",
     "description": "The Triune Kingdom's Croatian and Slavonian lands kept their own Ban and Sabor under the Habsburg crown, autonomous within Hungary from 1868 and joined by the Military Frontier in 1881, while Dalmatia stayed Austrian.",
     "flag": "CRO_dictatorship", "overlord": "AUS", "subject_type": "crown_land", "kind": "recognised", "tech_tier": 2,
     "territory": {"states": ["STATE_CROATIA", "STATE_SLAVONIA"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_census_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "UBD_GOVERNORATES", "tag": "UBD", "name": "Baltic Governorates", "subtitle": "Ostsee Governorates, 1795",
     "description": "With Courland's annexation in 1795 Russia held all three Baltic governorates, Estland, Livland and Courland. The Tsars left them to their German knighthoods, who kept their own diets, courts and Lutheran church, freed the Estonian and Latvian serfs without land in 1816-19, and ran the universities of Dorpat and the trade of Riga.",
     "flag": "UBD_governorate", "overlord": "RUS", "subject_type": "crown_land", "kind": "recognised", "tech_tier": 3,
     "cultures": ["east_german", "latvian", "estonian"],    # the Baltic German nobility beside the peasant peoples
     "territory": {"states": ["STATE_TALINN", "STATE_TARTU", "STATE_RIGA", "STATE_COURLAND"]},
     "laws": [                                # its name needs it to be Russia's crown land
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_national_guard",                # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "YUG_ILLYRIA", "theme": "napoleonic", "tag": "YUG", "name": "Illyria", "subtitle": "Illyrian Provinces, 1809",
     "description": "Napoleon took Carniola, Gorizia, Trieste, Istria, Croatia south of the Sava and Dalmatia from Austria in 1809 and ruled them from Ljubljana as the Illyrian Provinces of France. Marmont's schools in Slovene and Croatian helped wake the Illyrian movement that later dreamt of uniting the South Slavs.",
     "flag": "YUG", "overlord": "FRA", "subject_type": "puppet", "religion": "catholic",
     "kind": "recognised", "tech_tier": 2, "extra_technologies": ["napoleonic_warfare"], "capital_state": "STATE_SLOVENIA",
     "territory": {"states": ILLYRIAN_STATES, "provinces": ILLYRIAN_PROVINCES},
     "laws": [
         "law_mass_conscription",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_public_schools",                # education_system
         "law_censorship",                    # free_speech
         "law_colonial_administration",       # governance_principles
         "law_secret_police",                 # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    # ---- unrecognised
    {"id": "AZB_SHIRVAN", "period": "medieval", "tag": "AZB", "theme": "high_middle_ages", "name": "Shirvan", "subtitle": "Realm of the Shirvanshahs",
     "flag": "AZB_shirvan",
     "description": "For a thousand years the Shirvanshahs ruled the land between the Kura and the Caucasus from Shamakhi and Baku, a crossroads of the silk and oil trades of the Caspian.",
     "kind": "unrecognised", "tech_tier": 4, "territory": {"states": ["STATE_AZERBAIJAN"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system: the temples and Greek tutors
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_local_police",                  # policing
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
         "law_censorship",                    # free_speech
         "law_migration_controls",            # migration
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_monarchy",                      # governance_principles
     ]},
    {"id": "MSH_ROZVI", "tag": "MSH", "name": "Rozvi", "subtitle": "Changamire Empire, c. 1700",
     "description": "The Changamire dynasty drove the Portuguese from the gold fields of the Zimbabwe plateau in the 1690s and built the Rozvi Empire, the greatest Shona state since Great Zimbabwe.",
     "kind": "unrecognised", "tech_tier": 6, "territory": {"states": ["STATE_ZAMBEZI"]},
     "laws": [
         "law_warrior_caste",                 # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system: the temples and Greek tutors
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_no_police",                     # policing
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_chiefs_distribute_aid",         # welfare
         "law_monarchy",                      # governance_principles
     ]},
    {"id": "MSH_1836", "tag": "MSH", "name": "Mashona", "subtitle": "Shona chiefdoms, 1836",
     "description": "By 1836 the Rozvi Empire had broken up under the Nguni invasions, leaving the Shona of the plateau as a patchwork of chiefdoms, soon to face the Ndebele of Mzilikazi.",
     "kind": "unrecognised", "tech_tier": 6, "territory": {"vanilla_1836": "MSH"},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_elder_council",                 # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system: the temples and Greek tutors
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_no_police",                     # policing
         "law_land_based_taxation",           # taxation
         "law_isolationism",                  # trade_policy
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_chiefs_distribute_aid",         # welfare
         "law_chiefdom",                      # governance_principles
     ]},
    {"id": "TPG_1853", "tag": "TPG", "name": "Heavenly Kingdom", "subtitle": "Taiping Heavenly Kingdom, 1853",
     "description": "Hong Xiuquan, who believed himself the younger brother of Jesus, raised the God Worshippers in Guangxi in 1851 and made Nanjing his Heavenly Capital in 1853. At its height his kingdom held the rich lower Yangtze from Jiangxi to the sea, until the Qing retook Nanjing in 1864 after the deadliest civil war of the century.",
     "flag": "TPG",
     "kind": "unrecognised", "tech_tier": 4,
     "territory": {"states": ["STATE_NANJING", "STATE_SUZHOU", "STATE_ZHEJIANG", "STATE_SOUTHERN_ANHUI", "STATE_JIANGXI"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech
         "law_theocracy",                     # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_no_workers_rights",             # labor_rights
         "law_peasant_proprietorship",        # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_women_own_property",            # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "TRN_POTCHEFSTROOM", "theme": "great_trek", "tag": "TRN", "name": "Potchefstroom", "subtitle": "Potgieter's trekker republic, 1838",
     "description": "Andries Potgieter's Voortrekkers crossed the Vaal and founded Potchefstroom on the Mooi River in 1838, the first town of the Transvaal, ruled by its own Volksraad of armed burghers far beyond British reach.",
     "flag": "TRN_trek", "kind": "unrecognised", "tech_tier": 3, "territory": {"vanilla_1836": "TRN"},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_isolationism",                  # trade_policy
     ]},
    {"id": "ORA_WINBURG", "theme": "great_trek", "tag": "ORA", "name": "Winburg", "subtitle": "Voortrekker republic, 1837",
     "description": "The first Voortrekker government was formed at Winburg, between the Vet and Vaal rivers, in 1837, a loose republic of trekker laagers that joined with Potchefstroom in 1844 before British rule reached it.",
     "flag": "ORA_voortrekker", "kind": "unrecognised", "tech_tier": 3, "territory": {"vanilla_1836": "ORA"},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_state_religion",                # church_and_state
         "law_racial_segregation",            # citizenship
         "law_landed_voting",                 # distribution_of_power
         "law_agrarianism",                   # economic_system
         "law_religious_schools",             # education_system
         "law_right_of_assembly",             # free_speech
         "law_parliamentary_republic",        # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_isolationism",                  # trade_policy
     ]},
    {"id": "LAN_BONI", "tag": "LAN", "theme": "fantasy", "name": "Bo-Ni", "subtitle": "Lanfang's Borneo",
     "description": "The Hakka gold miners of the Lanfang kongsi ruled Mandor in western Borneo as a self-governing republic from 1777, electing their leaders. Bo-Ni, the old Chinese name for Borneo's great kingdom, is what they might have built had they taken the whole island.",
     "flag": "LAN", "kind": "unrecognised", "tech_tier": 4, "territory": {"releasable": "KLT"},
     "laws": [
         "law_national_militia",              # army_model
         "law_elected_bureaucrats",           # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_interventionism",               # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_presidential_republic",         # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_tenant_farmers",                # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_debt_slavery",                  # slavery
         "law_per_capita_based_taxation",     # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "PAN_SIKH", "tag": "PAN", "name": "Khalsa Raj", "subtitle": "Sikh Empire of Ranjit Singh, 1839",
     "description": "Maharaja Ranjit Singh united the Sikh misls and built an empire from Lahore with a European-drilled army, taking Multan, Kashmir, Peshawar and Ladakh, and tolerating every faith at his court. It fell to the British a decade after his death in 1839.",
     "flag": "PAN_absolute_monarchy", "kind": "unrecognised", "tech_tier": 4, "extra_technologies": ["mandatory_service", "line_infantry"],
     "territory": {"vanilla_1836": "PAN", "provinces": [   # Kashmir's Kashmiri, Kashmir's Tibetan
             "x217021", "x24EF26", "x3FDA5A", "x808216", "x874936", "x964219", "xA875F3", "xD107A3",
             "xF469BC", "xFD692B", "xD71AAB", "x6326A6", "xCDB7DB", "xB0FE2D", "x07D342", "xF28F90",
             "x15F552", "x2969A3", "xB4AA65", "xD25436", "x43B99F", "x9666D9", "xAA60FC", "x72F7C2",
             "xB637A4", "x56684E", "xCCD333", "xC49B8C", "x2B6E7C", "x2D5D46", "x5990A7", "xEDCC3E",
             "x21F020", "xA09736", "x6AA44A", "x2DDFDB", "x18CED8"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_freedom_of_conscience",         # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SUD_MAHDIST", "theme": "scramble_for_africa", "tag": "SUD", "name": "Mahdist State", "subtitle": "Mahdiyya, 1885",
     "description": "Muhammad Ahmad proclaimed himself the Mahdi in 1881, destroyed Egyptian armies and took Khartoum from Gordon in 1885. His successor the Khalifa Abdallahi ruled the Sudan from Omdurman as a holy state until Kitchener's guns broke it in 1898.",
     "flag": "SUD_theocracy", "kind": "unrecognised", "tech_tier": 5,
     "territory": {"states": ["STATE_BLUE_NILE", "STATE_DONGOLA", "STATE_KORDOFAN", "STATE_DARFUR"],
                   "provinces": [   # Equatoria's Fur, Equatoria's Dinka, Equatoria's Nuer, Equatoria's Luo, Equatoria's Nilotic
                           "xE4BC4E", "x3EBCE9", "x87F523", "x052C31", "xD13168", "xE14193", "xE53199",
                           "x387C9A", "xCAF1C3", "xFF0E29", "xFCECBC", "xD4BDA3", "xC3E885", "xF39844",
                           "x117111", "xB39074", "xA414BD", "x5556B9", "xF2A9C3", "x512903", "xF73FA3",
                           "xE39A37", "xE8D379", "x26B47D", "xECC166", "x836E96", "x3864B4", "x90C4B5",
                           "x405DD1", "x409D75", "x0B3FB6", "x281B17", "x40A050", "x06F011", "x68CEAC",
                           "x87F764", "x025267", "xB1C8B3", "x5852E5", "xA2D4A1", "x287FA3", "x6808DA",
                           "x4FFD57", "xE63DDF", "x4B02C7", "xBFB2D2", "xA02111", "xE310D0", "x749BFD",
                           "xC6CE6C", "x49DC0E", "xA479C2", "x6512D9", "x178C0B", "x93FD41", "xD57816",
                           "x597CAA", "x65AAF8", "xDC6D9E", "xF9F832", "xFD9BB6", "x70B4C9", "xBADB79",
                           "x1D57FB", "x3A7DC2", "x4D69FC", "xCC55B4", "x6BC8A3", "x169409", "xEA9F9F",
                           "xB0F9B2", "xAC2570", "x2F3E88", "x6875E7", "x19094A", "xEB0C25", "x3173A5",
                           "x7E841A", "x42AAF1", "x997E00", "x81EF4E", "x01C6DC", "x1EDEEF", "x1DA390",
                           "x8D0D42", "xC8E467", "x5C007E", "x458A9A", "x13B0BB", "x191199"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_outlawed_dissent",              # free_speech
         "law_theocracy",                     # governance_principles
         "law_secret_police",                 # internal_security
         "law_serfdom",                       # land_reform
         "law_closed_borders",                # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slave_trade",                   # slavery
         "law_land_based_taxation",           # taxation
         "law_isolationism",                  # trade_policy
     ]},
    {"id": "SUD_FUNJ", "tag": "SUD", "name": "Funj", "subtitle": "Sultanate of Sennar, c. 1750",
     "description": "The Funj sultans of Sennar ruled the Nile between the Ethiopian highlands and the third cataract from 1504, a Muslim kingdom of horsemen, slaves and caravan trade that took Kordofan from Darfur in 1748, before Egypt conquered it in 1821.",
     "flag": "SUD", "kind": "unrecognised", "tech_tier": 5,
     "territory": {"provinces": [   # Blue Nile's Sudanese, Blue Nile's Bedouin, Blue Nile's Nuba, Kordofan's Sudanese, Dongola's Sudanese
             "xD35B56", "x058803", "x7E0600", "xE8E92A", "x81160E", "x06007E", "x1C4271", "x517433",
             "x562EFC", "x2C750A", "xE53ACB", "x808221", "xA3CA85", "x4D7EAD", "x6FE98F", "x4A3631",
             "xCF2126", "x2DE57E", "xB4B090", "xBBA32C", "x9B9266", "x06C449", "x424711", "x15DB9C",
             "x484A75", "xE4297F", "x533C5E", "x0F7EE3", "xDFDE9B", "x714535", "x9A504A", "x7E7A63",
             "xFE3C3F", "xD25051", "xF47F03", "x6BEF7F", "x9BAA9B", "xA91158", "xE55E00", "xD36817",
             "x729E50", "x3E70FF", "x240F36", "x5EF146", "xDAD386", "x8154A6", "x450DB6", "x206A2D",
             "x17A459", "x58F15D", "xFC0FEA", "x8281B5", "x7379D7", "x8091D6", "x13E4B8", "xF7B5CB",
             "x6A5420", "x725B86", "xD42E9B", "x4AB4A0", "x8CA984", "x680B5B", "xC4132F", "xE47124",
             "xCAA22A", "xD6D2BA", "x7EB8A8", "xF762CD", "x40DB33", "xBD0B08", "x6EA7DD", "x626379",
             "xE5BBE8", "x3C65B2", "x62C35D", "x9C967C", "x57FCDD", "xFCE1F9", "xA668F8", "xE39CEC",
             "x676377", "xC5236B", "xA203EC", "x7C620A", "x7C421B", "x7CFD1D", "x0EEDAA", "x57E23D",
             "x74A2D3", "x410939", "x509EA3", "xE7D087", "xF020AE", "xF68453", "xA11B63", "xB241EF",
             "x5B6A6A", "x29D3A4", "xA4E1B0", "x2A8438", "xCBAC14", "x6BD07F", "x4A40BB", "xAA1C4C",
             "x784BF6", "x16448D", "xD738FB", "x510933", "xA02C79", "xAEAA5D", "xCDE64E", "x1646F0",
             "x99652C", "xA0B800", "x032C4F", "xD08D75", "x651EA8", "xD0CBC3", "xE18962", "x61FBFB",
             "x902F75", "x0E24E1", "x2B2E2D", "xFE44B7", "x4E6485", "xB911BF", "x161776", "xD1DBCB",
             "x27F228", "x550B5E", "x5532D7", "xDF3230", "x6F53E7", "xD09060", "xAADC57", "x746936",
             "x2BFA5C", "xEEA896", "x150E1A", "x1A8ACE", "x225A59", "x5C9678", "xFFC1F5", "x2093F8",
             "x266C2B", "xF16CDA", "xF53975", "x0BFED1", "x4B0B6D", "x77680E", "xBC0905", "xE43B56",
             "x31A8AF", "x222DE0", "x56EB87", "x36EACA", "xFBB239", "x5C4782", "xFD501A", "xDE20CA",
             "xFF4E48", "x2F0B7E", "x8FB172", "x851A9F", "xBFE20B", "x7B8083", "xFF331C", "x42F208",
             "xF011A0", "xA32C94", "x2550D2", "x856C77", "x58DC7E", "x0DF96C", "x7F40DC", "xE53B02",
             "xF51BB4", "x3B8BED", "xF1B993"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slave_trade",                   # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "ZAI_QASIMID", "tag": "ZAI", "name": "Qasimid State", "subtitle": "Zaydi Imamate, c. 1660",
     "description": "The Zaydi imams of the Qasimid line drove the Ottomans out of Yemen in 1635 and by the 1660s ruled the whole of the south-west of Arabia, from Asir and the coffee port of Mocha to Aden and the Hadramawt.",
     "flag": "YEM", "kind": "unrecognised", "tech_tier": 4,
     "territory": {"states": ["STATE_YEMEN"], "provinces": [   # Hedjaz's Yemenite
             "x926BB8", "x862801", "xB090A0"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_theocracy",                     # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "CHC_IMAMATE", "tag": "CHC", "name": "Caucasian Imamate", "subtitle": "Imamate of Shamil, 1848",
     "description": "Imam Shamil united the Chechens and the Avars and other mountain peoples of Dagestan under the sharia and fought the Russian Empire for twenty-five years from his mountain strongholds, until his surrender at Gunib in 1859.",
     "flag": "CHC_imamate", "kind": "unrecognised", "tech_tier": 3,
     "cultures": ["chechen", "dagestani"],
     # at its height in the 1840s: its 1836 land and vanilla's Chechen releasable land, plus inner
     # Dagestan (Salatavia) and the Ingush borderland; Russia kept the Caspian coast, Derbent and the
     # Terek line
     "territory": {"vanilla_1836": "CHC", "releasable": "CHC", "provinces": ["x3B6A9E", "x205781"]},
     "laws": [                                # vanilla's 1836 CHC; a theocracy, which its name needs
         "law_national_militia",              # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_people_of_the_book",            # church_and_state
         "law_cultural_exclusion",            # citizenship
         "law_oligarchy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_theocracy",                     # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_peasant_proprietorship",        # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "ALD_BARBARY", "tag": "ALD", "theme": "fantasy", "name": "Barbary", "subtitle": "Amazigh Algeria",
     "description": "Vanilla's Berber restoration of Algeria: the Amazigh of Kabylia and the Aurès take Algiers, set the Arab past aside and claim all of the Maghreb, heirs to the corsairs of the Barbary Coast.",
     "flag": "ALD_barbary", "variables": ["algeria_barbary_restored"], "cultures": ["berber"],
     "claims": ["STATE_TUNISIA", "STATE_AL_RIF", "STATE_FEZ", "STATE_MARRAKECH", "STATE_INNER_MOROCCO"],   # as vanilla's event
     "kind": "unrecognised", "tech_tier": 4, "capital_state": "STATE_ALGIERS", "territory": {"releasable": "ALD"},
     "laws": [
         "law_professional_army",             # army_model
         "law_appointed_bureaucrats",         # bureaucracy
         "law_state_religion",                # church_and_state
         "law_national_supremacy",            # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_professional_navy",             # navy_model
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_slave_trade",                   # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "AFG_DURRANI", "tag": "AFG", "name": "Durrani Empire", "subtitle": "Ahmad Shah's empire, 1762",
     "description": "Ahmad Shah Durrani, crowned at Kandahar in 1747, built the last great Afghan empire: from Mashhad to Kashmir and from the Amu Darya to the Arabian Sea, breaking the Marathas at Panipat in 1761.",
     "flag": "AFG_durrani", "formed_from": "HER", "kind": "unrecognised", "tech_tier": 4,
     "territory": {"states": ["STATE_KABUL", "STATE_HERAT", "STATE_KANDAHAR", "STATE_CENTRAL_HIGHLANDS", "STATE_BALKH", "STATE_PASHTUNISTAN", "STATE_QUETTA", "STATE_NORTHERN_BALUCHISTAN", "STATE_KHORASAN", "STATE_SINDH", "STATE_PUNJAB", "STATE_KASHMIR",
                                                   "STATE_BALUCHISTAN"]},
     "laws": [
         "law_professional_army",             # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_legacy_slavery",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "AFG_PERISTAN", "tag": "AFG", "theme": "fantasy", "name": "Peristan", "subtitle": "The Kafirs' Afghanistan",
     "description": "The Kafirs of the Hindu Kush kept their old gods in their mountain valleys until Amir Abdur Rahman conquered them in 1896. Peristan, the land of the fairies, is the Afghanistan they might have made had they won instead.",
     "flag": "AFG", "formed_from": "KAF", "religion": "hindu", "cultures": ["kho", "pashtun", "tajik"],
     "kind": "unrecognised", "tech_tier": 5, "territory": {"states": ["STATE_KABUL", "STATE_HERAT", "STATE_KANDAHAR", "STATE_CENTRAL_HIGHLANDS", "STATE_BALKH", "STATE_PASHTUNISTAN", "STATE_QUETTA", "STATE_NORTHERN_BALUCHISTAN"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_elder_council",                 # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_chiefdom",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "KAF_NURISTAN", "tag": "KAF", "name": "Nuristan", "subtitle": "Land of Light, 1896",
     "description": "After Abdur Rahman's conquest in 1896 the Kafirs were made Muslims and their valleys renamed Nuristan, the Land of Light. Here the Nuristanis keep their mountain independence under their new faith.",
     "flag": "KAF_muslim", "religion": "sunni", "kind": "unrecognised", "tech_tier": 5,
     "territory": {"provinces": [   # Kabul's Kho
             "x272245", "xBB54C2", "xA89F7A", "x8D643D", "x91126C"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_elder_council",                 # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_chiefdom",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "KAS_JAMMU", "tag": "KAS", "name": "Jammu and Kashmir", "subtitle": "Princely state, 1846",
     "description": "After the First Anglo-Sikh War, Britain sold Kashmir to the Dogra raja Gulab Singh of Jammu in 1846. His princely state, the largest in India, joined Jammu, the Vale, Ladakh, Baltistan and Gilgit under British paramountcy.",
     "flag": "KAS", "overlord": "GBR", "subject_type": "puppet", "kind": "unrecognised", "tech_tier": 4,
     "territory": {"states": ["STATE_KASHMIR"],
                   "provinces": ["x8FF69F", "x251424", "x572FB9", "xA98EF8"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "SHS_FEDERATED", "theme": "british_empire", "tag": "SHS", "name": "Federated Shan States", "subtitle": "British protectorate, 1922",
     "description": "Britain left the Shan sawbwas to rule their hill principalities after taking Upper Burma in 1886, and in 1922 joined them as the Federated Shan States under a British commissioner at Taunggyi.",
     "flag": "SHS", "overlord": "GBR", "subject_type": "puppet", "kind": "unrecognised", "tech_tier": 4,
     "territory": {"provinces": [   # Shan States's Shan
             "x26A4FC", "x375F42", "x39659E", "x422870", "x5116F0", "x70292A", "x766EA5", "x7D71CA",
             "x887519", "x97D55A", "xAFC613", "xB09BEA", "xD04A7B", "xD9D4B0", "xDF2487", "x1D8BBD",
             "x2414D9", "x27DBA6", "x2C8D05", "x334200", "x34E09D", "x4D639B", "x5745FF", "x66C0CA",
             "x747429", "x772D64", "x9F7026", "xA125B4", "xC20B31", "xE7608F", "xEAF30B", "xF1F906",
             "xF65E92", "xF6A5C7"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "MTB_MTHWAKAZI", "theme": "great_trek", "tag": "MTB", "name": "Mthwakazi", "subtitle": "Ndebele kingdom, 1840",
     "description": "Driven north from the highveld by the Boers, Mzilikazi's Ndebele crossed the Limpopo and founded a new kingdom around Bulawayo in 1840, its age regiments raiding the Shona for tribute and cattle. Lobengula ruled it until Rhodes's Company conquered it in 1893.",
     "kind": "unrecognised", "tech_tier": 6, "capital_province": "x24BDE2", "territory": {"states": ["STATE_ZAMBEZI"]},
     "laws": [
         "law_warrior_caste",                 # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system: the temples and Greek tutors
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_no_police",                     # policing
         "law_land_based_taxation",           # taxation
         "law_isolationism",                  # trade_policy
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_chiefs_distribute_aid",         # welfare
         "law_monarchy",                      # governance_principles
     ]},
    {"id": "SAK_SUMATRA", "tag": "SAK", "theme": "fantasy", "name": "Sumatra", "subtitle": "The island united under Siak",
     "description": "Siak Sri Indrapura, the strongest Malay sultanate of Sumatra's east coast in the 18th century, held sway over the pepper and tin trade of the Straits. Here it unites the whole island, from Aceh to Lampung, under one sultan.",
     "flag": "SAK", "kind": "unrecognised", "tech_tier": 4,
     "territory": {"states": ["STATE_ACEH", "STATE_NORTH_SUMATRA", "STATE_SOUTH_SUMATRA"]},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "KLT_KALIMANTAN", "tag": "KLT", "theme": "fantasy", "name": "Kalimantan", "subtitle": "The sultanates of Borneo united",
     "description": "Borneo's coast was shared by Malay sultanates, Brunei, Sambas, Pontianak, Banjar and Kutai, trading with the Dayak peoples of the forest interior. Here one sultan rules the whole island.",
     "kind": "unrecognised", "tech_tier": 4, "territory": {"releasable": "KLT"},
     "laws": [
         "law_peasant_levies",                # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_religious_schools",             # education_system
         "law_censorship",                    # free_speech
         "law_monarchy",                      # governance_principles
         "law_no_home_affairs",               # internal_security
         "law_serfdom",                       # land_reform
         "law_migration_controls",            # migration
         "law_local_police",                  # policing
         "law_no_womens_rights",              # rights_of_women
         "law_debt_slavery",                  # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
]

# All Tags nations: the All Tags page, in the same format (no territory): placed on their releasable land from
# v3-all-tags-releasable (or _tools/anp_releasable.txt), or on the land the Territory option picks.
# Their kind is vanilla's (country_type: recognized or colonial -> recognised, else unrecognised);
# give "kind" to override it.
ALL_TAGS = [
    {"id": "GBR", "tag": "GBR", "name": "Great Britain"},
    {"id": "USA", "tag": "USA", "name": "United States of America"},
    {"id": "NET", "tag": "NET", "name": "Netherlands"},
    {"id": "FRA", "tag": "FRA", "name": "France"},
    {"id": "RUS", "tag": "RUS", "name": "Russia", "capital_state": "STATE_MOSCOW"},
    {"id": "UKR", "tag": "UKR", "name": "Ukraine"},
    {"id": "CHI", "tag": "CHI", "name": "Great Qing"},
    {"id": "PER", "tag": "PER", "name": "Persia"},
    {"id": "MUG", "tag": "MUG", "name": "Hindustan"},
    {"id": "SIA", "tag": "SIA", "name": "Siam"},
    {"id": "HRE", "tag": "HRE", "name": "Holy Roman Empire"},
    {"id": "FND", "tag": "FND", "name": "Federation of the Andes"},
    {"id": "BHT", "tag": "BHT", "name": "India"},
    {"id": "ARA", "tag": "ARA", "name": "Arabia"},
    {"id": "AUS", "tag": "AUS", "name": "Austria"},
    {"id": "BRZ", "tag": "BRZ", "name": "Brazil"},
    {"id": "BYZ", "tag": "BYZ", "name": "Byzantium"},
    {"id": "RHN", "tag": "RHN", "name": "Confederation of the Rhine"},
    {"id": "DRA", "tag": "DRA", "name": "Dravida Nadu"},
    {"id": "KUK", "tag": "KUK", "name": "Danubian State"},
    {"id": "ETH", "tag": "ETH", "name": "Ethiopia"},
    {"id": "GER", "tag": "GER", "name": "German Empire"},
    {"id": "GCO", "tag": "GCO", "name": "Gran Colombia"},
    {"id": "TPG", "tag": "TPG", "name": "Heavenly Kingdom"},
    {"id": "IBE", "tag": "IBE", "name": "Iberian Union"},
    {"id": "HND", "tag": "HND", "name": "India"},
    {"id": "IDN", "tag": "IDN", "name": "Indonesia"},
    {"id": "ITA", "tag": "ITA", "name": "Italy"},
    {"id": "JAP", "tag": "JAP", "name": "Empire of Japan"},
    {"id": "MGB", "tag": "MGB", "name": "Maghreb"},
    {"id": "MHR", "tag": "MHR", "name": "Maharashtra"},
    {"id": "PAK", "tag": "PAK", "name": "Pakistan"},
    {"id": "PBC", "tag": "PBC", "name": "Peru-Bolivia"},
    {"id": "PLC", "tag": "PLC", "name": "Poland-Lithuania"},
    {"id": "PNS", "tag": "PNS", "name": "Polynesia"},
    {"id": "PLT", "tag": "PLT", "name": "Rio de la Plata"},
    {"id": "SCA", "tag": "SCA", "name": "Scandinavia"},
    {"id": "CAU", "tag": "CAU", "name": "Transcaucasia"},
    {"id": "TRH", "tag": "TRH", "name": "Turkestan"},
    {"id": "TUR", "tag": "TUR", "name": "Ottoman Empire"},
    {"id": "TIS", "tag": "TIS", "name": "Turtle Island"},
    {"id": "UNL", "tag": "UNL", "name": "United Netherlands"},
    {"id": "YUG", "tag": "YUG", "name": "Yugoslavia"},
    {"id": "ATL", "tag": "ATL", "name": "Antillean Confederation"},
    {"id": "AOT", "tag": "AOT", "name": "Aotearoa"},
    {"id": "ARM", "tag": "ARM", "name": "Armenia"},
    {"id": "ASS", "tag": "ASS", "name": "Assyria"},
    {"id": "AST", "tag": "AST", "name": "Australia"},
    {"id": "CSA", "tag": "CSA", "name": "Confederate States of America"},
    {"id": "FSA", "tag": "FSA", "name": "Free States of America"},
    {"id": "GEO", "tag": "GEO", "name": "Georgia"},
    {"id": "IDS", "tag": "IDS", "name": "Indusstan"},
    {"id": "KAZ", "tag": "KAZ", "name": "Kazakh Khanate"},
    {"id": "KUR", "tag": "KUR", "name": "Kurdistan"},
    {"id": "MEX", "tag": "MEX", "name": "Mexico"},
    {"id": "POR", "tag": "POR", "name": "Portugal"},
    {"id": "ROM", "tag": "ROM", "name": "Romania"},
    {"id": "PAP", "tag": "PAP", "name": "Rome"},
    {"id": "RAJ", "tag": "RAJ", "name": "Rajputana"},
    {"id": "PAN", "tag": "PAN", "name": "Khalsa Raj"},
    {"id": "PRU", "tag": "PRU", "name": "Prussia"},
    # every other tag in v3-all-tags-releasable, named as the game names it with its All Tags laws
    # (its dynamic name, else its vanilla name)
    {"id": "ABK", "tag": "ABK", "name": "Abkhazia"},
    {"id": "ABS", "tag": "ABS", "name": "Absaroka"},
    {"id": "ABU", "tag": "ABU", "name": "Trucial States"},
    {"id": "ACE", "tag": "ACE", "name": "Aceh"},
    {"id": "ACH", "tag": "ACH", "name": "Acholi"},
    {"id": "ADG", "tag": "ADG", "name": "Kel Adagh"},
    {"id": "ADR", "tag": "ADR", "name": "Adrar"},
    {"id": "AFG", "tag": "AFG", "name": "Afghanistan"},
    {"id": "AFS", "tag": "AFS", "name": "Free State"},
    {"id": "AGC", "tag": "AGC", "name": "Angoche"},
    {"id": "AGJ", "tag": "AGJ", "name": "Angola Janga"},
    {"id": "AHG", "tag": "AHG", "name": "Kel Ahaggar"},
    {"id": "AHU", "tag": "AHU", "name": "Anhui"},
    {"id": "AIN", "tag": "AIN", "name": "Ainu Mosir"},
    {"id": "AIR", "tag": "AIR", "name": "Kel Air"},
    {"id": "AIT", "tag": "AIT", "name": "Ait Abbas"},
    {"id": "AJJ", "tag": "AJJ", "name": "Kel Ajjer"},
    {"id": "AJR", "tag": "AJR", "name": "Ajuran"},
    {"id": "ALA", "tag": "ALA", "name": "Alba"},
    {"id": "ALB", "tag": "ALB", "name": "Albania"},
    {"id": "ALD", "tag": "ALD", "name": "Algeria"},
    {"id": "ALI", "tag": "ALI", "name": "Altai"},
    {"id": "ALK", "tag": "ALK", "name": "Alaska"},
    {"id": "ALT", "tag": "ALT", "name": "Los Altos"},
    {"id": "ALW", "tag": "ALW", "name": "Alwar"},
    {"id": "AMZ", "tag": "AMZ", "name": "Amazonia"},
    {"id": "ANH", "tag": "ANH", "name": "Anhalt"},
    {"id": "ANK", "tag": "ANK", "name": "Ankole"},
    {"id": "ANL", "tag": "ANL", "name": "Andalusia"},
    {"id": "ANU", "tag": "ANU", "name": "Anuak"},
    {"id": "APC", "tag": "APC", "name": "Apache"},
    {"id": "ARB", "tag": "ARB", "name": "Muhammara"},   # Arabistan's name with its laws
    {"id": "ARG", "tag": "ARG", "name": "Argentina"},
    {"id": "ARH", "tag": "ARH", "name": "Arnhem"},
    {"id": "ARK", "tag": "ARK", "name": "Arakan"},
    {"id": "ARN", "tag": "ARN", "name": "Aragon"},
    {"id": "ARP", "tag": "ARP", "name": "Arapaho"},
    {"id": "ARR", "tag": "ARR", "name": "Arrernte"},
    {"id": "ARS", "tag": "ARS", "name": "Arsiland"},
    {"id": "ASA", "tag": "ASA", "name": "New Africa"},
    {"id": "ASH", "tag": "ASH", "name": "Ashanti"},
    {"id": "ASM", "tag": "ASM", "name": "Assam"},
    {"id": "ASU", "tag": "ASU", "name": "Asturias"},
    {"id": "ATB", "tag": "ATB", "name": "Athabaska"},
    {"id": "ATR", "tag": "ATR", "name": "Kel Ataram"},
    {"id": "AUL", "tag": "AUL", "name": "Aulihan"},
    {"id": "AWA", "tag": "AWA", "name": "Awadh"},
    {"id": "AWS", "tag": "AWS", "name": "Aussa"},
    {"id": "AYI", "tag": "AYI", "name": "Anyi"},
    {"id": "AYM", "tag": "AYM", "name": "Aymara"},
    {"id": "AZB", "tag": "AZB", "name": "Azerbaijan"},
    {"id": "BAD", "tag": "BAD", "name": "Baden"},
    {"id": "BAG", "tag": "BAG", "name": "Rewah"},
    {"id": "BAH", "tag": "BAH", "name": "Bahamas"},
    {"id": "BAL", "tag": "BAL", "name": "Bali"},
    {"id": "BAS", "tag": "BAS", "name": "Bastar"},
    {"id": "BAV", "tag": "BAV", "name": "Bavaria"},
    {"id": "BCE", "tag": "BCE", "name": "Ceylon"},
    {"id": "BEI", "tag": "BEI", "name": "Beiyang"},
    {"id": "BEL", "tag": "BEL", "name": "Belgium"},
    {"id": "BEN", "tag": "BEN", "name": "Benin"},
    {"id": "BER", "tag": "BER", "name": "Baroda"},
    {"id": "BGI", "tag": "BGI", "name": "Bagirmi"},
    {"id": "BGL", "tag": "BGL", "name": "Bengal"},
    {"id": "BGM", "tag": "BGM", "name": "Begemder"},
    {"id": "BHI", "tag": "BHI", "name": "Bahia"},
    {"id": "BHN", "tag": "BHN", "name": "Bahrain"},
    {"id": "BHO", "tag": "BHO", "name": "Bhopal"},
    {"id": "BHU", "tag": "BHU", "name": "Bhutan"},
    {"id": "BHV", "tag": "BHV", "name": "Bhavnagar"},
    {"id": "BHW", "tag": "BHW", "name": "Bahawalpur"},
    {"id": "BIC", "tag": "BIC", "name": "East India"},
    {"id": "BIH", "tag": "BIH", "name": "Bihar"},
    {"id": "BIK", "tag": "BIK", "name": "Bikaner"},
    {"id": "BJA", "tag": "BJA", "name": "Beja"},
    {"id": "BKH", "tag": "BKH", "name": "Bukey Orda"},
    {"id": "BKR", "tag": "BKR", "name": "Bashkiria"},
    {"id": "BLA", "tag": "BLA", "name": "Bilua"},
    {"id": "BLE", "tag": "BLE", "name": "Baule"},
    {"id": "BLF", "tag": "BLF", "name": "Niitsitapi"},
    {"id": "BLG", "tag": "BLG", "name": "Bulungan"},
    {"id": "BLH", "tag": "BLH", "name": "Baluchistan"},
    {"id": "BMB", "tag": "BMB", "name": "Bemba"},
    {"id": "BMM", "tag": "BMM", "name": "Bamum"},
    {"id": "BND", "tag": "BND", "name": "Bundu"},
    {"id": "BNG", "tag": "BNG", "name": "Bangala"},
    {"id": "BNJ", "tag": "BNJ", "name": "Banjar"},
    {"id": "BNN", "tag": "BNN", "name": "Pannakwati"},
    {"id": "BNT", "tag": "BNT", "name": "Banat"},
    {"id": "BNY", "tag": "BNY", "name": "Bunyoro"},
    {"id": "BOB", "tag": "BOB", "name": "Bobangi"},
    {"id": "BOH", "tag": "BOH", "name": "Bohemia"},
    {"id": "BOL", "tag": "BOL", "name": "Bolivia"},
    {"id": "BOR", "tag": "BOR", "name": "Bornu"},
    {"id": "BOS", "tag": "BOS", "name": "Bosnia-Herzegovina"},
    {"id": "BRA", "tag": "BRA", "name": "Brunswick"},
    {"id": "BRD", "tag": "BRD", "name": "Burundi"},
    {"id": "BRE", "tag": "BRE", "name": "Bremen"},
    {"id": "BRG", "tag": "BRG", "name": "Borgu"},
    {"id": "BRI", "tag": "BRI", "name": "Brittany"},
    {"id": "BRK", "tag": "BRK", "name": "Brakna"},
    {"id": "BRN", "tag": "BRN", "name": "Borana"},
    {"id": "BRU", "tag": "BRU", "name": "Brunei"},
    {"id": "BRY", "tag": "BRY", "name": "Buryatia"},
    {"id": "BSS", "tag": "BSS", "name": "Bassa"},
    {"id": "BST", "tag": "BST", "name": "Basutoland"},
    {"id": "BTG", "tag": "BTG", "name": "Batonga"},
    {"id": "BTN", "tag": "BTN", "name": "Buton"},
    {"id": "BUG", "tag": "BUG", "name": "Buganda"},
    {"id": "BUK", "tag": "BUK", "name": "Bukhara"},
    {"id": "BUL", "tag": "BUL", "name": "Bulgaria"},
    {"id": "BUN", "tag": "BUN", "name": "Orchha"},
    {"id": "BUR", "tag": "BUR", "name": "Burma"},
    {"id": "BYE", "tag": "BYE", "name": "Belarus"},
    {"id": "CAL", "tag": "CAL", "name": "California"},
    {"id": "CAM", "tag": "CAM", "name": "Cambodia"},
    {"id": "CAN", "tag": "CAN", "name": "Canada"},
    {"id": "CAR", "tag": "CAR", "name": "Carnatic"},
    {"id": "CAS", "tag": "CAS", "name": "Castile"},
    {"id": "CAT", "tag": "CAT", "name": "Catalonia"},
    {"id": "CAY", "tag": "CAY", "name": "Cayor"},
    {"id": "CCM", "tag": "CCM", "name": "O’odham Country"},
    {"id": "CEY", "tag": "CEY", "name": "Sri Lanka"},
    {"id": "CHC", "tag": "CHC", "name": "Chechnya"},
    {"id": "CHE", "tag": "CHE", "name": "Cherokee"},
    {"id": "CHK", "tag": "CHK", "name": "Chokwe"},
    {"id": "CHL", "tag": "CHL", "name": "Chile"},
    {"id": "CHP", "tag": "CHP", "name": "Champasak"},
    {"id": "CHT", "tag": "CHT", "name": "Chitral"},
    {"id": "CHV", "tag": "CHV", "name": "Chuvashia"},
    {"id": "CHW", "tag": "CHW", "name": "Chewa"},
    {"id": "CIR", "tag": "CIR", "name": "Circassia"},
    {"id": "CKC", "tag": "CKC", "name": "Chukotka"},
    {"id": "CLI", "tag": "CLI", "name": "Carolina"},
    {"id": "CLM", "tag": "CLM", "name": "Colombia"},
    {"id": "CMB", "tag": "CMB", "name": "Chaamba"},
    {"id": "CMI", "tag": "CMI", "name": "Chiang Mai"},
    {"id": "CNW", "tag": "CNW", "name": "Cornwall"},
    {"id": "COB", "tag": "COB", "name": "Saxe-Coburg-Gotha"},
    {"id": "COC", "tag": "COC", "name": "Cochin"},
    {"id": "COL", "tag": "COL", "name": "Columbia"},
    {"id": "COM", "tag": "COM", "name": "Comanche"},
    {"id": "CON", "tag": "CON", "name": "Constantine"},
    {"id": "COO", "tag": "COO", "name": "Cooch Behar"},
    {"id": "COR", "tag": "COR", "name": "Corsica"},
    {"id": "COS", "tag": "COS", "name": "Costa Rica"},
    {"id": "CRE", "tag": "CRE", "name": "Crete"},
    {"id": "CRI", "tag": "CRI", "name": "Crimea"},
    {"id": "CRO", "tag": "CRO", "name": "Croatia"},
    {"id": "CSC", "tag": "CSC", "name": "Cascadia"},
    {"id": "CTF", "tag": "CTF", "name": "Council of Three Fires"},
    {"id": "CTR", "tag": "CTR", "name": "Santa Catarina"},
    {"id": "CUB", "tag": "CUB", "name": "Cuba"},
    {"id": "CYP", "tag": "CYP", "name": "Cyprus"},
    {"id": "CYR", "tag": "CYR", "name": "Cyrenaica"},
    {"id": "CZH", "tag": "CZH", "name": "Czechoslovakia"},
    {"id": "DAG", "tag": "DAG", "name": "Dagestan"},
    {"id": "DAH", "tag": "DAH", "name": "Dahomey"},
    {"id": "DAI", "tag": "DAI", "name": "Dai Nam"},
    {"id": "DAK", "tag": "DAK", "name": "Dar al Kuti"},
    {"id": "DEI", "tag": "DEI", "name": "East Indies"},
    {"id": "DEN", "tag": "DEN", "name": "Denmark"},
    {"id": "DES", "tag": "DES", "name": "Deseret"},
    {"id": "DFR", "tag": "DFR", "name": "Darfur"},
    {"id": "DFT", "tag": "DFT", "name": "Dar Fertit"},
    {"id": "DGR", "tag": "DGR", "name": "Degar"},
    {"id": "DHA", "tag": "DHA", "name": "Dharampur"},
    {"id": "DIN", "tag": "DIN", "name": "Kel Dinnik"},
    {"id": "DIO", "tag": "DIO", "name": "Diola"},
    {"id": "DIR", "tag": "DIR", "name": "Dir"},
    {"id": "DKT", "tag": "DKT", "name": "Dakota"},
    {"id": "DLA", "tag": "DLA", "name": "Duala"},
    {"id": "DLM", "tag": "DLM", "name": "Delim"},
    {"id": "DLY", "tag": "DLY", "name": "Daly"},
    {"id": "DNK", "tag": "DNK", "name": "Dinka"},
    {"id": "DOM", "tag": "DOM", "name": "Santo Domingo"},
    {"id": "DON", "tag": "DON", "name": "Don Cossack Host"},
    {"id": "DYB", "tag": "DYB", "name": "Dyribal"},
    {"id": "DZG", "tag": "DZG", "name": "Danzig"},
    {"id": "ECU", "tag": "ECU", "name": "Ecuador"},
    {"id": "EGY", "tag": "EGY", "name": "Egypt"},
    {"id": "ELS", "tag": "ELS", "name": "El Salvador"},
    {"id": "ENG", "tag": "ENG", "name": "England"},
    {"id": "EOT", "tag": "EOT", "name": "Emirate of Transjordan"},
    {"id": "EQT", "tag": "EQT", "name": "Confederation of the Equator"},
    {"id": "EQU", "tag": "EQU", "name": "Equatoria"},
    {"id": "EST", "tag": "EST", "name": "Estonia"},
    {"id": "EWE", "tag": "EWE", "name": "Ewe"},
    {"id": "EZO", "tag": "EZO", "name": "Ezochi"},
    {"id": "FER", "tag": "FER", "name": "Far East"},
    {"id": "FIN", "tag": "FIN", "name": "Finland"},
    {"id": "FJI", "tag": "FJI", "name": "Fiji"},
    {"id": "FLA", "tag": "FLA", "name": "Flanders"},
    {"id": "FLR", "tag": "FLR", "name": "Florida"},
    {"id": "FNG", "tag": "FNG", "name": "Fang"},
    {"id": "FRM", "tag": "FRM", "name": "Frankfurt"},
    {"id": "FRS", "tag": "FRS", "name": "Formosa"},
    {"id": "FTJ", "tag": "FTJ", "name": "Futa Jallon"},
    {"id": "FTR", "tag": "FTR", "name": "Futa Toro"},
    {"id": "FZN", "tag": "FZN", "name": "Fezzan"},
    {"id": "GAL", "tag": "GAL", "name": "Galicia-Lodomeria"},
    {"id": "GAO", "tag": "GAO", "name": "Gao"},
    {"id": "GAR", "tag": "GAR", "name": "Garhwal"},
    {"id": "GGO", "tag": "GGO", "name": "Gogo"},
    {"id": "GJM", "tag": "GJM", "name": "Gojjam"},
    {"id": "GLD", "tag": "GLD", "name": "Geledi"},
    {"id": "GLI", "tag": "GLI", "name": "Galicia"},
    {"id": "GML", "tag": "GML", "name": "Gamilaraay"},
    {"id": "GNG", "tag": "GNG", "name": "Da Cheng"},
    {"id": "GNI", "tag": "GNI", "name": "Guarani"},
    {"id": "GRE", "tag": "GRE", "name": "Greece"},
    {"id": "GRG", "tag": "GRG", "name": "Georgia"},
    {"id": "GRI", "tag": "GRI", "name": "Guarani"},
    {"id": "GRN", "tag": "GRN", "name": "Greenland"},
    {"id": "GRW", "tag": "GRW", "name": "Garawa"},
    {"id": "GUA", "tag": "GUA", "name": "Guatemala"},
    {"id": "GUI", "tag": "GUI", "name": "Guizhou"},
    {"id": "GUJ", "tag": "GUJ", "name": "Gujarat"},
    {"id": "GWA", "tag": "GWA", "name": "Gwalior"},
    {"id": "GZA", "tag": "GZA", "name": "Gaza"},
    {"id": "HAI", "tag": "HAI", "name": "Haiti"},
    {"id": "HAM", "tag": "HAM", "name": "Hamburg"},
    {"id": "HAN", "tag": "HAN", "name": "Hanover"},
    {"id": "HAR", "tag": "HAR", "name": "Harar"},
    {"id": "HAU", "tag": "HAU", "name": "Gobir"},
    {"id": "HAW", "tag": "HAW", "name": "Hawaii"},
    {"id": "HBC", "tag": "HBC", "name": "Rupert’s Land"},   # Hudson’s Bay Company's name with its laws
    {"id": "HDJ", "tag": "HDJ", "name": "Hedjaz"},
    {"id": "HDY", "tag": "HDY", "name": "Hadiya"},
    {"id": "HEK", "tag": "HEK", "name": "Hesse-Kassel"},
    {"id": "HER", "tag": "HER", "name": "Herat"},
    {"id": "HES", "tag": "HES", "name": "Hesse"},
    {"id": "HHE", "tag": "HHE", "name": "Hehe"},
    {"id": "HLA", "tag": "HLA", "name": "Halia"},
    {"id": "HMB", "tag": "HMB", "name": "Hemba"},
    {"id": "HNA", "tag": "HNA", "name": "Hunan"},
    {"id": "HOB", "tag": "HOB", "name": "Hobyo"},
    {"id": "HOH", "tag": "HOH", "name": "Hohenzollern"},
    {"id": "HOL", "tag": "HOL", "name": "Holstein"},
    {"id": "HON", "tag": "HON", "name": "Honduras"},
    {"id": "HRO", "tag": "HRO", "name": "Herero"},
    {"id": "HTH", "tag": "HTH", "name": "Hathawaddy"},
    {"id": "HUN", "tag": "HUN", "name": "Hungary"},
    {"id": "HYD", "tag": "HYD", "name": "Hyderabad"},
    {"id": "HZJ", "tag": "HZJ", "name": "Hazarajat"},
    {"id": "IBL", "tag": "IBL", "name": "Ibibioland"},
    {"id": "IBO", "tag": "IBO", "name": "Igbo"},
    {"id": "ICL", "tag": "ICL", "name": "Iceland"},
    {"id": "IDA", "tag": "IDA", "name": "Idar"},
    {"id": "IND", "tag": "IND", "name": "Indore"},
    {"id": "ION", "tag": "ION", "name": "Ionian Islands"},
    {"id": "IQU", "tag": "IQU", "name": "Iquicha"},
    {"id": "IRC", "tag": "IRC", "name": "Iron Confederacy"},
    {"id": "IRE", "tag": "IRE", "name": "Ireland"},
    {"id": "IRO", "tag": "IRO", "name": "Haudenosaunee"},
    {"id": "IRQ", "tag": "IRQ", "name": "Iraq"},
    {"id": "ISQ", "tag": "ISQ", "name": "Isaaq"},
    {"id": "ISR", "tag": "ISR", "name": "Israel"},
    {"id": "IUS", "tag": "IUS", "name": "Idel-Ural"},
    {"id": "JAB", "tag": "JAB", "name": "Jabal Shammar"},
    {"id": "JAI", "tag": "JAI", "name": "Dhundhar"},
    {"id": "JAM", "tag": "JAM", "name": "Jamaica"},
    {"id": "JAN", "tag": "JAN", "name": "Jan Mayen"},
    {"id": "JAS", "tag": "JAS", "name": "Jaisalmer"},
    {"id": "JAV", "tag": "JAV", "name": "Java"},
    {"id": "JEY", "tag": "JEY", "name": "Jeypore"},
    {"id": "JHN", "tag": "JHN", "name": "Jhansi"},
    {"id": "JLF", "tag": "JLF", "name": "Jolof"},
    {"id": "JMB", "tag": "JMB", "name": "Jambi"},
    {"id": "JOD", "tag": "JOD", "name": "Marwar"},
    {"id": "JOH", "tag": "JOH", "name": "Johore"},
    {"id": "JRR", "tag": "JRR", "name": "Jarrak"},
    {"id": "JUN", "tag": "JUN", "name": "Junagadh"},
    {"id": "KAB", "tag": "KAB", "name": "Kabul"},
    {"id": "KAF", "tag": "KAF", "name": "Kafiristan"},
    {"id": "KAL", "tag": "KAL", "name": "Kalat"},
    {"id": "KAN", "tag": "KAN", "name": "Kandahar"},
    {"id": "KAS", "tag": "KAS", "name": "Kashmir"},
    {"id": "KAT", "tag": "KAT", "name": "Kathiri"},
    {"id": "KAU", "tag": "KAU", "name": "Kaurna"},
    {"id": "KBA", "tag": "KBA", "name": "Kuba"},
    {"id": "KBD", "tag": "KBD", "name": "Kabadougou"},
    {"id": "KBU", "tag": "KBU", "name": "Kaabu"},
    {"id": "KFA", "tag": "KFA", "name": "Kaffa"},
    {"id": "KHI", "tag": "KHI", "name": "Khiva"},
    {"id": "KHM", "tag": "KHM", "name": "Khmu"},
    {"id": "KHN", "tag": "KHN", "name": "Kachin"},
    {"id": "KHP", "tag": "KHP", "name": "Kolhapur"},
    {"id": "KHR", "tag": "KHR", "name": "Kharan"},
    {"id": "KKI", "tag": "KKI", "name": "Kuki"},
    {"id": "KKT", "tag": "KKT", "name": "Kalkatungu"},
    {"id": "KKY", "tag": "KKY", "name": "Kikuyu"},
    {"id": "KLM", "tag": "KLM", "name": "Kalmykia"},
    {"id": "KLN", "tag": "KLN", "name": "Kulin"},
    {"id": "KLO", "tag": "KLO", "name": "Khmer Loeu"},
    {"id": "KLT", "tag": "KLT", "name": "Kalimantan"},
    {"id": "KMC", "tag": "KMC", "name": "Kamchatka"},
    {"id": "KNC", "tag": "KNC", "name": "Karna"},
    {"id": "KNG", "tag": "KNG", "name": "Kong"},
    {"id": "KNK", "tag": "KNK", "name": "Kanak"},
    {"id": "KNO", "tag": "KNO", "name": "Kurnool"},
    {"id": "KNT", "tag": "KNT", "name": "Kanty-Mansi"},
    {"id": "KOK", "tag": "KOK", "name": "Kokand"},
    {"id": "KON", "tag": "KON", "name": "Kongo"},
    {"id": "KOR", "tag": "KOR", "name": "Joseon"},   # Korea's name with its laws
    {"id": "KOT", "tag": "KOT", "name": "Kotah"},
    {"id": "KPR", "tag": "KPR", "name": "Khairpur"},
    {"id": "KRA", "tag": "KRA", "name": "Krakow"},
    {"id": "KRG", "tag": "KRG", "name": "Karagwe"},
    {"id": "KRI", "tag": "KRI", "name": "Douriango"},
    {"id": "KRL", "tag": "KRL", "name": "Karelia"},
    {"id": "KRN", "tag": "KRN", "name": "Karen"},
    {"id": "KRT", "tag": "KRT", "name": "Kaarta"},
    {"id": "KRU", "tag": "KRU", "name": "Kru"},
    {"id": "KSN", "tag": "KSN", "name": "Kasanje"},
    {"id": "KSS", "tag": "KSS", "name": "Kissi"},
    {"id": "KTI", "tag": "KTI", "name": "Kutai"},
    {"id": "KTU", "tag": "KTU", "name": "Kartu"},
    {"id": "KUN", "tag": "KUN", "name": "Kunduz"},
    {"id": "KUT", "tag": "KUT", "name": "Kutch"},
    {"id": "KYN", "tag": "KYN", "name": "Pilbara"},
    {"id": "KYR", "tag": "KYR", "name": "Kirgizia"},
    {"id": "KZH", "tag": "KZH", "name": "Kishi Zhuz"},
    {"id": "KZM", "tag": "KZM", "name": "Kazembe"},
    {"id": "LAD", "tag": "LAD", "name": "Ladakh"},
    {"id": "LAH", "tag": "LAH", "name": "Lahej"},
    {"id": "LAN", "tag": "LAN", "name": "Lanfang"},
    {"id": "LAO", "tag": "LAO", "name": "Laos"},
    {"id": "LAT", "tag": "LAT", "name": "Latvia"},
    {"id": "LBA", "tag": "LBA", "name": "Luba"},
    {"id": "LBL", "tag": "LBL", "name": "Las Bela"},
    {"id": "LBY", "tag": "LBY", "name": "Libya"},
    {"id": "LEB", "tag": "LEB", "name": "Lebanon"},
    {"id": "LEO", "tag": "LEO", "name": "León"},
    {"id": "LGA", "tag": "LGA", "name": "Lega"},
    {"id": "LIB", "tag": "LIB", "name": "Liberia"},
    {"id": "LIM", "tag": "LIM", "name": "Limburg"},
    {"id": "LIP", "tag": "LIP", "name": "Lippe"},
    {"id": "LIT", "tag": "LIT", "name": "Lithuania"},
    {"id": "LKT", "tag": "LKT", "name": "Great Sioux Nation"},   # Lakota's name with its laws
    {"id": "LMW", "tag": "LMW", "name": "Lomwe"},
    {"id": "LND", "tag": "LND", "name": "Lunda"},
    {"id": "LNG", "tag": "LNG", "name": "Loango"},
    {"id": "LOM", "tag": "LOM", "name": "Lombardia"},
    {"id": "LOU", "tag": "LOU", "name": "New France"},   # Louisiana's name with its laws
    {"id": "LRR", "tag": "LRR", "name": "Larrakia"},
    {"id": "LUA", "tag": "LUA", "name": "Luang Prabang"},
    {"id": "LUB", "tag": "LUB", "name": "Lübeck"},
    {"id": "LUC", "tag": "LUC", "name": "Lucca"},
    {"id": "LUO", "tag": "LUO", "name": "Luo"},
    {"id": "LUR", "tag": "LUR", "name": "Bakhtiari"},   # Luristan's name with its laws
    {"id": "LUX", "tag": "LUX", "name": "Luxembourg"},
    {"id": "LZO", "tag": "LZO", "name": "Barotse"},
    {"id": "MAD", "tag": "MAD", "name": "Merina Kingdom"},   # Madagascar's name with its laws
    {"id": "MAH", "tag": "MAH", "name": "Mahra"},
    {"id": "MAI", "tag": "MAI", "name": "Maimana"},
    {"id": "MAK", "tag": "MAK", "name": "Makran"},
    {"id": "MAL", "tag": "MAL", "name": "Mali"},
    {"id": "MAS", "tag": "MAS", "name": "Mascara"},
    {"id": "MAY", "tag": "MAY", "name": "Maya"},
    {"id": "MAZ", "tag": "MAZ", "name": "Mazandaran"},
    {"id": "MBS", "tag": "MBS", "name": "Mombasa"},
    {"id": "MCH", "tag": "MCH", "name": "Manchuria"},
    {"id": "MCO", "tag": "MCO", "name": "Michoacán"},
    {"id": "MCR", "tag": "MCR", "name": "Micronesia"},
    {"id": "MDI", "tag": "MDI", "name": "Mirndi"},
    {"id": "MDK", "tag": "MDK", "name": "Mandinka"},
    {"id": "MEC", "tag": "MEC", "name": "Mecklenburg"},
    {"id": "MEI", "tag": "MEI", "name": "Saxe-Meiningen"},
    {"id": "MEW", "tag": "MEW", "name": "Mewar"},
    {"id": "MGD", "tag": "MGD", "name": "Maguindanao"},
    {"id": "MGH", "tag": "MGH", "name": "Khasi"},
    {"id": "MGL", "tag": "MGL", "name": "Great Mongolian State"},   # Mongolia's name with its laws
    {"id": "MJK", "tag": "MJK", "name": "Mijikenda"},
    {"id": "MJT", "tag": "MJT", "name": "Majerteen"},
    {"id": "MKT", "tag": "MKT", "name": "Miskito Kingdom"},   # Miskitia's name with its laws
    {"id": "MKU", "tag": "MKU", "name": "Makua"},
    {"id": "MLD", "tag": "MLD", "name": "Maldives"},
    {"id": "MLT", "tag": "MLT", "name": "Malta"},
    {"id": "MNB", "tag": "MNB", "name": "Mangbetu"},
    {"id": "MNC", "tag": "MNC", "name": "Manica"},
    {"id": "MND", "tag": "MND", "name": "Mindanao"},
    {"id": "MNG", "tag": "MNG", "name": "Minas Gerais"},
    {"id": "MNL", "tag": "MNL", "name": "Mingrelia"},
    {"id": "MNP", "tag": "MNP", "name": "Manipur"},
    {"id": "MOD", "tag": "MOD", "name": "Modena"},
    {"id": "MOL", "tag": "MOL", "name": "Moldavia"},
    {"id": "MON", "tag": "MON", "name": "Montenegro"},
    {"id": "MOR", "tag": "MOR", "name": "Morocco"},
    {"id": "MOS", "tag": "MOS", "name": "Mossi"},
    {"id": "MPH", "tag": "MPH", "name": "Muang Phuan"},
    {"id": "MRA", "tag": "MRA", "name": "Mara"},
    {"id": "MRD", "tag": "MRD", "name": "Erzya-Moksha"},
    {"id": "MRI", "tag": "MRI", "name": "Mari El"},
    {"id": "MRN", "tag": "MRN", "name": "Mirning"},
    {"id": "MRV", "tag": "MRV", "name": "Maravi"},
    {"id": "MSC", "tag": "MSC", "name": "Muscogee"},
    {"id": "MSH", "tag": "MSH", "name": "Mashona"},
    {"id": "MSI", "tag": "MSI", "name": "Masai"},
    {"id": "MSK", "tag": "MSK", "name": "Maseko"},
    {"id": "MSN", "tag": "MSN", "name": "Massina"},
    {"id": "MST", "tag": "MST", "name": "Mecklenburg-Strelitz"},
    {"id": "MTB", "tag": "MTB", "name": "Ndebele"},
    {"id": "MTC", "tag": "MTC", "name": "Métis"},
    {"id": "MTP", "tag": "MTP", "name": "Mutapa"},
    {"id": "MUI", "tag": "MUI", "name": "Muisca"},
    {"id": "MYB", "tag": "MYB", "name": "Mayurbhanj"},
    {"id": "MYI", "tag": "MYI", "name": "Mayi"},
    {"id": "MYS", "tag": "MYS", "name": "Mysore"},
    {"id": "MZB", "tag": "MZB", "name": "Mzab"},
    {"id": "NAG", "tag": "NAG", "name": "Nagpur"},
    {"id": "NAH", "tag": "NAH", "name": "Anahuac"},
    {"id": "NAL", "tag": "NAL", "name": "Natalia"},
    {"id": "NAM", "tag": "NAM", "name": "Nama"},
    {"id": "NAR", "tag": "NAR", "name": "Narsinghpur"},
    {"id": "NAS", "tag": "NAS", "name": "Nassau"},
    {"id": "NAV", "tag": "NAV", "name": "Navarra"},
    {"id": "NAW", "tag": "NAW", "name": "Nawanagar"},
    {"id": "NBA", "tag": "NBA", "name": "Nuba"},
    {"id": "NBS", "tag": "NBS", "name": "New Brunswick"},
    {"id": "NCA", "tag": "NCA", "name": "Mountain Republic"},
    {"id": "NCR", "tag": "NCR", "name": "North Carolina"},
    {"id": "NEJ", "tag": "NEJ", "name": "Nejd"},
    {"id": "NEN", "tag": "NEN", "name": "New England"},
    {"id": "NEP", "tag": "NEP", "name": "Nepal"},
    {"id": "NEW", "tag": "NEW", "name": "Newfoundland"},
    {"id": "NGA", "tag": "NGA", "name": "Naga"},
    {"id": "NGF", "tag": "NGF", "name": "North German Federation"},
    {"id": "NGU", "tag": "NGU", "name": "Ngarru"},
    {"id": "NIC", "tag": "NIC", "name": "Nicaragua"},
    {"id": "NNG", "tag": "NNG", "name": "Noongar"},
    {"id": "NNV", "tag": "NNV", "name": "Nunavut"},
    {"id": "NOR", "tag": "NOR", "name": "Norway"},
    {"id": "NPU", "tag": "NPU", "name": "North Peru"},
    {"id": "NRU", "tag": "NRU", "name": "Nauru"},
    {"id": "NSW", "tag": "NSW", "name": "New South Wales"},
    {"id": "NTO", "tag": "NTO", "name": "Ngāti Toa"},
    {"id": "NTU", "tag": "NTU", "name": "Ngāi Tahu"},
    {"id": "NUE", "tag": "NUE", "name": "Nuer"},
    {"id": "NVJ", "tag": "NVJ", "name": "Navajo"},
    {"id": "NVL", "tag": "NVL", "name": "Navajoland"},
    {"id": "NVS", "tag": "NVS", "name": "Nova Scotia"},
    {"id": "NYL", "tag": "NYL", "name": "Nyulnyulan"},
    {"id": "NYM", "tag": "NYM", "name": "Unyamwezi"},
    {"id": "NYP", "tag": "NYP", "name": "Ngumpin-Yapa"},
    {"id": "NYR", "tag": "NYR", "name": "Ngayarda"},
    {"id": "NZL", "tag": "NZL", "name": "New Zealand"},
    {"id": "NZP", "tag": "NZP", "name": "Nimíipuu"},
    {"id": "OAX", "tag": "OAX", "name": "Oaxaca"},
    {"id": "OCC", "tag": "OCC", "name": "Occitania"},
    {"id": "OGD", "tag": "OGD", "name": "Ogaden"},
    {"id": "OLD", "tag": "OLD", "name": "Oldenburg"},
    {"id": "OMA", "tag": "OMA", "name": "Oman"},
    {"id": "OMO", "tag": "OMO", "name": "Omo"},
    {"id": "ONT", "tag": "ONT", "name": "Ontario"},
    {"id": "ORA", "tag": "ORA", "name": "Winburg"},   # Oranje's name with its laws
    {"id": "ORG", "tag": "ORG", "name": "Oregon"},
    {"id": "ORI", "tag": "ORI", "name": "Orissa"},
    {"id": "ORM", "tag": "ORM", "name": "Orma"},
    {"id": "ORN", "tag": "ORN", "name": "Orinoco"},
    {"id": "OUA", "tag": "OUA", "name": "Tagant"},
    {"id": "OVB", "tag": "OVB", "name": "Ovambo"},
    {"id": "OVM", "tag": "OVM", "name": "Ovimbundu"},
    {"id": "OYO", "tag": "OYO", "name": "Oyo"},
    {"id": "OZH", "tag": "OZH", "name": "Orta Zhuz"},
    {"id": "PAA", "tag": "PAA", "name": "Paakintyi"},
    {"id": "PAL", "tag": "PAL", "name": "Palestine"},
    {"id": "PAR", "tag": "PAR", "name": "Parma"},
    {"id": "PAT", "tag": "PAT", "name": "Mapuche"},
    {"id": "PAU", "tag": "PAU", "name": "Paulistânia"},
    {"id": "PCO", "tag": "PCO", "name": "Puerto Rico"},
    {"id": "PDI", "tag": "PDI", "name": "Pedi"},
    {"id": "PEU", "tag": "PEU", "name": "Peru"},
    {"id": "PHI", "tag": "PHI", "name": "Philippines"},
    {"id": "PHL", "tag": "PHL", "name": "Philippolis"},
    {"id": "PLP", "tag": "PLP", "name": "Palanpur"},
    {"id": "PLY", "tag": "PLY", "name": "Tahiti"},
    {"id": "PMA", "tag": "PMA", "name": "Pama"},
    {"id": "PNI", "tag": "PNI", "name": "Riograndense Republic"},   # Piratini's name with its laws
    {"id": "PNM", "tag": "PNM", "name": "Panama"},
    {"id": "POL", "tag": "POL", "name": "Poland"},
    {"id": "POM", "tag": "POM", "name": "Pomerania"},
    {"id": "PON", "tag": "PON", "name": "Pontianak"},
    {"id": "PPU", "tag": "PPU", "name": "Papua"},
    {"id": "PRA", "tag": "PRA", "name": "Grão-Pará"},
    {"id": "PRC", "tag": "PRC", "name": "Paris Commune"},
    {"id": "PRG", "tag": "PRG", "name": "Paraguay"},
    {"id": "PRK", "tag": "PRK", "name": "Perak"},
    {"id": "PRM", "tag": "PRM", "name": "Perm"},
    {"id": "PTA", "tag": "PTA", "name": "Patiala"},
    {"id": "PTN", "tag": "PTN", "name": "Patna"},
    {"id": "PUD", "tag": "PUD", "name": "Pudukottai"},
    {"id": "PUE", "tag": "PUE", "name": "Pueblo"},
    {"id": "PWN", "tag": "PWN", "name": "Pawnee"},
    {"id": "QIA", "tag": "QIA", "name": "Qian"},
    {"id": "QUE", "tag": "QUE", "name": "Quebec"},
    {"id": "QWR", "tag": "QWR", "name": "Qwara"},
    {"id": "RGB", "tag": "RGB", "name": "Reguibat"},
    {"id": "RHE", "tag": "RHE", "name": "Rhineland"},
    {"id": "RIO", "tag": "RIO", "name": "Río Grande"},
    {"id": "RSM", "tag": "RSM", "name": "San Marco"},
    {"id": "RSR", "tag": "RSR", "name": "Russian Republic"},
    {"id": "RWD", "tag": "RWD", "name": "Rwanda"},
    {"id": "RYU", "tag": "RYU", "name": "Ryukyu"},
    {"id": "SAF", "tag": "SAF", "name": "Cape of Good Hope"},   # South Africa's name with its laws
    {"id": "SAH", "tag": "SAH", "name": "Sahrawi"},
    {"id": "SAK", "tag": "SAK", "name": "Siak"},
    {"id": "SAN", "tag": "SAN", "name": "San"},
    {"id": "SAR", "tag": "SAR", "name": "Sardinia-Piedmont"},
    {"id": "SAS", "tag": "SAS", "name": "South Australia"},
    {"id": "SAT", "tag": "SAT", "name": "Satara"},
    {"id": "SAV", "tag": "SAV", "name": "Savoy"},
    {"id": "SAX", "tag": "SAX", "name": "Saxony"},
    {"id": "SC1", "tag": "SC1", "name": "Nueva España"},
    {"id": "SC2", "tag": "SC2", "name": "Nueva Granada"},
    {"id": "SC3", "tag": "SC3", "name": "Perú"},
    {"id": "SC4", "tag": "SC4", "name": "Río de la Plata"},
    {"id": "SCH", "tag": "SCH", "name": "Schleswig"},
    {"id": "SCM", "tag": "SCM", "name": "Schaumburg-Lippe"},
    {"id": "SCN", "tag": "SCN", "name": "Scania"},
    {"id": "SCO", "tag": "SCO", "name": "Scotland"},
    {"id": "SCR", "tag": "SCR", "name": "South Carolina"},
    {"id": "SCT", "tag": "SCT", "name": "Sip Song Chau Tai"},
    {"id": "SCW", "tag": "SCW", "name": "Schwarzburg"},
    {"id": "SDM", "tag": "SDM", "name": "Sidamo"},
    {"id": "SEL", "tag": "SEL", "name": "Selangor"},
    {"id": "SEQ", "tag": "SEQ", "name": "Sequoyah"},   # Indian Territory's name with its laws
    {"id": "SER", "tag": "SER", "name": "Serbia"},
    {"id": "SGF", "tag": "SGF", "name": "South German Federation"},
    {"id": "SGU", "tag": "SGU", "name": "Segou"},
    {"id": "SHA", "tag": "SHA", "name": "Shandong"},
    {"id": "SHN", "tag": "SHN", "name": "Shanxi"},
    {"id": "SHS", "tag": "SHS", "name": "Shan"},
    {"id": "SHW", "tag": "SHW", "name": "Shewa"},
    {"id": "SIB", "tag": "SIB", "name": "Siberia"},
    {"id": "SIC", "tag": "SIC", "name": "Two Sicilies"},
    {"id": "SIH", "tag": "SIH", "name": "Sichuan"},
    {"id": "SIK", "tag": "SIK", "name": "Sikkim"},
    {"id": "SIL", "tag": "SIL", "name": "Sierra Leone"},
    {"id": "SIN", "tag": "SIN", "name": "Sindh"},
    {"id": "SKH", "tag": "SKH", "name": "Evenki"},
    {"id": "SKM", "tag": "SKM", "name": "Usukuma"},
    {"id": "SKY", "tag": "SKY", "name": "Sakuye"},
    {"id": "SLK", "tag": "SLK", "name": "Selk’nam"},
    {"id": "SLO", "tag": "SLO", "name": "Slovenia"},
    {"id": "SLS", "tag": "SLS", "name": "Séliš"},
    {"id": "SLV", "tag": "SLV", "name": "Slovakia"},
    {"id": "SLW", "tag": "SLW", "name": "Sulawesi"},
    {"id": "SMB", "tag": "SMB", "name": "Sambas"},
    {"id": "SMI", "tag": "SMI", "name": "Sapmi"},
    {"id": "SML", "tag": "SML", "name": "Yat’siminoli"},
    {"id": "SNA", "tag": "SNA", "name": "Sena"},
    {"id": "SNG", "tag": "SNG", "name": "Sangu"},
    {"id": "SOK", "tag": "SOK", "name": "Sokoto"},
    {"id": "SPA", "tag": "SPA", "name": "Spain"},
    {"id": "SPC", "tag": "SPC", "name": "Carlist Spain"},
    {"id": "SPU", "tag": "SPU", "name": "South Peru"},
    {"id": "SRA", "tag": "SRA", "name": "Sara"},
    {"id": "SRB", "tag": "SRB", "name": "Sorbia"},
    {"id": "SRK", "tag": "SRK", "name": "Surakarta"},
    {"id": "SRR", "tag": "SRR", "name": "Serer"},
    {"id": "SSU", "tag": "SSU", "name": "Susu"},
    {"id": "STG", "tag": "STG", "name": "Sintang"},
    {"id": "SUD", "tag": "SUD", "name": "Funj"},   # Sudan's name with its laws
    {"id": "SUL", "tag": "SUL", "name": "Sulu"},
    {"id": "SUR", "tag": "SUR", "name": "Surguja"},
    {"id": "SVN", "tag": "SVN", "name": "Svaneti"},
    {"id": "SWE", "tag": "SWE", "name": "Sweden"},
    {"id": "SWI", "tag": "SWI", "name": "Switzerland"},
    {"id": "SWT", "tag": "SWT", "name": "Swat"},
    {"id": "SWZ", "tag": "SWZ", "name": "Swaziland"},
    {"id": "SYR", "tag": "SYR", "name": "Syria"},
    {"id": "TAR", "tag": "TAR", "name": "Tatarstan"},
    {"id": "TAS", "tag": "TAS", "name": "Tasmania"},
    {"id": "TBI", "tag": "TBI", "name": "Tubu"},
    {"id": "TEK", "tag": "TEK", "name": "Tekna"},
    {"id": "TEX", "tag": "TEX", "name": "Texas"},
    {"id": "TGI", "tag": "TGI", "name": "Tungi"},
    {"id": "TGR", "tag": "TGR", "name": "Tigray"},
    {"id": "THL", "tag": "THL", "name": "Tehuelche"},
    {"id": "TIB", "tag": "TIB", "name": "Tibet"},
    {"id": "TID", "tag": "TID", "name": "Tidore"},
    {"id": "TIP", "tag": "TIP", "name": "Tipperah"},
    {"id": "TIR", "tag": "TIR", "name": "Tiris"},
    {"id": "TIV", "tag": "TIV", "name": "Tivland"},
    {"id": "TJI", "tag": "TJI", "name": "Tajikistan"},
    {"id": "TKE", "tag": "TKE", "name": "Teke"},
    {"id": "TKI", "tag": "TKI", "name": "Tarki"},
    {"id": "TMN", "tag": "TMN", "name": "Temne"},
    {"id": "TNG", "tag": "TNG", "name": "Tonga"},
    {"id": "TNS", "tag": "TNS", "name": "Tungus"},
    {"id": "TOB", "tag": "TOB", "name": "Toba"},
    {"id": "TPI", "tag": "TPI", "name": "Tupinamba"},
    {"id": "TPS", "tag": "TPS", "name": "Toposa"},
    {"id": "TRA", "tag": "TRA", "name": "Travancore"},
    {"id": "TRC", "tag": "TRC", "name": "Turkmenistan"},
    {"id": "TRE", "tag": "TRE", "name": "Trieste"},
    {"id": "TRI", "tag": "TRI", "name": "Tripolitania"},
    {"id": "TRK", "tag": "TRK", "name": "Turkana"},
    {"id": "TRM", "tag": "TRM", "name": "Turkmenia"},
    {"id": "TRN", "tag": "TRN", "name": "Transvaal"},
    {"id": "TRS", "tag": "TRS", "name": "Transylvania"},
    {"id": "TRZ", "tag": "TRZ", "name": "Trarza"},
    {"id": "TSW", "tag": "TSW", "name": "Tswana"},
    {"id": "TUA", "tag": "TUA", "name": "Tuat"},
    {"id": "TUG", "tag": "TUG", "name": "Touggourt"},
    {"id": "TUN", "tag": "TUN", "name": "Tunis"},
    {"id": "TUS", "tag": "TUS", "name": "Tuscany"},
    {"id": "TUV", "tag": "TUV", "name": "Tuva"},
    {"id": "TWT", "tag": "TWT", "name": "Tawantinsuyu"},
    {"id": "UBD", "tag": "UBD", "name": "United Baltic Provinces"},
    {"id": "UCA", "tag": "UCA", "name": "Central America"},
    {"id": "UDM", "tag": "UDM", "name": "Udmurtia"},
    {"id": "ULR", "tag": "ULR", "name": "Uluru"},
    {"id": "ULS", "tag": "ULS", "name": "Ulster"},
    {"id": "ULT", "tag": "ULT", "name": "Ulta"},
    {"id": "UNT", "tag": "UNT", "name": "United Tribes"},
    {"id": "UOM", "tag": "UOM", "name": "Michigan"},
    {"id": "URL", "tag": "URL", "name": "Ural"},
    {"id": "URU", "tag": "URU", "name": "Uruguay"},
    {"id": "UTE", "tag": "UTE", "name": "Ute"},
    {"id": "UTR", "tag": "UTR", "name": "Utetera"},
    {"id": "UYA", "tag": "UYA", "name": "Uyao"},
    {"id": "UZB", "tag": "UZB", "name": "Uzbekistan"},
    {"id": "UZH", "tag": "UZH", "name": "Uly Zhuz"},
    {"id": "VEN", "tag": "VEN", "name": "Venice"},
    {"id": "VIE", "tag": "VIE", "name": "Vientiane"},
    {"id": "VND", "tag": "VND", "name": "Venda"},
    {"id": "VNT", "tag": "VNT", "name": "Vanuatu"},
    {"id": "VNZ", "tag": "VNZ", "name": "Venezuela"},
    {"id": "WAD", "tag": "WAD", "name": "Wadai"},
    {"id": "WAL", "tag": "WAL", "name": "Wallachia"},
    {"id": "WAS", "tag": "WAS", "name": "Western Australia"},
    {"id": "WBL", "tag": "WBL", "name": "Griqualand"},
    {"id": "WDJ", "tag": "WDJ", "name": "Wiradjuri"},
    {"id": "WEI", "tag": "WEI", "name": "Saxe-Weimar"},
    {"id": "WES", "tag": "WES", "name": "Westphalia"},
    {"id": "WIN", "tag": "WIN", "name": "West Indies"},
    {"id": "WKB", "tag": "WKB", "name": "Waka-Gabi"},
    {"id": "WLD", "tag": "WLD", "name": "Waldeck"},
    {"id": "WLG", "tag": "WLG", "name": "Welega"},
    {"id": "WLL", "tag": "WLL", "name": "Wallonia"},
    {"id": "WLO", "tag": "WLO", "name": "Wello"},
    {"id": "WLS", "tag": "WLS", "name": "Wales"},
    {"id": "WLT", "tag": "WLT", "name": "Wolaita"},
    {"id": "WRD", "tag": "WRD", "name": "Wardaman"},
    {"id": "WRR", "tag": "WRR", "name": "Worrorra"},
    {"id": "WSG", "tag": "WSG", "name": "Warsangali"},
    {"id": "WTI", "tag": "WTI", "name": "Anangu"},
    {"id": "WTU", "tag": "WTU", "name": "Witu"},
    {"id": "WUR", "tag": "WUR", "name": "Württemberg"},
    {"id": "WYU", "tag": "WYU", "name": "Wayuu"},
    {"id": "XHO", "tag": "XHO", "name": "Xhosa"},
    {"id": "XIB", "tag": "XIB", "name": "Xibei"},
    {"id": "XIN", "tag": "XIN", "name": "Uyghuristan"},
    {"id": "YAK", "tag": "YAK", "name": "Yakutia"},
    {"id": "YEM", "tag": "YEM", "name": "Yemen"},
    {"id": "YGU", "tag": "YGU", "name": "Yolngu"},
    {"id": "YKA", "tag": "YKA", "name": "Yaka"},
    {"id": "YOG", "tag": "YOG", "name": "Yogyakarta"},
    {"id": "YUC", "tag": "YUC", "name": "Yucatán"},
    {"id": "YUE", "tag": "YUE", "name": "Yue"},
    {"id": "YUN", "tag": "YUN", "name": "Yunnan"},
    {"id": "YUR", "tag": "YUR", "name": "Yura"},
    {"id": "YUZ", "tag": "YUZ", "name": "Yuanzhumin"},
    {"id": "YYT", "tag": "YYT", "name": "Yorta Yorta"},
    {"id": "ZAI", "tag": "ZAI", "name": "Qasimid State"},   # Azal's name with its laws
    {"id": "ZAN", "tag": "ZAN", "name": "Zanzibar"},
    {"id": "ZHI", "tag": "ZHI", "name": "Zhili"},
    {"id": "ZIM", "tag": "ZIM", "name": "Zimbabwe"},
    {"id": "ZND", "tag": "ZND", "name": "Azande"},
    {"id": "ZUL", "tag": "ZUL", "name": "Zulu"},
    {"id": "ZWY", "tag": "ZWY", "name": "Zuwayya"},
    # the mod's own tags (NEW_TAGS), on their land in _tools/anp_releasable.txt
    {"id": "DAL", "tag": "DAL", "name": "Dalmatia"},
    {"id": "FEO", "tag": "FEO", "name": "Theodoro"},
    {"id": "FLK", "tag": "FLK", "name": "Falkland Islands"},
    {"id": "GEN", "tag": "GEN", "name": "Genoa"},
    {"id": "GUY", "tag": "GUY", "name": "Guyana"},
    {"id": "HRZ", "tag": "HRZ", "name": "Herzegovina"},
    {"id": "LIV", "tag": "LIV", "name": "Livonia"},
    {"id": "MCD", "tag": "MCD", "name": "Macedonia"},
    {"id": "MOV", "tag": "MOV", "name": "Moravia"},
    {"id": "NOL", "tag": "NOL", "name": "Northumbria"},
    {"id": "PRO", "tag": "PRO", "name": "Provence"},
    {"id": "SAA", "tag": "SAA", "name": "Saarland"},
    {"id": "SLA", "tag": "SLA", "name": "Silesia"},
    {"id": "TBZ", "tag": "TBZ", "name": "Trebizond"},
    {"id": "VRD", "tag": "VRD", "name": "Macedonia"},   # its dynamic name while no MCD exists
    {"id": "VRM", "tag": "VRM", "name": "Vermont"},
]
