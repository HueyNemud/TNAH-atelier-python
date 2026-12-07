"""Outils repris de la séance 1."""

import requests

POINT_ACCES = "https://data.bnf.fr/sparql"


def interroger(requete):
    """Envoie une requête SPARQL à data.bnf.fr et renvoie la liste des résultats.

    Chaque résultat est un dictionnaire {nom de la variable: valeur}.
    """
    reponse = requests.get(POINT_ACCES, params={"query": requete, "format": "json"})
    donnees = reponse.json()

    resultats = []
    for resultat in donnees["results"]["bindings"]:
        ligne = {}
        for variable in resultat:
            ligne[variable] = resultat[variable]["value"]
        resultats.append(ligne)
    return resultats
