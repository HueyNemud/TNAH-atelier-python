"""Vérifie que l'environnement de l'atelier est prêt. À la racine du dossier atelier-tnah :

    uv run verifier_installation.py
"""

import importlib.util
import sys

print("Python", sys.version.split()[0])

problemes = 0

for nom in ["requests", "pandas", "rdflib", "pyvis", "ipykernel", "geopy", "folium", "streamlit", "streamlit_folium", "streamlit_iiif_viewer"]:
    if importlib.util.find_spec(nom) is not None:
        print("✅ bibliothèque", nom)
    else:
        print("❌ bibliothèque", nom, "introuvable : relancez `uv sync` à la racine du dossier atelier-tnah")
        problemes = problemes + 1

import requests  # noqa: E402

SERVICES = {
    "data.bnf.fr (SPARQL)": "https://data.bnf.fr/sparql?query=ASK%20%7B%7D",
    "API Image IIIF de la BnF": "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10506998t/f1/full/100,/0/default.jpg",
}
for nom in SERVICES:
    try:
        reponse = requests.get(SERVICES[nom], timeout=30)
        if reponse.status_code == 200:
            print("✅", nom)
        else:
            print("❌", nom, ": code", reponse.status_code)
            problemes = problemes + 1
    except requests.RequestException as erreur:
        print("❌", nom, ": injoignable (", erreur.__class__.__name__, ")")
        problemes = problemes + 1

if problemes == 0:
    print("\nPrêt à commencer ! 🎉")
else:
    print("\n", problemes, "Oups, il y a un problème 😢")
