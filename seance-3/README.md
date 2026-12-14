# 🙤 Séance 3 — Extraire des lieux avec un grand modèle de langage

**Objectifs :**
- Interroger un **modèle de langage** par son API, sans écrire sa **clé** dans le code.
- Rédiger un ***prompt*** : rôle, tâche, règles, exemples.
- Obtenir une réponse en **JSON** et la transformer en dictionnaire Python.
- Traiter un tableau photo par photo, sans s'arrêter à la première erreur (`try` / `except`).
- Passer du *notebook* au **script**.
- **Évaluer** les réponses du modèle avant de s'en servir.

**Question *fil rouge historique* explorée** : quels types de lieux Atget photographie-t-il d'une période à l'autre ?

## Installation

Dans le terminal intégré de VS Code, à la racine du dossier `atelier-tnah/`, récupérer la séance avec `git pull`.

Avoir sous la main sa **clé API Groq**, créée avant la séance en suivant le courriel de l'enseignant·e. Elle sera rangée dans un fichier au début du *notebook*.

Ouvrir `seance-3/seance_3.ipynb`, cliquer sur **Sélectionner le noyau** (en haut à droite) → **Environnements Python** → choisir le `.venv` **du dossier `atelier-tnah/`**, puis exécuter la première cellule de code.

Garder sous la main son **numéro de lot**, attribué à la séance 1.

## Contenu du dossier

```
seance-3/
├── README.md          ce fichier
├── seance_3.ipynb     le notebook de la séance
├── extraction.py      le script à compléter et à lancer dans la partie 5
└── donnees/
    ├── corpus.csv            le corpus de la séance 2
    └── corpus_extrait.csv    le même corpus, avec les lieux extraits par le modèle
```
