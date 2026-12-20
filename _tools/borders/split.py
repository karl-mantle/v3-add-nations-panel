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

def dutch_cape(la, lo):
    """The VOC Cape's 1795-1798 border (SAF_DUTCH)."""
    if lo < 19.5:
        return la < -30.0      # Namaqualand to the Kamiesberg, short of the Buffels River
    if lo < 23.0:
        return la < -31.3      # the Hantam and Roggeveld
    if lo < 25.5:
        return la < -31.0      # the Nieuwveld and Sneeuberg, to Plettenberg's beacon
    if la > -32.0:
        return False           # the Tarka and Stormberg were beyond
    # west of the Great Fish River: Cradock (-32.2, 25.6), Fort Brown (-33.1, 26.6), its mouth (-33.49, 27.13)
    if la > -33.1:
        river = 25.6 + (-32.2 - la) / 0.9 * 1.0
    else:
        river = 26.6 + (-33.1 - la) / 0.39 * 0.53
    return lo < river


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


 "RUS_USSR": {
  # the 1940 and 1944 borders with Finland: the Karelian Isthmus with Vyborg and Ladoga Karelia
  # (Lappeenranta, Imatra and Parikkala stayed Finnish), and part of Salla; Petsamo is in Kola
  "STATE_WEST_KARELIA": lambda la, lo: (lo > 28.2 and la < 61.0) or (la >= 61.0 and lo > 29.7),
  "STATE_OULU": lambda la, lo: 66.3 < la < 67.3 and lo > 29.6,
  # the Curzon line: Bialystok (in Mazovia) and Sokolka went to Poland, Grodno and Brest did not
  "STATE_BREST": lambda la, lo: not (52.8 < la < 53.4 and lo < 23.9),
  # Lithuania with the Suwalki Governorate's north (Marijampole); Suwalki, Sejny and Augustow to Poland
  "STATE_LITHUANIA": lambda la, lo: la > 54.3,
  # Konigsberg's north of East Prussia; Braniewo and Masuria to Poland
  "STATE_EAST_PRUSSIA": lambda la, lo: la > 54.3,
  # northern Bukovina with Hertsa; Suceava and Radauti stayed Romanian
  "STATE_BUKOVINA": lambda la, lo: la > 47.85,
  # Carpathian Ruthenia without Sighet, Romania's
  "STATE_RUTHENIA": lambda la, lo: la > 48.15 or lo > 24.0,
 },
 "CHI_PRC": {
  # without Macau and Hainan (taken in April 1950), nor Hong Kong
  "STATE_GUANGDONG": lambda la, lo: la > 20.3 and not (la < 22.4 and lo > 113.4),
  "STATE_SHAOZHOU": lambda la, lo: not (la < 22.6 and lo > 113.9),
 },
 "BUL_1230": {
  # Adrianople and Didymoteicho, not Constantinople's hinterland
  "STATE_EASTERN_THRACE": lambda la, lo: lo < 27.0,
  # Macedonia without Thessalonica and Chalcidice, Manuel Komnenos's vassal state
  "STATE_MACEDONIA": lambda la, lo: lo < 22.75,
  # Albania to Durazzo; Scutari was Serbian Zeta's
  "STATE_ALBANIA": lambda la, lo: la < 41.9,
 },
 "SRK_MATARAM": {
  # the Sundanese highlands and Cirebon, not Banten or Batavia
  "STATE_WEST_JAVA": lambda la, lo: lo > 107.3,
 },
 "AFS_ORANGE": {
  # between the Orange and the Vaal, with the Conquered Territory (Vrystaat's Basotho provinces,
  # 1866); from the Northern Cape only Boshof, Jacobsdal-Koffiefontein and Luckhoff, not Kimberley's
  # Griqualand West (British from 1871) or anything north of the Vaal or south of the Orange
  "STATE_NORTHERN_CAPE": lambda la, lo: -30.0 < la < -28.0 and lo > 24.6 and not (-28.95 < la < -28.4),
 },
 "SAF_DUTCH": {
  # the VOC's Cape at its widest (1795, kept by the Batavian Republic): north to the 1798 line from
  # the Buffels River through the Kamiesberg, Hantam, Roggeveld and Nieuwveld to Plettenberg's beacon
  # on the Zeekoe, east to the Great Fish River (Graaff-Reinet's Camdeboo and the Zuurveld); not the
  # Bushmanland and Upper Karoo to the Orange, the Stormberg, or the Xhosa land beyond the Fish
  "STATE_CAPE_COLONY": lambda la, lo: dutch_cape(la, lo),
  "STATE_EASTERN_CAPE": lambda la, lo: dutch_cape(la, lo),
  "STATE_NORTHERN_CAPE": lambda la, lo: dutch_cape(la, lo),
 },
 "GEO_KARTLI": {
  # Kartli and Kakheti, east of the Likhi range; Imereti, Mingrelia, Guria and Abkhazia were apart
  "STATE_GREATER_CAUCASUS": lambda la, lo: lo > 43.6,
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
 "GER_WEST": {
  # North Schleswig voted for Denmark in 1920; Flensburg stayed German
  "STATE_SCHLESWIG_HOLSTEIN": lambda la, lo: la < 54.9,
  # Wernigerode, Blankenburg and Halberstadt were in the East
  "STATE_BRUNSWICK": lambda la, lo: lo < 10.6,
  # Eupen and Malmedy were Belgium's from 1920
  "STATE_NORTH_RHINE": lambda la, lo: not (lo < 6.1 and la < 50.7),
 },
 "GER_REUNIFIED": {
  "STATE_SCHLESWIG_HOLSTEIN": lambda la, lo: la < 54.9,
  "STATE_NORTH_RHINE": lambda la, lo: not (lo < 6.1 and la < 50.7),
  # the Oder-Neisse line: Neumark, Sternberg and east Lusatia went to Poland
  "STATE_BRANDENBURG": lambda la, lo: lo < 14.7,
  # Western Pomerania (Rugen, Stralsund, Anklam, Pasewalk, Schwedt); Stettin and Swinemunde Polish
  "STATE_POMERANIA": lambda la, lo: lo < 14.4,
  # Silesia west of the Neisse: Hoyerswerda and Gorlitz
  "STATE_LOWER_SILESIA": lambda la, lo: lo < 15.1,
 },
 "POL_PRL": {
  # the south of East Prussia (Warmia, Masuria, Elbing); the north with Konigsberg Soviet, Memel Lithuanian
  "STATE_EAST_PRUSSIA": lambda la, lo: la < 54.3,
  # east of the Oder and Neisse, with Stettin and Swinemunde
  "STATE_POMERANIA": lambda la, lo: lo >= 14.4,
  "STATE_BRANDENBURG": lambda la, lo: lo >= 14.7,
  "STATE_LOWER_SILESIA": lambda la, lo: lo >= 15.1,
 },
 "POL_1922": {
  # Germany kept the western strip (Deutsch Krone, Flatow, Schneidemuhl, Meseritz)
  "STATE_POSEN": lambda la, lo: lo > 16.0 and not (la > 53.2 and lo < 17.2),
  # the Corridor without the Free City of Danzig (Danzig, Zoppot, the Vistula delta)
  "STATE_WEST_PRUSSIA": lambda la, lo: not (la > 54.25 and lo > 18.6),
  # East Upper Silesia after the 1921 plebiscite: Katowice, Konigshutte, Pless, Rybnik
  "STATE_UPPER_SILESIA": lambda la, lo: lo > 18.5,
  # the Riga line west of Minsk: Nesvizh, Stolbtsy, Baranovichi's lands, Polesie to Davyd-Haradok
  "STATE_MINSK": lambda la, lo: lo < 27.35 or (la < 51.8 and lo < 27.6),
  # Dzisna, Hlybokaye, Dokshytsy, Vileyka
  "STATE_VITEBSK": lambda la, lo: lo < 28.0 or (la > 55.5 and lo < 28.25),
  # Braslaw
  "STATE_RIGA": lambda la, lo: la < 56.0 and lo < 27.0,
 },
 "PLC_1619": {
  # Warmia and Elbing (Royal Prussia); Ducal Prussia was a fief
  "STATE_EAST_PRUSSIA": lambda la, lo: 53.7 < la < 54.25 and lo < 20.7,
  # Deulino: Smolensk, Roslavl, Dorogobuzh; Vyazma Russian
  "STATE_SMOLENSK": lambda la, lo: lo < 33.8,
  # Deulino: Velizh's and Bely's lands; Velikiye Luki, Toropets and Pskov Russian
  "STATE_PSKOV": lambda la, lo: la < 56.1,
  # Deulino: Pochep and Trubchevsk; Bryansk Russian
  "STATE_ORYOL": lambda la, lo: lo < 33.6 or (la < 52.7 and lo < 34.1),
  # the Kiev voivodeship's left bank to Poltava and Lubny; Sumy and Kharkiv were Muscovy's
  "STATE_KHARKOV": lambda la, lo: la < 50.85 and lo < 34.6,
  # Dorpat and Fellin; Pernau was Swedish from 1617
  "STATE_TARTU": lambda la, lo: lo > 25.0,
 },
 "GUY_ESEQUIBA": {
  # west of the Essequibo, Venezuela's claim: the Essequibo coast, the Cuyuni and Mazaruni, Rupununi
  "STATE_GUAYANA": lambda la, lo: lo < -58.5,
 },
 "MCD_MACEDON": {
  # Thessaly without Epirus (Ioannina, Arta) and Acarnania
  "STATE_THESSALIA": lambda la, lo: lo > 21.4,
  # to the Nestos (the Strymon, Philippi), and Thrace east of it to the Hebrus; not Thasos
  "STATE_WESTERN_THRACE": lambda la, lo: la > 40.8,
  # Thrace south of the Haemus, Philippopolis; not the Black Sea coast (Apollonia)
  "STATE_NORTHERN_THRACE": lambda la, lo: la < 42.7 and lo < 27.3,
  # Lynkestis (Bitola), Upper Macedonian; Paeonia (Skopje) and Ohrid's Illyrians were outside
  "STATE_SKOPIA": lambda la, lo: la < 41.2 and lo > 21.2,
 },
 "MOV_GREAT_MORAVIA": {
  # the Nitra principality: western and central Slovakia; the east was beyond it
  "STATE_SLOVAKIA": lambda la, lo: lo < 19.3,
 },
 "NOL_REPUBLIC": {
  # south of the Forth and Clyde: Lothian with Edinburgh, the Borders, Strathclyde, Ayrshire and
  # Galloway; Stirling, Fife and the north were Alba's
  "STATE_LOWLANDS": lambda la, lo: la < 56.0,
 },
 "PRO_COUNTY": {
  # west of the Var; Nice (and Barcelonnette, in the hills) went to Savoy in 1388
  "STATE_PROVENCE": lambda la, lo: lo < 7.2 and not (la > 44.1 and lo > 6.5),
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
