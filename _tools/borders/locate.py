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
 # Finland, the Baltic and Poland
 "WEST_KARELIA": {"city": (60.71, 28.75), "port": (60.57, 27.20), "farm": (61.70, 30.69), "mine": (61.57, 31.48), "wood": (61.06, 28.19)},
 "OULU": {"city": (65.01, 25.47), "port": (64.68, 24.48), "farm": (65.96, 29.19), "mine": (66.50, 25.73), "wood": (64.23, 27.73)},
 "KUOPIO": {"city": (61.69, 27.27), "farm": (61.87, 28.88), "mine": (63.56, 27.19), "wood": (62.89, 27.68)},
 "UUSIMAA": {"city": (60.17, 24.94), "port": (60.45, 22.27), "farm": (61.48, 21.80), "mine": (61.50, 23.76), "wood": (61.00, 24.46)},
 "EAST_KARELIA": {"city": (61.79, 34.36), "port": (64.52, 34.77), "farm": (64.95, 34.58), "mine": (62.20, 34.27), "wood": (62.85, 34.83)},
 "INGRIA": {"city": (59.94, 30.31), "port": (59.99, 29.77), "farm": (59.37, 28.61), "mine": (59.94, 31.03), "wood": (58.74, 29.85)},
 "BREST": {"city": (53.68, 23.83), "farm": (52.10, 23.69), "mine": (52.11, 26.10), "wood": (54.42, 25.94)},
 "MAZOVIA": {"city": (52.55, 19.70), "farm": (53.18, 22.06), "mine": (53.11, 20.38), "wood": (53.13, 23.16)},
 "LITHUANIA": {"city": (54.90, 23.90), "port": (55.92, 21.07), "farm": (55.93, 23.31), "mine": (55.25, 24.76), "wood": (54.65, 23.03)},
 "VILNIUS": {"city": (54.69, 25.28), "farm": (54.02, 23.97), "wood": (55.13, 26.16)},
 "MINSK": {"city": (53.90, 27.56), "farm": (53.02, 27.55), "mine": (53.68, 27.13), "wood": (54.23, 28.50)},
 "EAST_PRUSSIA": {"city": (54.71, 20.51), "port": (55.70, 21.14), "farm": (54.63, 21.81), "mine": (54.59, 22.20), "wood": (53.78, 20.49)},
 "WEST_PRUSSIA": {"city": (54.35, 18.65), "port": (54.72, 18.41), "farm": (53.01, 18.60), "mine": (53.70, 17.56), "wood": (53.26, 19.40)},
 "EAST_GALICIA": {"city": (49.84, 24.03), "farm": (48.92, 24.71), "mine": (48.53, 25.04), "wood": (49.26, 23.85)},
 "WEST_GALICIA": {"city": (50.06, 19.94), "farm": (50.04, 22.00), "mine": (50.02, 22.68), "wood": (50.01, 20.99)},
 "VOLHYNIA": {"city": (50.75, 25.34), "farm": (51.21, 24.71), "mine": (51.34, 26.60), "wood": (50.62, 26.25)},
 "BUKOVINA": {"city": (48.29, 25.94), "farm": (47.85, 25.92), "mine": (47.53, 25.55), "wood": (47.65, 26.26)},
 "RUTHENIA": {"city": (48.62, 22.29), "farm": (48.44, 22.72), "mine": (47.96, 23.87), "wood": (48.17, 23.29)},
 "MOLDAVIA": {"city": (47.16, 27.59), "farm": (45.70, 27.18), "mine": (46.57, 26.91), "wood": (45.44, 28.05)},
 "BESSARABIA": {"city": (47.01, 28.86), "port": (46.20, 30.35), "farm": (45.35, 28.84), "mine": (47.76, 27.93)},
 "SLOVAKIA": {"city": (48.15, 17.11), "farm": (48.72, 21.26), "mine": (48.74, 19.15), "wood": (49.22, 18.74)},
 "NORTHERN_TRANSYLVANIA": {"city": (46.77, 23.59), "farm": (46.54, 24.56), "mine": (45.86, 25.79), "wood": (47.66, 23.58)},
 # Austria and the Pannonian plain
 "AUSTRIA": {"city": (48.21, 16.37), "farm": (48.31, 14.29), "mine": (48.51, 14.50), "wood": (48.20, 15.63)},
 "TYROL": {"city": (47.27, 11.40), "farm": (47.81, 13.04), "mine": (46.83, 12.77), "wood": (47.24, 9.60)},
 "STYRIA": {"city": (47.07, 15.44), "farm": (46.62, 14.31), "mine": (47.57, 14.24), "wood": (47.28, 15.97)},
 "SLOVENIA": {"city": (46.06, 14.51), "farm": (46.55, 15.65), "mine": (46.42, 15.87), "wood": (45.80, 15.17)},
 "SOUTH_TYROL": {"city": (46.07, 11.12), "farm": (45.89, 11.04), "mine": (46.67, 11.16), "wood": (46.50, 11.35)},
 "TRANSDANUBIA": {"city": (47.19, 18.41), "farm": (46.77, 17.25), "mine": (46.07, 18.23), "wood": (47.23, 16.62)},
 "BANAT": {"city": (45.75, 21.23), "farm": (45.96, 21.20), "mine": (45.42, 22.22), "wood": (45.85, 22.18)},
 "DELVIDEK": {"city": (45.27, 19.83), "farm": (45.38, 20.39), "mine": (44.87, 20.64), "wood": (46.10, 19.67)},
 "SLAVONIA": {"city": (45.16, 18.02), "farm": (45.55, 18.69), "mine": (45.90, 16.84), "wood": (45.26, 17.38)},
 # the Caucasus
 "GREATER_CAUCASUS": {"city": (41.72, 44.79), "port": (42.15, 41.67), "farm": (43.00, 41.02), "mine": (41.45, 44.54), "wood": (41.92, 45.47)},
 "ARMENIA": {"city": (40.18, 44.51), "farm": (40.79, 43.85), "mine": (40.36, 45.13), "wood": (39.21, 45.41)},
 "AZERBAIJAN": {"city": (40.59, 49.67), "farm": (40.63, 48.64), "mine": (40.41, 49.87), "wood": (41.36, 48.51)},
 "NORTH_CAUCASUS": {"city": (43.32, 45.69), "farm": (43.49, 43.62), "mine": (43.02, 44.68), "wood": (44.22, 42.06)},
 "KUBAN": {"city": (45.04, 38.98), "port": (44.72, 37.77), "farm": (43.60, 39.73), "mine": (44.61, 40.10), "wood": (45.00, 41.12)},
 "DAGESTAN": {"city": (42.98, 47.50), "farm": (42.82, 47.12), "mine": (42.06, 48.29), "wood": (43.85, 46.71)},
 # the Far East, south China and Java
 "HOKKAIDO": {"city": (43.17, 141.32), "port": (41.77, 140.73), "farm": (43.77, 142.37), "mine": (43.20, 141.76), "wood": (42.98, 144.38)},
 "SAKHALIN": {"port": (46.64, 142.78), "farm": (53.57, 142.95)},
 "KAMCHATKA": {"city": (53.02, 158.65), "port": (56.22, 162.48), "mine": (64.73, 177.50)},
 "GUANGDONG": {"city": (23.13, 113.26), "port": (22.20, 113.54), "farm": (21.66, 110.93), "mine": (18.25, 109.51), "wood": (20.04, 110.20)},
 "SHAOZHOU": {"city": (24.81, 113.60), "port": (22.30, 114.17), "farm": (24.29, 116.12), "mine": (23.74, 114.70), "wood": (23.55, 116.37)},
 "GUANGXI": {"city": (22.82, 108.32), "farm": (25.27, 110.29), "mine": (25.77, 113.01), "wood": (24.70, 108.06)},
 "FUJIAN": {"city": (25.08, 117.02), "port": (24.87, 118.68), "farm": (26.26, 117.64), "mine": (26.64, 118.18), "wood": (24.48, 118.09)},
 "WEST_JAVA": {"city": (-6.21, 106.85), "port": (-6.71, 108.56), "farm": (-6.91, 107.61), "mine": (-6.12, 106.15), "wood": (-7.37, 108.54)},
 "CENTRAL_JAVA": {"city": (-7.80, 110.37), "port": (-6.97, 110.42), "farm": (-6.89, 109.68), "mine": (-7.73, 109.01), "wood": (-7.57, 110.82)},
 "EAST_JAVA": {"city": (-7.98, 112.63), "port": (-7.25, 112.75), "farm": (-7.75, 113.22), "mine": (-7.63, 111.52), "wood": (-8.20, 111.09)},
 # Germany, Poland, the Baltic and western Russia (for West and reunified Germany, the two Polands, the Commonwealth)
 "NORTH_RHINE": {"city": (50.94, 6.96), "farm": (50.74, 7.10), "mine": (50.78, 6.08), "wood": (50.63, 6.03)},
 "RUHR": {"city": (51.23, 6.78), "farm": (50.66, 7.82), "mine": (51.26, 7.15), "wood": (50.87, 8.02)},
 "RHINELAND": {"city": (49.24, 6.99), "farm": (49.49, 8.47), "mine": (49.44, 7.77), "wood": (49.75, 6.64)},
 "WESTPHALIA": {"city": (51.51, 7.47), "farm": (51.96, 7.63), "mine": (51.72, 8.75), "wood": (51.46, 7.01)},
 "HANNOVER": {"city": (52.37, 9.73), "port": (53.37, 7.21), "farm": (52.28, 8.05), "mine": (52.02, 8.53), "wood": (52.29, 8.92)},
 "BADEN": {"city": (49.01, 8.40), "farm": (47.99, 7.85), "mine": (47.66, 9.18), "wood": (49.40, 8.69)},
 "SCHLESWIG_HOLSTEIN": {"city": (54.32, 10.14), "port": (53.87, 10.69), "farm": (54.79, 9.44), "mine": (54.79, 8.83), "wood": (53.92, 9.52)},
 "HESSE": {"city": (50.11, 8.68), "farm": (50.00, 8.27), "mine": (50.58, 8.68), "wood": (50.55, 9.68)},
 "JUTLAND": {"city": (57.05, 9.92), "port": (56.16, 10.20), "farm": (55.49, 9.47), "mine": (57.46, 9.98), "wood": (56.14, 8.97)},
 "ELBE": {"city": (53.55, 9.99), "port": (53.54, 8.58), "farm": (53.08, 8.80), "mine": (53.75, 9.65), "wood": (52.86, 9.59)},
 "WURTTEMBERG": {"city": (48.78, 9.18), "farm": (48.40, 9.99), "mine": (47.55, 9.69), "wood": (49.14, 9.22)},
 "BRUNSWICK": {"city": (52.27, 10.52), "farm": (51.84, 10.79), "mine": (52.15, 9.95), "wood": (52.42, 10.79)},
 "FRANCONIA": {"city": (49.45, 11.08), "farm": (50.26, 10.96), "mine": (49.95, 11.58), "wood": (49.79, 9.95)},
 "ANHALT": {"city": (52.13, 11.63), "farm": (51.84, 12.24), "mine": (51.48, 11.97), "wood": (52.61, 11.86)},
 "BAVARIA": {"city": (48.14, 11.58), "farm": (49.01, 12.10), "mine": (47.86, 12.12), "wood": (48.37, 10.90)},
 "MECKLENBURG": {"city": (53.63, 11.41), "port": (54.09, 12.10), "farm": (53.56, 13.26), "mine": (53.36, 13.06), "wood": (53.79, 12.17)},
 "SAXONY": {"city": (51.05, 13.74), "farm": (50.98, 11.03), "mine": (51.34, 12.37), "wood": (50.88, 12.08)},
 "BRANDENBURG": {"city": (52.52, 13.40), "farm": (52.39, 13.06), "mine": (51.76, 14.33), "wood": (53.34, 15.05)},
 "POMERANIA": {"city": (53.43, 14.55), "port": (54.09, 13.38), "farm": (54.19, 16.17), "mine": (53.06, 14.28), "wood": (53.71, 15.68)},
 "LOWER_SILESIA": {"city": (51.11, 17.03), "farm": (51.21, 16.16), "mine": (51.15, 14.99), "wood": (51.66, 16.08)},
 "POSEN": {"city": (52.41, 16.93), "farm": (53.12, 18.00), "mine": (51.84, 16.57), "wood": (52.32, 16.12)},
 "UPPER_SILESIA": {"city": (50.67, 17.93), "farm": (50.09, 18.22), "mine": (50.30, 18.95), "wood": (50.10, 18.55)},
 "GREATER_POLAND": {"city": (52.23, 21.01), "farm": (51.40, 21.15), "mine": (51.76, 19.46), "wood": (50.81, 19.12)},
 "LESSER_POLAND": {"city": (51.25, 22.57), "farm": (51.14, 23.47), "mine": (52.17, 22.29), "wood": (52.03, 23.13)},
 "COURLAND": {"city": (56.65, 23.72), "port": (56.51, 21.01), "farm": (56.61, 25.08), "mine": (56.97, 23.15), "wood": (56.97, 21.97)},
 "RIGA": {"city": (56.95, 24.11), "port": (56.95, 23.61), "farm": (57.31, 25.27), "mine": (57.54, 25.43), "wood": (55.87, 26.54)},
 "KIEV": {"city": (50.45, 30.52), "farm": (50.25, 28.66), "mine": (48.75, 30.22), "wood": (49.23, 28.47)},
 "VITEBSK": {"city": (55.19, 30.20), "farm": (55.49, 28.79), "mine": (55.46, 29.99), "wood": (54.88, 28.70)},
 "PSKOV": {"city": (57.82, 28.33), "farm": (56.50, 31.64), "mine": (57.34, 28.35), "wood": (56.34, 30.54)},
 "MOGILEV": {"city": (53.90, 30.33), "farm": (54.51, 30.41), "mine": (52.44, 30.98), "wood": (53.09, 30.05)},
 "CHERNIHIV": {"city": (51.49, 31.29), "farm": (51.24, 33.20), "mine": (52.54, 31.93), "wood": (51.05, 31.89)},
 "SMOLENSK": {"city": (54.78, 32.05), "farm": (53.95, 32.86), "mine": (54.91, 33.30), "wood": (55.21, 34.29)},
 "BOHEMIA": {"city": (50.08, 14.42), "farm": (50.21, 15.83), "mine": (48.97, 14.47), "wood": (49.75, 13.38)},
 "MORAVIA": {"city": (49.20, 16.61), "farm": (48.76, 16.88), "mine": (49.59, 17.25), "wood": (49.40, 15.59)},
 "ALSACE_LORRAINE": {"city": (48.57, 7.75), "farm": (49.12, 6.18), "mine": (47.75, 7.34), "wood": (48.82, 7.79)},
 "ZEALAND": {"city": (55.68, 12.57), "port": (55.68, 11.09), "farm": (55.23, 11.76), "mine": (55.10, 14.70), "wood": (55.40, 10.39)},
 "TALINN": {"city": (59.44, 24.75), "port": (59.35, 24.05), "farm": (59.38, 28.19), "mine": (58.89, 25.56), "wood": (58.94, 23.54)},
 "TARTU": {"city": (58.38, 26.72), "port": (58.39, 24.50), "farm": (58.36, 25.59), "wood": (57.83, 27.02)},
 "CHERSON": {"city": (46.64, 32.62), "port": (46.48, 30.72), "farm": (46.98, 32.00), "mine": (47.91, 33.39), "wood": (48.46, 35.05)},
 "KHARKOV": {"city": (49.99, 36.23), "farm": (50.91, 34.80), "mine": (49.59, 34.55), "wood": (49.07, 33.42)},
 # the Guianas and their neighbours (for Guayana Esequiba)
 "GUAYANA": {"city": (5.85, -55.20), "port": (6.80, -58.16), "farm": (6.00, -58.30), "wood": (4.94, -52.33)},
 "BOLIVAR": {"city": (8.12, -63.55), "port": (10.67, -63.25), "farm": (9.75, -63.18), "mine": (8.89, -64.25), "wood": (8.35, -62.65)},
 "AMAZONAS": {"city": (-3.12, -60.02), "wood": (2.82, -60.67)},
 "PARA": {"city": (-1.46, -48.50), "port": (0.03, -51.07), "wood": (-2.44, -54.71)},
 # northern Britain (for Northumbria)
 "HIGHLANDS": {"city": (57.48, -4.22), "port": (58.98, -2.96), "farm": (56.82, -5.11), "wood": (57.19, -3.83)},
 "LOWLANDS": {"city": (55.95, -3.19), "port": (57.15, -2.09), "farm": (55.86, -4.25), "mine": (55.07, -3.61), "wood": (56.46, -2.97)},
 "LANCASHIRE": {"city": (53.48, -2.24), "port": (53.41, -2.98), "farm": (54.89, -2.93), "mine": (53.75, -2.48), "wood": (54.11, -3.23)},
 "YORKSHIRE": {"city": (53.96, -1.08), "port": (54.97, -1.61), "farm": (54.57, -1.23), "mine": (53.80, -1.55), "wood": (53.74, -0.33)},
 "MIDLANDS": {"city": (52.49, -1.89), "port": (53.57, -0.08), "farm": (52.64, -1.13), "mine": (52.95, -1.15), "wood": (52.57, -0.24)},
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
