"""Split states an entry held only part of, by rules on each province's latitude and longitude.

  split.py ID           show what entry ID's rules keep and drop (check the dropped ones)
  split.py ID --apply   rewrite its territory in nations.py: the states its rules don't name stay
                        whole, the named ones become its province list (rerunnable)

RULES records how every split entry's border was drawn (state -> which of its provinces the entry
held, with the history behind it), so a border can be redrawn or moved. A new entry: list all its
states in nations.py (the partial ones too), add its rules here, then --apply. Positions come from locate.py and are good
to about a fifth of a degree, so look at a border province's estimate before trusting it, and check
the result with map.py --entry ID. Then run render_flags.py and the generator as usual."""
import re
import sys

from common import MOD, load_regions
from locate import province_ll

RULES = {
 "BYZ_565": {
  # Spania: Asido and Cadiz, Malaca, Basti and Carthago Spartaria; Seville, Cordoba and the
  # Guadalquivir were the Visigoths' (Cordoba rebelled against them as well)
  "STATE_LOWER_ANDALUSIA": lambda la, lo: la < 36.8,
  "STATE_UPPER_ANDALUSIA": lambda la, lo: la < 37.45,
  "STATE_MURCIA": lambda la, lo: la < 38.3,
  # Septem (Ceuta), the Strait's fort
  "STATE_AL_RIF": lambda la, lo: la > 35.75 and lo > -5.5,
  # Liburnia's coast was the province of Dalmatia's
  "STATE_CROATIA": lambda la, lo: lo < 15.1,
  # Byzacena to the Chotts; Numidia to Vescera (Biskra)
  "STATE_TUNISIA": lambda la, lo: la > 33.3 or (lo > 10.9 and la > 32.5),   # and the Jeffara coast
  "STATE_CONSTANTINE": lambda la, lo: la > 34.6,
  # Tripolitania's and the Syrtic coast, the Pentapolis and Marmarica; not Fezzan, Kufra or Siwa
  "STATE_TRIPOLI": lambda la, lo: la > 31.4 or (lo > 15.6 and la > 30.7),
  "STATE_LIBYA": lambda la, lo: la > 30.5,
  "STATE_MATRUH": lambda la, lo: la > 30.4,
  # the Thebaid to Syene and Philae, with the Great Oasis; not Nubia or the Blemmyes' hills
  "STATE_UPPER_EGYPT": lambda la, lo: la > 24.0,
  "STATE_EGYPTIAN_DESERT": lambda la, lo: la > 22.6,   # the fit runs about a degree south here (Aswan 22.9)
  # Palaestina Tertia and Phoenice Libanensis to the desert's edge (Palmyra held, the steppe the
  # Ghassanids'), Mesopotamia west of the Dara-Nisibis line (Callinicum, Circesium, Resaina)
  "STATE_TRANSJORDAN": lambda la, lo: lo < 36.5,
  "STATE_SYRIA": lambda la, lo: lo < 38.6,
  "STATE_DEIR_EZ_ZOR": lambda la, lo: lo < 40.6,
  "STATE_DIYARBAKIR": lambda la, lo: lo < 41.1,
  # Theodosiopolis and Armenia Interior; Taron (Mush), Bagrevand and Vaspurakan were Persarmenia
  "STATE_ERZURUM": lambda la, lo: lo < 41.75 and not (la < 39.3 and lo > 40.9),
  # Chersonesus, the Gothic south coast and the Bosporus; the steppe was the nomads'
  "STATE_CRIMEA": lambda la, lo: la < 44.97 or lo > 35.8,
 },
 "BYZ_1180": {
  # Dalmatia from Spalato south (Zara was Venice's and Hungary's), Sirmium taken from Hungary in 1167
  "STATE_DALMATIA": lambda la, lo: la < 44.0,
  "STATE_SLAVONIA": lambda la, lo: lo > 18.7,
  # western Anatolia to Dorylaeum, Kotyaion, Sozopolis and Laodicea, and the south coast from
  # Attaleia to Side; Iconium, Philomelion and the plateau were the Sultanate of Rum's
  "STATE_KONYA": lambda la, lo: lo < 30.8 or (la < 37.2 and lo < 31.6),
  # the Black Sea coast: Heraclea, Amastris, Sinope; Gangra, Kastamon and Amisos were the Turks'
  "STATE_KASTAMONU": lambda la, lo: la > 41.7 or lo < 31.7,
  "STATE_TRABZON": lambda la, lo: la > 40.85 and lo > 37.0,
  # the theme of Cherson
  "STATE_CRIMEA": lambda la, lo: la < 44.8,
 },
 "ARM_CILICIA": {
  # the Cilician plain and the Taurus from Seleucia to Sis and the Amanus; Marash and Aintab were
  # the Seljuks' and the Ayyubids'
  "STATE_ADANA": lambda la, lo: lo < 36.9,
  "STATE_ALEPPO": lambda la, lo: la > 36.45 and lo < 36.5,   # Alexandretta and Baghras
 },
 "TSW_BOTSWANA": {
  # the Bechuanaland Protectorate's borders, kept in 1966: vanilla's Botswana state also holds the
  # Caprivi Strip (Katima Mulilo), which was South West Africa's; Chobe and Kasane are Botswana's
  "STATE_BOTSWANA": lambda la, lo: la < -18.0,
 },
 "ARM_TIGRANES": {
  # Armenia Major without Colchis' Adjaran coast, Parskahayk west of Lake Urmia (Atropatene a
  # vassal), Artsakh and Utik south of the Kura (Caucasian Albania a vassal), Sophene, Arzanene
  # and Gordyene, Commagene and Osroene, Mygdonia (Nisibis), Cilicia Pedias, Syria and Phoenicia
  # to Ptolemais; Melitene was Cappadocia's, Adiabene and Judea vassals or beyond
  "STATE_KARS": lambda la, lo: not (la > 41.4 and lo < 42.0),
  "STATE_URMIA": lambda la, lo: la > 37.5,
  "STATE_ELIZAVETPOL": lambda la, lo: la < 41.15 and not (lo > 47.2 and la > 40.4),
  "STATE_DIYARBAKIR": lambda la, lo: not (lo < 38.5 and la > 38.1),
  "STATE_DEIR_EZ_ZOR": lambda la, lo: la > 36.3,
  "STATE_MOSUL": lambda la, lo: la > 36.75 and lo < 43.8,
  "STATE_ADANA": lambda la, lo: lo > 34.4,
  "STATE_PALESTINE": lambda la, lo: la > 32.8,
 },
}


def kept(rules, reg):
    """state -> (kept provinces, dropped (province, lat, lon))"""
    out = {}
    for st, f in rules.items():
        keep, drop = [], []
        for p in reg[st]:
            la, lo = province_ll(p)
            (keep if f(la, lo) else drop).append((p, la, lo))
        out[st] = (sorted(p for p, _, _ in keep), sorted(drop, key=lambda d: -d[1]))
    return out


def wrap(items, ind):
    lines, cur = [], ind
    for it in items:
        tok = '"%s", ' % it
        if len(cur) + len(tok) > 108:
            lines.append(cur.rstrip())
            cur = ind
        cur += tok
    lines.append(cur.rstrip().rstrip(","))
    return "\n".join(lines)


def apply(rules, res, eid):
    p = MOD + "/_tools/nations.py"
    s = open(p, encoding="utf-8").read()
    i = s.index('{"id": "%s"' % eid)
    a = s.index('"territory": {"states": [', i)
    b = s.index("]}", a) + 2
    # its whole states (an earlier --apply's province list is replaced, so this can be rerun)
    whole = [st for st in re.findall(r'"(STATE_\w+)"', s[a:b]) if st not in rules]
    provs = [q for st in rules for q in res[st][0]]
    ind = " " * 9
    new = ('"territory": {"states": [\n' + wrap(whole, ind) + "],\n"
           + " " * 19 + '"provinces": [   # the held parts of '
           + ", ".join(st[6:].title().replace("_", " ") for st in rules) + " (_tools/borders/split.py)\n"
           + wrap(provs, ind) + "]}")
    open(p, "w", encoding="utf-8").write(s[:a] + new + s[b:])
    print(eid, len(whole), "whole states,", len(provs), "provinces from", len(rules), "split states")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in RULES:
        sys.exit(__doc__ + "\nentries with rules: " + ", ".join(RULES))
    rules = RULES[sys.argv[1]]
    res = kept(rules, load_regions())
    if "--apply" in sys.argv:
        apply(rules, res, sys.argv[1])
    else:
        for st, (keep, drop) in res.items():
            print("%s keeps %d of %d; drops %s" % (st, len(keep), len(keep) + len(drop),
                  " ".join("%s(%.1f,%.1f)" % d for d in drop) or "none"))
