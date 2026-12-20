# Secteurs scolaires de Puteaux, d'après https://www.puteaux.fr/education/vie-scolaire/secteurs-scolaires/
# (relevé du 20/12/2026). Chaque voie est le nom exact de la Base Adresse Nationale.
# Règles : "*" toute la voie ; "a-b" de a à b, du côté (pair/impair) de a ; "a+" de a à la fin, côté de a ;
# "o<=n" impairs jusqu'à n ; "e<=n" pairs jusqu'à n ; "=n" numéro précis.
# Sur le quai de Dion Bouton (un seul côté bâti), les plages comptent tous les numéros.

V = {  # alias courts -> voies BAN
 "BasRogers": ["Rue des Bas Rogers"], "Palissy": ["Rue Bernard Palissy"], "Chenu": ["Rue Charles Chenu"],
 "Gutenberg": ["Avenue Gutenberg"], "Pasteur": ["Rue Pasteur"], "Tilleuls": ["Avenue des Tilleuls"],
 "Cartault": ["Rue Cartault"], "Puits": ["Rue du Puits"], "Rep": ["Rue de la République"],
 "Aignan": ["Rue André Aignan"], "Lorilleux": ["Rue Charles Lorilleux"], "Sellier": ["Allée Henri Sellier"],
 "Loges": ["Sente des Loges"], "Pelloutier": ["Rue Fernand Pelloutier"], "Wallace": ["Boulevard Richard Wallace"],
 "Hugo": ["Rue Victor Hugo"], "Hanet": ["Passage Hanet"], "Gaulle": ["Avenue du Général de Gaulle"],
 "Rouget": ["Rue Rouget de Lisle"], "Bicent": ["Rue du Bicentenaire"], "PaulBert": ["Rue Paul Bert"],
 "Anatole": ["Rue Anatole France"], "Delariviere": ["Rue Delariviere Lefoullon"], "Jacotot": ["Rue Marius Jacotot"],
 "Oasis": ["Rue de l'Oasis"], "Fillol": ["Rue Roque de Fillol"], "Rousselle": ["Rue Rousselle"],
 "Vaillant": ["Rue Edouard Vaillant"], "Sculpteurs": ["Voie des Sculpteurs"], "CoursLeclerc": ["Cours du Marechal Leclerc"],
 "GalLeclerc": ["Rue du Général Leclerc"], "Pouey": ["Rue Louis Pouey"],
 "Boieldieu": ["Quartier Boieldieu", "Jardins Boieldieu", "Terrasse Boieldieu"],
 "Monge": ["Rue Monge"], "Carnot": ["Rue Sadi Carnot"], "Gambetta": ["Rue Gambetta"], "Montaigne": ["Rue Montaigne"],
 "Brazza": ["Rue de Brazza"], "Guibert": ["Rue de l’Abbe Maurice Guibert"], "Dion": ["Quai de Dion Bouton"],
 "Jaures": ["Rue Jean Jaurès"], "Blum": ["Square Léon Blum"], "Pavillons": ["Rue des Pavillons"],
 "Bouvets": ["Boulevard des Bouvets"], "Carpeaux": ["Rue Carpeaux", "Place Carpeaux"], "Quinet": ["Rue Edgar Quinet"],
 "Pyat": ["Rue Félix Pyat"], "Fontaines": ["Rue des Fontaines"], "Hoche": ["Rue Hoche"], "Verne": ["Rue Jules Verne"],
 "Berthelot": ["Rue Marcellin Berthelot"], "Nelaton": ["Rue Nélaton"], "Rosiers": ["Rue des Rosiers"],
 "Valmy": ["Rue de Valmy", "Cours Valmy", "jardin de valmy"], "CarreVert": ["Residence du Carre Vert"],
 "ResFontaines": ["Résidence des Fontaines"], "ResRosiers": ["Résidence des Rosiers"], "Moissan": ["Résidence Moissan"],
 "Parmentier": ["Rue Parmentier"], "Agathe": ["Rue Agathe"], "Pitois": ["Rue Pitois"], "Blanche": ["Rue Auguste Blanche"],
 "Blanchisseurs": ["Rue des Blanchisseurs"], "Gerhard": ["Rue Gérhard"], "8mai": ["Rue du 8 Mai 1945", "Place du 8 Mai 1945"],
 "Voltaire": ["Rue Voltaire"], "Eichenberger": ["Rue Eugène Eichenberger"], "ALeclerc": ["Rue André Leclerc"],
 "Malon": ["Rue Benoît Malon"], "Bourgeoise": ["Rue Bourgeoise"], "Ile": ["Ile de Puteaux"], "Chantecoq": ["Rue Chante-coq"],
 "Voilin": ["Rue Lucien Voilin"], "Martin": ["Rue Henri Martin"], "Collin": ["Rue Collin"], "Dufour": ["Rue du Four"],
 "Godefroy": ["Rue Godefroy"], "Eglise": ["Rue de l'Eglise"], "PlEglise": ["Place de l’Eglise"], "Manissier": ["Rue Manissier"],
 "MarsRoty": ["Rue Mars et Roty"], "Saulnier": ["Rue Saulnier"], "Appel": ["Rue de l'Appel du 18 Juin"],
 "Rabelais": ["Rue Rabelais"], "Nennig": ["Passage Jean Nennig"], "Theatre": ["Allee du Theatre"],
 "Veil": ["Place Simone et Antoine Veil"], "Arago": ["Rue Arago"], "Lafargue": ["Rue Paul Lafargue"],
 "Bellini": ["Rue Bellini", "Terrasse Bellini"], "Verdun": ["Rue de Verdun"], "Pompidou": ["Avenue Georges Pompidou"],
 "Ampere": ["Rue Ampère"], "Volta": ["Rue Volta"], "Pressense": ["Rue Francis de Pressensé"],
 "PassVoltaire": ["Passage Voltaire"], "Legagneux": ["Rue Georges Legagneux"], "Arsenal": ["Rue de l'Arsenal"],
 "GerhardP": ["Rue Gerhard Prolongée"], "Morane": ["rue léon et robert morane"], "Curie": ["rue pierre et marie curie"],
 "Fusilles": ["Rue Fusilles de la Resistance", "Rue des Fusillés"], "Charcot": ["Rue Charcot"], "Moulin": ["Rue du Moulin"],
 "Wilson": ["Avenue du Président Wilson"], "RondPoint": ["Rond Point des Bergeres"], "AvBergeres": ["Avenue des Bergères"],
 "Faure": ["Avenue Félix Faure"], "CieEaux": ["Chemin de la Compagnie des Eaux"], "Station": ["Chemin de la Station"],
 "Michelet": ["Cours Michelet"], "Lavoisier": ["Rue Lavoisier"],
}

FELIX_PYAT_FONTAINE = dict(Bouvets="*", Carpeaux="*", Quinet="*", Pyat="*", Hoche="*", Verne="*", Berthelot="*",
                           Nelaton="*", Valmy="*", CarreVert="*", ResFontaines="*", ResRosiers="*", Gaulle="e<=98")

MATERNELLES = [
 ("Ancien Couvent", "01 49 03 78 70", "Ecole maternelle publique Ancien Couvent", dict(
   BasRogers="42-96", Palissy="2-10 1-73", Chenu="15-21", Gutenberg="*", Pasteur="*", Tilleuls="*",
   Cartault="2-12 1-31", Puits="*", Rep="163+", Aignan="*")),
 ("Marius Jacotot", "01 55 23 03 21", "Ecole maternelle publique Marius Jacotot", dict(
   Lorilleux="*", Sellier="*", Loges="*", Pelloutier="*", Rep="102-174 131-163", Wallace="64-102 53-91", Puits="*",
   Cartault="14-40 33-35", Hugo="*", Hanet="*", Gaulle="o<=99", Chenu="=6 15-21", Rouget="*", Bicent="13-19 18-26",
   PaulBert="*")),
 ("République", "01 55 91 98 31", "Ecole maternelle publique République", dict(
   Anatole="*", Delariviere="*", Jacotot="*", Oasis="*", Rep="14-100 45-129", Fillol="1-23 2-28", Rousselle="26-36 33-41",
   Vaillant="*", Sculpteurs="*", CoursLeclerc="*", GalLeclerc="*")),
 ("Défense 2000", "01 55 23 08 30", "Ecole maternelle publique Défense 2000", dict(
   Pouey="*", Boieldieu="*", Monge="*", Carnot="50-92 53-113", Gambetta="*", Montaigne="*", Brazza="*")),
 ("Les Deux Coupoles", "01 49 67 05 10", "Ecole maternelle publique Les Deux Coupoles", dict(
   Guibert="*", Dion="29-59", Jaures="13-97 28-114", Blum="*", Pavillons="*", Rousselle="1-15 2-6")),
 ("Félix Pyat", "01 41 02 86 45", "Ecole maternelle publique Félix Pyat", dict(
   FELIX_PYAT_FONTAINE, Fontaines="8-12", Rosiers="2-20")),
 ("Parmentier", "01 42 04 30 32", "Ecole primaire publique Parmentier", dict(
   Parmentier="14+ 3+", Agathe="*", Pitois="*", Blanche="*", Blanchisseurs="*", Gerhard="2-18 1-17 101-127 102-116",
   **{"8mai": "*"}, Wallace="1-73", Jaures="146-178 127-165", Dion="9-15", Voltaire="10-32 45-73",
   Eichenberger="2-32 45-73", Bicent="1-11 2-16", BasRogers="2-40")),
 ("Benoît Malon", "01 49 03 78 50", "Ecole maternelle publique Benoit Malon", dict(
   Jaures="99-123 116-144", Voltaire="33-71 34-70", Wallace="2-84", ALeclerc="*", Malon="*", Bourgeoise="*",
   Chenu="1-13 2-4", Ile="*", Chantecoq="*", Voilin="*", Martin="*", Collin="*", Dufour="*", Godefroy="*",
   Eglise="13-21", PlEglise="*", Manissier="*", MarsRoty="*", Saulnier="*", Appel="*", Rabelais="*", Nennig="*",
   Theatre="*", Veil="*", Dion="17-28")),
 ("La Rotonde", "01 47 78 01 04", "Ecole primaire publique La Rotonde", dict(
   Arago="*", Lafargue="*", Bellini="*", Rep="=35 =37", Fillol="32-104 27-61", Jaures="2-22 1-9")),
 ("La Pyramide", "01 46 25 01 30", "Ecole primaire publique Pyramide", dict(
   Verdun="*", Pompidou="*", Ampere="*", Volta="*", Pressense="*", Dion="1-5", Voltaire="=2 =4")),
 ("Voltaire", "01 46 92 51 60", "Ecole primaire publique Voltaire", dict(
   Voltaire="1-43 =6 =8 =10", Arsenal="*", PassVoltaire="*", Legagneux="*", Dion="=6 =7 =8", GerhardP="*",
   Parmentier="2-12 =1", Gerhard="127+ 116+ 20-100 19-99", Morane="*")),
 ("Les Bergères", "01 46 92 76 00", "Ecole primaire publique Les Bergères", dict(
   Curie="*", Fusilles="*", Charcot="*", Moulin="*", Rep="174+", Wilson="*", Gaulle="101-111", RondPoint="*",
   AvBergeres="*", Faure="*")),
]

ELEMENTAIRES = [
 ("Les Bergères", "01 69 07 29 45", "Ecole primaire publique Les Bergères", dict(
   Curie="*", Fusilles="*", Palissy="8+ 57-73", CieEaux="*", Aignan="*", Charcot="*", Moulin="*", Rep="176+ 165+",
   Wilson="*", Gaulle="44-106 101-111", RondPoint="*", Faure="*", AvBergeres="*")),
 ("Jean Jaurès", "01 41 44 98 40", "Ecole élémentaire publique Jean Jaurès", dict(
   Jaures="99-165 116-178", Hugo="*", Eichenberger="*", Wallace="53-91 54-102", Station="*", Voilin="*", Chenu="*",
   Chantecoq="*", Veil="*", Nennig="*", BasRogers="2-40", PaulBert="*", Bicent="*", Rouget="*")),
 ("République", "01 55 91 98 30", "Ecole élémentaire publique République", dict(
   Sculpteurs="*", Anatole="*", Vaillant="*", Jacotot="*", Delariviere="*", Michelet="*", Oasis="*",
   Fillol="2-30 1-23", Rep="14-100 45-119", Rousselle="26-36 33-41", Pouey="*", CoursLeclerc="*", GalLeclerc="*",
   Boieldieu="*")),
 ("Benoît Malon", "01 55 91 98 30", "Ecole élémentaire publique Benoit Malon", dict(
   MarsRoty="*", Rabelais="*", Collin="*", Saulnier="*", Godefroy="*", Malon="*", Bourgeoise="*", Manissier="*",
   Ile="*", Dion="17-28", Eglise="*", PlEglise="*", ALeclerc="*", Martin="*", Dufour="*", Wallace="2-62",
   Voltaire="79-109 34-70", Appel="*", Theatre="*")),
 ("Marius Jacotot", "01 55 23 03 20", "Ecole élémentaire publique Marius Jacotot", dict(
   Carnot="*", Cartault="*", Gaulle="o<=99", Gutenberg="*", Puits="*", Hanet="*", Pelloutier="*", Lorilleux="*",
   Lavoisier="*", Loges="*", Sellier="*", Rep="131-169 102-168", Montaigne="*", Gambetta="*", Monge="*", Brazza="*",
   Pasteur="*", Tilleuls="*", Palissy="1-55 2-6", BasRogers="42-96")),
 ("La Rotonde", "01 47 78 01 04", "Ecole primaire publique La Rotonde", dict(
   Dion="29-59", Arago="*", Lafargue="*", Pavillons="*", Blum="*", Bellini="*", Rep="=35 =37", Guibert="*",
   Jaures="3-97 2-114", Rousselle="2-24 1-31", Fillol="32-104 25-61")),
 ("La Pyramide", "01 46 25 01 30", "Ecole primaire publique Pyramide", dict(
   Pressense="*", Pompidou="*", Verdun="*", Volta="*", Ampere="*", Dion="1-5", Voltaire="=2 =4 =6 =8")),
 ("Voltaire", "01 46 92 51 60", "Ecole primaire publique Voltaire", dict(
   Voltaire="1-43 =2 =4 =6 =8", PassVoltaire="*", Legagneux="*", Arsenal="*", Dion="=6 =7 =8", Wallace="53-99",
   Gerhard="*", Parmentier="2-12 =1")),
 ("Parmentier", "01 41 38 82 72", "Ecole primaire publique Parmentier", dict(
   Parmentier="14+ 3+", Agathe="*", Pitois="*", Blanche="*", Blanchisseurs="*", Gerhard="*", **{"8mai": "*"},
   Wallace="1-51", Dion="9-15", Voltaire="10-32 45-73")),
 ("Félix Pyat", "01 41 02 86 45", "Ecole maternelle publique Félix Pyat", dict(
   FELIX_PYAT_FONTAINE, Moissan="*", Fontaines="*", Rosiers="20+")),
 ("Jean de La Fontaine", "01 49 67 08 90", "Ecole élémentaire d'application La Fontaine", dict(
   FELIX_PYAT_FONTAINE, Moissan="*", Fontaines="8-12", Rosiers="2-20")),
]

# Mentions du site sans voie correspondante dans la BAN (non cartographiées)
NON_TROUVEES = ["Sente des Chigneux", "Tour Eve", "Résidence Boieldieu", "Résidence Louis Pouey",
                "Résidence Défense 2000", "Chemin Vert", "Rue des Graviers", "Avenue Soljenistyne",
                "Résidence Lorilleux"]
