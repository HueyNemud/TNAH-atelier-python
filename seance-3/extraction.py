"""Séance 3 : extraire les lieux d'un échantillon de votre lot avec un grand modèle de langage.

Lancement, depuis le dossier seance-3 :

    uv run extraction.py

Le script lit mon_lot.csv et écrit mon_echantillon_extrait.csv, en 2 minutes et demie environ.
"""

import json
import time
from pathlib import Path

import pandas as pd
import requests

URL = "https://api.groq.com/openai/v1/chat/completions"
MODELE = "qwen/qwen3.8-27b"
DELAI = 7  # secondes d'attente après chaque requête

cle_groq = Path("../cles/groq.txt").read_text().strip()

PROMPT = """# Rôle
Tu es spécialiste de l'extraction d'informations géographiques dans des métadonnées patrimoniales.

# Tâche
On te donne le titre et les sujets d'indexation (thésaurus Rameau) d'une photographie ancienne d'Eugène Atget, prise à Paris ou dans ses environs entre 1897 et 1927.
Tu dois identifier le lieu photographié et le décrire avec les champs suivants :
- "toponyme" : nom propre du lieu photographié (enseigne, bâtiment, monument, jardin…) ;
- "adresse" : numéro et voie, par exemple "84 rue Saint-Sauveur" (null s'il n'y a pas de numéro) ;
- "voie" : nom de la voie seule, par exemple "rue Saint-Sauveur" ;
- "ville" : commune.

# Règles
- Réponds uniquement par un objet JSON contenant exactement ces quatre clés.
- Mets null pour toute information absente : n'invente rien.
- Étends les abréviations de voie et de toponyme en toutes lettres : « S.t » → « Saint », « R. » → « rue », etc.
- Si le titre et les sujets nomment une voie différemment, garde le nom du titre. Pour un même lieu, garde la forme la plus précise.
- Si aucune commune n'est indiquée, la ville est Paris.

# Exemples
Titre : Au Soleil d'or : 84 [quatre-vingt-quatre] Rue S.t Sauveur (Modifié), [photographie]
Sujets : Dans l'art | Cafés | Paris (France) | Paris (France) -- Rue Saint-Sauveur | Enseignes | Ferronnerie d'art | Soleil

Réponse :
{"toponyme": "Au Soleil d'or", "adresse": "84 rue Saint-Sauveur", "voie": "rue Saint-Sauveur", "ville": "Paris"}

Titre : Vanves : (Eglise), [photographie]
Sujets : Vanves (Hauts-de-Seine, France) -- Église Saint-Remy

Réponse :
{"toponyme": "Église Saint-Remy", "adresse": null, "voie": null, "ville": "Vanves"}
"""


def texte_photo(titre, sujets):
    """Le texte envoyé au modèle pour une photo : son titre et ses sujets Rameau."""
    # Une photo sans sujet a une case vide (NaN), qui n'est pas un texte
    if not isinstance(sujets, str):
        sujets = "(aucun)"

    # ℹ️ "\n" est le caractère « saut de ligne » : ce qui suit s'affiche à la ligne
    return "Titre : " + titre + "\nSujets : " + sujets


def extraire(prompt, texte):
    """Envoie un prompt et un texte au modèle ; renvoie sa réponse JSON sous forme de dictionnaire."""
    reponse = requests.post(
        URL,
        headers={"Authorization": "Bearer " + cle_groq},
        json={
            "model": MODELE,
            "messages": [
                {"role": "system", "content": prompt},
                {"role": "user", "content": texte},
            ],
            "temperature": 0,
            "response_format": {"type": "json_object"},  # ℹ️ oblige le modèle à produire du JSON valide
        },
        timeout=60,
    )
    reponse.raise_for_status()
    contenu = reponse.json()["choices"][0]["message"]["content"]
    return json.loads(contenu)  # ℹ️ transforme le JSON en dictionnaire


# --- lire le lot, et en garder une photo sur dix
lot = ...  # 🎬 à compléter : lire mon_lot.csv
echantillon = ...  # 🎬 à compléter : garder une ligne sur dix
print(len(echantillon), "photos à traiter")

# --- extraire les lieux, photo par photo
colonne_toponyme = []
colonne_adresse = []
colonne_voie = []
colonne_ville = []

for ligne in echantillon.to_dict("records"):
    texte = texte_photo(ligne["titre"], ligne["sujets"])
    try:
        resultat = extraire(PROMPT, texte)
    except Exception as erreur:
        print("ÉCHEC :", erreur)
        resultat = {}
    print(ligne["titre"], "→", resultat)

    colonne_toponyme.append(resultat.get("toponyme"))
    colonne_adresse.append(resultat.get("adresse"))
    colonne_voie.append(resultat.get("voie"))
    colonne_ville.append(resultat.get("ville"))

    # ℹ️ time.sleep met le programme en pause, pour rester sous la limite de 10 requêtes par minute
    time.sleep(DELAI)

echantillon["toponyme"] = colonne_toponyme
echantillon["adresse"] = colonne_adresse
echantillon["voie"] = colonne_voie
echantillon["ville"] = colonne_ville

# --- enregistrer le résultat
echantillon.to_csv("mon_echantillon_extrait.csv", index=False)
print("Terminé : mon_echantillon_extrait.csv contient", len(echantillon), "photos")
