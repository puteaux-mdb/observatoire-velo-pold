"""Construit les données de la carte des secteurs scolaires de Puteaux.
Entrées : ban.csv (BAN, commune 92062), contour.geojson, annuaire.geojson, secteurs.py
Sortie  : secteurs-puteaux.json (zones, écoles, adresses)"""
import csv, json, re, sys
from collections import defaultdict
from shapely.geometry import shape, Point, MultiPoint, mapping
from shapely.ops import voronoi_diagram, unary_union
from shapely import set_precision
from shapely.affinity import scale
import secteurs as S

COLORS = ["#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4", "#16a5a5", "#f032e6",
          "#9a6324", "#808000", "#000075", "#e6a800", "#800000"]

ban = list(csv.DictReader(open("ban.csv"), delimiter=";"))
contour = shape(json.load(open("contour.geojson"))["geometry"])
annuaire = {f["properties"]["nom_etablissement"]: f["geometry"]["coordinates"]
            for f in json.load(open("annuaire.geojson"))["features"] if f["geometry"]}
voies_ban = {a["nom_voie"] for a in ban}


def num(a):
    return int(a["numero"]) if a["numero"].isdigit() else None


def matches(rule, n, dion):
    if rule == "*":
        return True
    if n is None:
        return False
    for tok in rule.split():
        if tok.startswith("="):
            if n == int(tok[1:]): return True
        elif tok.startswith("o<="):
            if n % 2 == 1 and n <= int(tok[3:]): return True
        elif tok.startswith("e<="):
            if n % 2 == 0 and n <= int(tok[3:]): return True
        else:
            m = re.fullmatch(r"(\d+)(?:-(\d+)|(\+))", tok)
            if not m: sys.exit(f"règle illisible : {tok}")
            lo = int(m.group(1)); hi = int(m.group(2)) if m.group(2) else 10**6
            if lo <= n <= hi and (dion or n % 2 == lo % 2): return True
    return False


# Cellules de Voronoï de toutes les adresses (y compris hors secteur), découpées par le contour
pts = {}
for a in ban:
    key = (round(float(a["lon"]), 6), round(float(a["lat"]), 6))
    pts.setdefault(key, []).append(a)
vor = voronoi_diagram(MultiPoint([Point(k) for k in pts]), envelope=contour.buffer(0.01))
cell_of = {}
from shapely import STRtree
keys = list(pts)
tree = STRtree([Point(k) for k in keys])
for poly in vor.geoms:
    for i in tree.query(poly, predicate="contains"):
        # cellule limitée à ~130 m autour de l'adresse (évite les zones gonflées sur la Seine ou les parcs)
        # ellipse d'environ 130 m (0.0012° en latitude, x1.5 en longitude)
        cell_of[keys[i]] = poly.intersection(contour).intersection(scale(Point(keys[i]).buffer(0.0012), xfact=1.5, yfact=1.0))

out = {"source": "https://www.puteaux.fr/education/vie-scolaire/secteurs-scolaires/",
       "releve": "2026-12-20", "niveaux": {}, "adresses": []}
addr_index = {}
for i, a in enumerate(ban):
    addr_index[a["id"]] = {"v": a["nom_voie"], "n": a["numero"] + (a["rep"] or ""), "x": round(float(a["lon"]), 6),
                           "y": round(float(a["lat"]), 6), "m": [], "e": []}

for niv, code, lst in [("maternelles", "m", S.MATERNELLES), ("elementaires", "e", S.ELEMENTAIRES)]:
    ecoles = []
    for idx, (nom, tel, nom_annuaire, regles) in enumerate(lst):
        cells, count = [], 0
        for alias, rule in regles.items():
            for voie in S.V[alias]:
                if voie not in voies_ban: sys.exit(f"voie absente de la BAN : {voie}")
                hit = 0
                for a in ban:
                    if a["nom_voie"] == voie and matches(rule, num(a), voie == "Quai de Dion Bouton"):
                        key = (round(float(a["lon"]), 6), round(float(a["lat"]), 6))
                        cells.append(cell_of[key]); hit += 1
                        addr_index[a["id"]][code].append(idx)
                if hit == 0: print(f"  ! {niv} {nom} : aucune adresse pour {voie} ({rule})")
                count += hit
        zone = unary_union(cells).buffer(0.00003).buffer(-0.00003).simplify(0.00002)
        zone = set_precision(zone, 0.000001)
        x, y = annuaire[nom_annuaire]
        ecoles.append({"nom": nom, "tel": tel, "couleur": COLORS[idx % len(COLORS)], "adresses": count,
                       "position": [round(y, 6), round(x, 6)], "adresse_ecole": None,
                       "zone": mapping(zone)})
        print(f"{niv:13} {nom:22} {count:4} adresses")
    out["niveaux"][niv] = ecoles

# Adresse postale des écoles (annuaire)
props = {f["properties"]["nom_etablissement"]: f["properties"] for f in json.load(open("annuaire.geojson"))["features"]}
for niv, lst in [("maternelles", S.MATERNELLES), ("elementaires", S.ELEMENTAIRES)]:
    for e, (_, _, na, _) in zip(out["niveaux"][niv], lst):
        e["adresse_ecole"] = props[na]["adresse_1"]

out["adresses"] = sorted(addr_index.values(), key=lambda a: (a["v"], int(re.match(r"\d*", a["n"]).group() or 0), a["n"]))
out["non_trouvees"] = S.NON_TROUVEES
hors = sorted({a["v"] for a in out["adresses"] if not a["m"] and not a["e"]})
print("voies sans aucun secteur :", hors)
json.dump(out, open("secteurs-puteaux.json", "w"), ensure_ascii=False, separators=(",", ":"))
