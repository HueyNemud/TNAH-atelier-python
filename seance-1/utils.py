"""Outils fournis pour la séance 1. Vous n'avez pas besoin de lire ce fichier pour suivre la séance.

`afficher_graphe(ark)` récupère sur data.bnf.fr tous les triplets qui décrivent une notice, sa manifestation
et son expression, puis les dessine sous forme de réseau. Il s'appuie sur deux bibliothèques que nous
n'utiliserons pas directement : rdflib (lire des triplets RDF) et pyvis (dessiner un réseau).
"""

import base64
import hashlib
import json

import requests
from IPython.display import IFrame, display
from pyvis.network import Network
from rdflib import Graph, Literal

POINT_ACCES = "https://data.bnf.fr/sparql"

COULEURS = {
    "fond": "#ffffff",
    "texte": "#4a4540",
    "notice": "#FFB3B3",  # la notice (point d'entrée)
    "manifestation": "#C1E1C1",  # la manifestation (#about)
    "expression": "#C7C7FF",  # l'expression (#Expression)
    "ressource": "#FEE1A8",  # autre ressource désignée par une URI
    "valeur": "#EEEEEE",  # valeur simple : texte, date, nombre
    "lien": "#D0D0D0",
}


def _court(texte):
    """Garde la fin lisible d'une URI : 'http://purl.org/dc/terms/title' → 'title'."""
    return texte.rstrip("/").split("/")[-1].split("#")[-1] or texte


def _couleur(uri):
    if uri.endswith("#about"):
        return COULEURS["manifestation"]
    if uri.endswith("#Expression"):
        return COULEURS["expression"]
    if "data.bnf.fr/ark:" in uri and "#" not in uri:
        return COULEURS["notice"]
    return COULEURS["ressource"]


def _reseau(graphe, hauteur):
    reseau = Network(height=hauteur, width="100%", bgcolor=COULEURS["fond"], font_color=COULEURS["texte"],
                     cdn_resources="remote", directed=True)
    deja_ajoutes = set()
    # Plusieurs propriétés peuvent relier les deux mêmes nœuds (ex. pht, contributor et r530 entre l'expression
    # et Atget) : on les regroupe sur une seule arête, sinon leurs étiquettes se superposent.
    proprietes_par_arete = {}
    for sujet, propriete, objet in graphe:
        s = str(sujet)
        o = str(objet)
        id_objet = hashlib.md5((s + o).encode()).hexdigest() if isinstance(objet, Literal) else o
        if s not in deja_ajoutes:
            etiquette = _court(s) if not s.endswith(("#about", "#Expression")) else s.split("/")[-1]
            reseau.add_node(s, label=etiquette, title=s, color=_couleur(s), shape="dot", size=18)
            deja_ajoutes.add(s)
        if id_objet not in deja_ajoutes:
            if isinstance(objet, Literal):
                etiquette = o if len(o) <= 40 else o[:40] + "…"
                reseau.add_node(id_objet, label=etiquette, title=o, color=COULEURS["valeur"], shape="box")
            else:
                etiquette = _court(o) if not o.endswith(("#about", "#Expression")) else o.split("/")[-1]
                reseau.add_node(id_objet, label=etiquette, title=o, color=_couleur(o), shape="dot", size=12)
            deja_ajoutes.add(id_objet)
        proprietes_par_arete.setdefault((s, id_objet), []).append(str(propriete))
    for (s, id_objet), proprietes in proprietes_par_arete.items():
        proprietes = sorted(proprietes)
        etiquette = "\n".join(_court(p) for p in proprietes)
        reseau.add_edge(s, id_objet, label=etiquette, title="\n".join(proprietes), color=COULEURS["lien"])
    reseau.set_options(json.dumps({
        "edges": {"font": {"size": 10, "color": "#888888", "strokeWidth": 0}, "smooth": {"type": "continuous"},
                  "arrows": {"to": {"enabled": True, "scaleFactor": 0.4}}},
        "nodes": {"font": {"size": 13}},
        "physics": {"solver": "forceAtlas2Based",
                    "forceAtlas2Based": {"gravitationalConstant": -80, "springLength": 130},
                    "stabilization": {"iterations": 150}},
        "interaction": {"hover": True},
    }))
    return reseau


def afficher_graphe(ark, hauteur="600px"):
    """Dessine le graphe d'une photographie à partir de l'identifiant ARK de sa notice (ex. 'cb402758340').

    Survolez un nœud ou une flèche pour lire l'URI complète. Couleurs : rouge = notice,
    vert = manifestation, bleu = expression, jaune = autre ressource, gris = valeur (texte, date…).
    """
    notice = f"http://data.bnf.fr/ark:/12148/{ark}"
    requete = f"DESCRIBE <{notice}> <{notice}#about> <{notice}#Expression>"
    reponse = requests.get(POINT_ACCES, params={"query": requete}, headers={"Accept": "text/turtle"}, timeout=60)
    graphe = Graph().parse(data=reponse.text, format="turtle")
    print(len(graphe), "triplets")
    html = _reseau(graphe, hauteur).generate_html()
    adresse = "data:text/html;base64," + base64.b64encode(html.encode()).decode()
    display(IFrame(src=adresse, width="100%", height=hauteur))
