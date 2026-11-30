# 🙤 Séance 1 — Découvrir le fonds Atget de la BnF et sa description

**Objectifs :**
- Se repérer dans les portails de la BnF (Gallica, catalogue, data.bnf.fr) et utiliser un **identifiant ARK**.
- Lire le **graphe** qui décrit une photographie, et comprendre son organisation en niveaux (modèle **OEMI**).
- Écrire une **requête SPARQL** et l'envoyer au point d'accès de data.bnf.fr avec `requests`.
- Transformer la réponse en **tableau pandas** et faire ses premiers comptages.

**Question *fil rouge historique* explorée** : qui est Atget, et qu'est-ce que ce fonds ?

## Installation

Ouvrir `seance-1/seance_1.ipynb`, cliquer sur **Sélectionner le noyau** (en haut à droite) → **Environnements Python** → choisir le `.venv` **du dossier `atelier-tnah/`**, puis exécuter la première cellule de code.

Le carnet de recherche, `carnet.md`, est à la racine du dépôt : un seul carnet pour toutes les séances.

## Contenu du dossier

```
seance-1/
├── README.md          ce fichier
├── seance_1.ipynb     le notebook de la séance
├── utils.py           outils fournis (afficher le graphe d'une photo)
└── assets/            images du notebook
```

## À retenir

| Notion | L'essentiel |
|---|---|
| ARK | identifiant unique et pérenne d'une ressource de la BnF (`ark:/12148/cb402758340`) |
| Triplet | sujet – propriété – objet ; mis bout à bout, les triplets forment un graphe |
| OEMI | œuvre → expression → manifestation → item (exemplaire) |
| À la BnF | la notice décrit la manifestation (le tirage-type) ; tirages, microfilms et numérisations en sont les exemplaires ; dans data.bnf.fr, titre et date sont sur la manifestation, le photographe sur l'expression |
| SPARQL | un patron de triplets à trous (`?variable`), `SELECT`, `PREFIX`, `OPTIONAL` |
| API web | `requests.get(adresse, params={"query": …, "format": "json"})` → `.json()` → dictionnaires et listes |
| pandas | `pd.DataFrame(liste de dictionnaires)`, `drop_duplicates`, `value_counts` |
