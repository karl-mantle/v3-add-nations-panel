"""
The nations the panel can place, and each kind's technology and laws.
Edit these lists, then rerun _tools/render_flags.py (if panel entries changed) and the generator.

  recognised    - recognised centralised states (All Tags nations' technology based on vanilla Great Britain)
  unrecognised  - unrecognised centralised states (All Tags nations' technology based on vanilla Great Qing,
                  about half as much)

The panel, opened by the button under the Ledger, is meant for observers. It places the
POTENTIAL_NATIONS (with their own borders) and the ALL_TAGS (on their releasable land from the
v3-all-tags-releasable mod, or on one province to colonise from when Decentralised World is loaded).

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
    "SEQ": "law_presidential_republic",
    "SPU": "law_presidential_republic",
    "SWI": "law_parliamentary_republic",
    "TEX": "law_presidential_republic",
    "TRN": "law_presidential_republic",
    "UCA": "law_presidential_republic",
    "URU": "law_presidential_republic",
    "USA": "law_presidential_republic",
    "VNZ": "law_presidential_republic",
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
}

# ---------------------------------------------------------------- the spawn panel
# The panel opened by the button under the Ledger lists these; clicking a row places it. Tabs:
# Historical and Fantasy (POTENTIAL_NATIONS, by "fantasy"), Empires (nothing yet) and All Tags (ALL_TAGS).
# One entry per variant, so a tag can be listed more than once (1836 Russia and the USSR). A row is
# greyed out while its tag exists.
#   "id":        unique key (letters, digits and _). A placed potential nation gets the variable
#                anp_nation_<id in lower case> (e.g. anp_nation_azb_commune), to tell entries apart
#   "tag":       a vanilla tag
#   "flag":      optional: the vanilla coat of arms drawn as its flag (common/coat_of_arms, e.g.
#                "GER_monarchy"); by default the tag's untriggered flag_definitions entry. Flags are
#                drawn by _tools/render_flags.py: rerun it, then the generator, after changing these.
#   "flag_canton": optional: the overlord's tag, when the game draws its canton (its flag's
#                subject_canton) in the top-left corner: only when the subject's flag definition has
#                allow_overlord_canton = yes, and the flag is then its coa_with_overlord_canton
#                (e.g. the British Raj: "flag": "BIC_subject", "flag_canton": "GBR")
#   "flag_canton_scale": optional: the definition's overlord_canton_scale, default [0.5, 0.5]
#   "name":      the name shown in the list
#   "fantasy":   (POTENTIAL_NATIONS) True for a nation that never existed in this form (Fantasy tab);
#                the others are listed under Historical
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
#       "vanilla_1836": tag      the provinces that vanilla tag held in 1836
#       "releasable":   tag      the land vanilla releases or forms that tag with (country_creation,
#                                then country_formation, then its cultures' homelands)
#       "states":   [...]        whole state regions
#       "provinces": [...]       single provinces ("x1A2B3C"), e.g. one culture's part of a state
#       "exclude_states": [...], "exclude_provinces": [...]
#                All Tags nations get one province instead when Decentralised World is loaded: their own 1836
#                province in their capital state, city hub first (or "province": "x1A2B3C"); otherwise
#                their land in the v3-all-tags-releasable mod.
#   "variables": optional country variables set when placed, e.g. ["ROM_united_principality"],
#                which vanilla's dynamic names and flags of WAL test for "United Principalities"
#   "overlord":  optional tag: the row is only usable while that tag exists, and the nation becomes
#                its subject when placed ("subject_type", default "protectorate")
#   "overlord_subject_of": optional tag: the row is also only usable while the overlord is that tag's
#                direct subject (Upper Peru needs PEU under SPA for its name)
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
# It gets its tier's technology, these laws and the technology they need; on Decentralised World also
# Frontier Colonisation.
POTENTIAL_NATIONS = [
    # ---- recognised
    {"id": "GER_RELEASE", "tag": "GER", "name": "German Empire", "subtitle": "Frankfurt National Assembly, 1848",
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
    {"id": "MOL_MOLDOVA", "tag": "MOL", "name": "Moldova", "subtitle": "Republic of Moldova, 1994",
     "description": "Bessarabia, the land between the Prut and the Dniester that Russia took from Moldavia in 1812, declared its independence from the Soviet Union in 1991 and adopted its constitution in 1994. It holds the left-bank strip of Transnistria but not the north of Khotyn or the southern Budjak, which went to Ukraine.",
     "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_BESSARABIA",
     "territory": {"states": ["STATE_BESSARABIA"],
                   # Khotyn (the north-west tip) and the Budjak (Bolgrad, Akkerman, Izmail) are Ukraine's
                   "exclude_provinces": ["x79D62E", "x5F2259", "x23621B", "xB0E0A0"],
                   "provinces": [   # Cherson's Transnistria: Ribnita, Dubasari, Tiraspol
                           "x0E1864", "xA81C77", "x3E66A1"]},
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
         "law_no_migration_controls",         # migration
         "law_dedicated_police",              # policing
         "law_womens_suffrage",               # rights_of_women
         "law_slavery_banned",                # slavery
         "law_proportional_taxation",         # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "AZB_COMMUNE", "tag": "AZB", "name": "Baku Commune", "subtitle": "Baku Soviet, 1918",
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
    {"id": "AZB_CENTROCASPIAN", "tag": "AZB", "name": "Centrocaspian Dictatorship", "subtitle": "British-backed Baku, 1918",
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
    {"id": "AZB_ADR", "tag": "AZB", "name": "Azerbaijan", "subtitle": "Azerbaijan Democratic Republic, 1918",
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
    {"id": "FRA_EMPIRE", "tag": "FRA", "name": "French Empire", "subtitle": "Empire of the 130 departments, 1812",
     "description": "At its height in 1812 Napoleon's Empire ruled directly from Hamburg and Lubeck to Rome, with the Low Countries, the left bank of the Rhine, Piedmont, Tuscany, the Illyrian Provinces and Catalonia all made French departments, and the Confederation of the Rhine, Italy, Naples and the Duchy of Warsaw as its satellites.",
     "flag": "FRA_second_empire", "kind": "recognised", "tech_tier": 1, "capital_state": "STATE_ILE_DE_FRANCE",
     "variables": ["bonapartist_restoration_var", "one_true_french_dynasty"],   # vanilla's French Empire name
     "territory": {"states": [
         "STATE_ILE_DE_FRANCE", "STATE_PROVENCE", "STATE_NORMANDY", "STATE_LANGUEDOC", "STATE_RHONE",
         "STATE_FRENCH_LOW_COUNTRIES", "STATE_PICARDY", "STATE_ALSACE_LORRAINE", "STATE_POITOU", "STATE_GUYENNE",
         "STATE_AUVERGNE_LIMOUSIN", "STATE_BRITTANY", "STATE_BURGUNDY", "STATE_CHAMPAGNE", "STATE_FRANCHE_COMTE",
         "STATE_LORRAINE", "STATE_AQUITAINE", "STATE_ORLEANS", "STATE_MAINE_ANJOU", "STATE_CORSICA",
         "STATE_HOLLAND", "STATE_FRIESLAND", "STATE_GELRE", "STATE_WALLONIA", "STATE_FLANDERS",   # the Low Countries
         "STATE_RHINELAND", "STATE_ELBE",                     # the left bank; Bremen, Hamburg, Stade, Luneburg
         "STATE_PIEDMONT", "STATE_SAVOY", "STATE_TUSCANY", "STATE_LAZIO", "STATE_UMBRIA",
         "STATE_CATALONIA",                                   # annexed in 1812
         "STATE_SLOVENIA", "STATE_ISTRIA", "STATE_CROATIA", "STATE_DALMATIA"],   # the Illyrian Provinces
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
                           "xB4D292"]},                       # Styria's Slovene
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
    {"id": "RHN_1806", "tag": "RHN", "name": "Confederation of the Rhine", "subtitle": "Rheinbund, 1806",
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
    {"id": "CAU_1918", "tag": "CAU", "name": "Transcaucasia", "subtitle": "Transcaucasian Democratic Federative Republic, 1918",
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
    {"id": "AFS_CONGO", "tag": "AFS", "name": "Congo Free State", "subtitle": "Leopold II's Free State, 1885",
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
    {"id": "BIC_RAJ", "tag": "BIC", "name": "British Raj", "subtitle": "Indian Empire, 1858",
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
         "law_no_migration_controls",         # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_free_trade",                    # trade_policy
     ]},
    {"id": "BIC_EIC", "tag": "BIC", "name": "British East India Company", "subtitle": "Company rule, 1857",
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
    {"id": "BIC_BENGAL", "tag": "BIC", "fantasy": True, "name": "Bengal Free State", "subtitle": "Independent British Bengal",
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
    {"id": "BNT_VOIVODESHIP", "tag": "BNT", "name": "Serbian Voivodship", "subtitle": "Voivodeship of Serbia and Banat of Temeschwar, 1849",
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
    {"id": "SIC_REPUBLIC", "tag": "SIC", "name": "Sicily", "subtitle": "Sicilian Revolution, 1848",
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
    {"id": "SIC_TWO_SICILIES", "tag": "SIC", "name": "Two Sicilies", "subtitle": "Kingdom of the Two Sicilies, 1816",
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
                   "provinces": ["x3060BF", "x36B2E3",                 # Istria's North Italian coast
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
    {"id": "HBC_COMPANY", "tag": "HBC", "name": "Hudson’s Bay Company", "subtitle": "Rupert's Land and the Columbia District, 1821",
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
    {"id": "SAF_CAPE", "tag": "SAF", "name": "Cape Colony", "subtitle": "Colony of the Cape of Good Hope, 1895",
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
    {"id": "TRN_SUID_AFRIKA", "tag": "TRN", "fantasy": True, "name": "Suid-Afrika", "subtitle": "The Boer union of South Africa",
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
    {"id": "ORA_SOVEREIGNTY", "tag": "ORA", "name": "Orange River Sovereignty", "subtitle": "British rule beyond the Orange, 1848",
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
    {"id": "ORG_COLUMBIA", "tag": "ORG", "name": "Columbia District", "subtitle": "Hudson's Bay Company department, 1821",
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
    {"id": "LAT_COURLAND", "tag": "LAT", "name": "Courland", "subtitle": "Duchy of Courland and Semigallia",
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
    {"id": "UNL_1815", "tag": "UNL", "name": "United Netherlands", "subtitle": "United Kingdom of the Netherlands, 1815",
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
    {"id": "UNL_BURGUNDY", "tag": "UNL", "fantasy": True, "name": "Burgundy", "subtitle": "Charles the Bold's kingdom",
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
    {"id": "PAP_ROMAN_REPUBLIC", "tag": "PAP", "name": "Roman Republic", "subtitle": "Triumvirate of Mazzini, 1849",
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
    {"id": "SCH_1848", "tag": "SCH", "name": "Schleswig-Holstein", "subtitle": "Provisional Government at Kiel, 1848",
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
    {"id": "SAF_UNION", "tag": "SAF", "name": "Union of South Africa", "subtitle": "British dominion, 1910",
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
    {"id": "TRN_COLONY", "tag": "TRN", "name": "Transvaal Colony", "subtitle": "Crown colony, 1902",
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
    {"id": "TAS_VDL", "tag": "TAS", "name": "Van Diemen’s Land", "subtitle": "Penal colony, 1825",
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
         "law_no_migration_controls",         # migration
         "law_dedicated_police",              # policing
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_mercantilism",                  # trade_policy
     ]},
    {"id": "TUS_ETRURIA", "tag": "TUS", "name": "Etruria", "subtitle": "Napoleonic kingdom, 1801",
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
    {"id": "UKR_FREE_TERRITORY", "tag": "UKR", "name": "Free Territory", "subtitle": "Makhnovshchina, 1918",
     "description": "Nestor Makhno's Revolutionary Insurgent Army held the steppe around Huliaipole from 1918 to 1921 as a stateless territory of free soviets and peasant communes, fighting Whites, nationalists and finally the Bolsheviks who destroyed it.",
     "flag": "UKR_free_state", "kind": "recognised", "tech_tier": 3, "capital_state": "STATE_TAURIDA",
     "territory": {"states": ["STATE_TAURIDA"], "provinces": [   # Cherson's Ukrainian
             "x0E1864", "x13997A", "x29EE58", "x305004", "x3DA304", "x3E5AF0", "x421B54", "x4ABD60",
             "x5BE6ED", "x652CE8", "x71E021", "x71E061", "x726291", "x73216A", "x7FC1CF", "x924D7E",
             "x925815", "x9E24DE", "xA669E7", "xB285AE", "xB5123B", "xCC0D93", "xD7E3C1", "xDCE378",
             "xE315A3", "xE4AA78", "xF0E0A0", "xF60A93", "xFD6659", "xFDD2CF"]},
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
         "law_no_migration_controls",         # migration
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
    {"id": "SAV_LYON", "tag": "SAV", "fantasy": True, "name": "Lyon", "subtitle": "The Franco-Provençal lands",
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
    {"id": "SAV_ROMANDY", "tag": "SAV", "name": "Romandy", "subtitle": "Lemanic Republic, 1798",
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
    {"id": "PNI_RIOGRANDENSE", "tag": "PNI", "name": "Riograndense Republic", "subtitle": "Ragamuffin War, 1836",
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
    {"id": "CTR_JULIANA", "tag": "CTR", "name": "Catharinense Republic", "subtitle": "Juliana Republic, 1839",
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
    {"id": "ARG_RIVER_PLATE", "tag": "ARG", "name": "River Plate", "subtitle": "British invasions, 1806",
     "description": "In 1806 and 1807 British expeditions seized Buenos Aires and then Montevideo, hoping to open the Spanish River Plate to British trade. The creole militias drove them out, and the victory fed the push for independence.",
     "flag": "ARG_subject", "flag_canton": "GBR", "overlord": "GBR", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "territory": {"provinces": [   # Buenos Aires's Platinean, Uruguay's Platinean
             "xB42CFD", "xB0C090", "x365A5B", "xBE8BB1", "x522FE7", "x257F09", "x9FC353", "xD4A781",
             "xD60BE9", "x9BF036", "x8D241F", "x273D46", "x1BC602", "x3724A0", "x264684", "xB04190",
             "x693145", "x672B93", "xD51453", "xD36F75", "x76B3DE", "xAF5FC7", "x43859F", "xDF0343",
             "xCA746C", "x302DDA", "x490187", "x4934E2", "xA46ED2", "xE69F06", "x46C43D", "x4E1442",
             "x65E74D", "xE25670", "x104529", "x3D3A57", "xEE9484", "x7764E0", "x466506", "x3F05CB",
             "xA7EB2E", "xCB8D8C", "x449F06", "x754BF8", "x3588C8", "x139DC8", "xD8A185", "xD5325F",
             "x49D0F9", "xFEBAD0", "xD45E0C", "xD8A44F", "x3EA75C"]},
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
    {"id": "ECU_QUITO", "tag": "ECU", "name": "Quito", "subtitle": "Royal Audiencia of Quito",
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
    {"id": "URU_CISPLATINA", "tag": "URU", "name": "Cisplatina", "subtitle": "Province of the Empire of Brazil, 1821",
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
    {"id": "URU_BANDA_ORIENTAL", "tag": "URU", "name": "Banda Oriental", "subtitle": "Spanish east bank of the Uruguay",
     "description": "The east bank of the Uruguay river was a Spanish borderland against Portuguese Brazil, ruled from Montevideo, founded in 1724, with the Jesuit Seven Missions to the north until they were lost in 1801.",
     "flag": "URU_subject_SPA", "overlord": "SPA", "subject_type": "colony", "kind": "recognised", "tech_tier": 3,
     "territory": {"states": ["STATE_URUGUAY"], "provinces": [   # Rio Grande Do Sul's Guarani
             "x38A72A", "x7678F5", "x5F39AB", "x161E6F", "x16C462", "x782568", "x7F701B"]},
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
    {"id": "BOL_CHARCAS", "tag": "BOL", "name": "Charcas", "subtitle": "Royal Audiencia of Charcas",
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
    {"id": "BOL_UPPER_PERU", "tag": "BOL", "name": "Upper Peru", "subtitle": "Highlands under Lima",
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
    {"id": "ALK_ALYASKA", "tag": "ALK", "fantasy": True, "name": "Alyaska", "subtitle": "Independent Russian America",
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
    {"id": "ALK_YANKEE", "tag": "ALK", "fantasy": True, "name": "Alaska", "subtitle": "Yankee Alaska",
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
    {"id": "YUG_ILLYRIA", "tag": "YUG", "name": "Illyria", "subtitle": "Illyrian Provinces, 1809",
     "description": "Napoleon took Carniola, Gorizia, Trieste, Istria, Croatia south of the Sava and Dalmatia from Austria in 1809 and ruled them from Ljubljana as the Illyrian Provinces of France. Marmont's schools in Slovene and Croatian helped wake the Illyrian movement that later dreamt of uniting the South Slavs.",
     "flag": "YUG", "overlord": "FRA", "subject_type": "puppet", "religion": "catholic",
     "kind": "recognised", "tech_tier": 2, "extra_technologies": ["napoleonic_warfare"], "capital_state": "STATE_SLOVENIA",
     "territory": {"states": ["STATE_SLOVENIA", "STATE_ISTRIA", "STATE_CROATIA", "STATE_DALMATIA"],
                   "provinces": [   # Styria's Slovene
                           "xB4D292"]},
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
    {"id": "AZB_SHIRVAN", "tag": "AZB", "name": "Shirvan", "subtitle": "Realm of the Shirvanshahs",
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
         "law_no_schools",                    # education_system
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
         "law_no_schools",                    # education_system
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
         "law_no_schools",                    # education_system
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
         "law_no_migration_controls",         # migration
         "law_local_police",                  # policing
         "law_women_own_property",            # rights_of_women
         "law_slavery_banned",                # slavery
         "law_land_based_taxation",           # taxation
         "law_protectionism",                 # trade_policy
     ]},
    {"id": "TRN_POTCHEFSTROOM", "tag": "TRN", "name": "Potchefstroom", "subtitle": "Potgieter's trekker republic, 1838",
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
    {"id": "ORA_WINBURG", "tag": "ORA", "name": "Winburg", "subtitle": "Voortrekker republic, 1837",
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
    {"id": "LAN_BONI", "tag": "LAN", "fantasy": True, "name": "Bo-Ni", "subtitle": "Lanfang's Borneo",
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
         "law_no_migration_controls",         # migration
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
    {"id": "SUD_MAHDIST", "tag": "SUD", "name": "Mahdist State", "subtitle": "Mahdiyya, 1885",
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
    {"id": "ALD_BARBARY", "tag": "ALD", "fantasy": True, "name": "Barbary", "subtitle": "Amazigh Algeria",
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
    {"id": "AFG_PERISTAN", "tag": "AFG", "fantasy": True, "name": "Peristan", "subtitle": "The Kafirs' Afghanistan",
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
    {"id": "SHS_FEDERATED", "tag": "SHS", "name": "Federated Shan States", "subtitle": "British protectorate, 1922",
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
    {"id": "MTB_MTHWAKAZI", "tag": "MTB", "name": "Mthwakazi", "subtitle": "Ndebele kingdom, 1840",
     "description": "Driven north from the highveld by the Boers, Mzilikazi's Ndebele crossed the Limpopo and founded a new kingdom around Bulawayo in 1840, its age regiments raiding the Shona for tribute and cattle. Lobengula ruled it until Rhodes's Company conquered it in 1893.",
     "kind": "unrecognised", "tech_tier": 6, "capital_province": "x24BDE2", "territory": {"states": ["STATE_ZAMBEZI"]},
     "laws": [
         "law_warrior_caste",                 # army_model
         "law_hereditary_bureaucrats",        # bureaucracy
         "law_state_religion",                # church_and_state
         "law_subjecthood",                   # citizenship
         "law_autocracy",                     # distribution_of_power
         "law_traditionalism",                # economic_system
         "law_no_schools",                    # education_system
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
    {"id": "SAK_SUMATRA", "tag": "SAK", "fantasy": True, "name": "Sumatra", "subtitle": "The island united under Siak",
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
    {"id": "KLT_KALIMANTAN", "tag": "KLT", "fantasy": True, "name": "Kalimantan", "subtitle": "The sultanates of Borneo united",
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

# All Tags nations: the All Tags tab, in the same format (no territory): placed on their releasable land from
# v3-all-tags-releasable, or on one province to colonise from when Decentralised World is loaded.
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
]
