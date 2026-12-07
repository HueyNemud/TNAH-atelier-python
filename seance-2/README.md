# 🙤 Séance 2 — Constituer le jeu de données

**Objectifs :**
- Interroger un **vocabulaire contrôlé** (Rameau) et lire un concept **SKOS** (`skos:prefLabel`).
- **Regrouper** des informations avec un dictionnaire de listes, et obtenir un résultat **reproductible**.
- Écrire des **fonctions**, les tester avec `assert`, et s'en servir pour **construire une colonne** (dates, localisation).
- **Filtrer** les lignes d'un tableau, et croiser deux colonnes avec `pd.crosstab`.
- Découper son **lot** de photographies et l'enregistrer en **CSV**.

**Question *fil rouge historique* explorée** : où Atget photographie-t-il d'une période à l'autre, et les groupes que Gallica met en avant sont-ils ce qu'il photographie le plus ?

## Installation

Dans le terminal intégré de VS Code, à la racine du dossier `atelier-tnah/`, récupérer la séance avec `git pull`.

Ouvrir `seance-2/seance_2.ipynb`, cliquer sur **Sélectionner le noyau** (en haut à droite) → **Environnements Python** → choisir le `.venv` **du dossier `atelier-tnah/`**, puis exécuter la première cellule de code.

Garder sous la main son **numéro de lot**, attribué à la séance 1.

## Contenu du dossier

```
seance-2/
├── README.md          ce fichier
├── seance_2.ipynb     le notebook de la séance
├── utils.py           la fonction interroger() de la séance 1
└── assets/            images du notebook
```
