# Carte des secteurs scolaires de Puteaux

Page publiée : `public/carte-ecoles-puteaux/` (volontairement non liée depuis le reste du site).

- `secteurs.py` : rues de chaque école maternelle et élémentaire, relevées sur
  https://www.puteaux.fr/education/vie-scolaire/secteurs-scolaires/ et rapprochées des noms de voies de la BAN.
- `build.py` : calcule `public/carte-ecoles-puteaux/secteurs-puteaux.json`
  (zone de chaque secteur = cellules de Voronoï des adresses rattachées, limitées à ~130 m autour de chaque adresse).

Pour régénérer (dans ce dossier, avec `pip install shapely`) :

```bash
curl -fsSL https://adresse.data.gouv.fr/data/ban/adresses/latest/csv/adresses-92.csv.gz | gunzip | awk -F';' 'NR==1 || $7=="92062"' > ban.csv
curl -fsSL "https://geo.api.gouv.fr/communes/92062?format=geojson&geometry=contour" > contour.geojson
curl -fsSL "https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-annuaire-education/exports/geojson?where=code_commune%3D%2292062%22" > annuaire.geojson
python3 build.py && mv secteurs-puteaux.json ../../public/carte-ecoles-puteaux/
```
