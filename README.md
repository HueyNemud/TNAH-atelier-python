# 🙤 Atelier Python pour les données de recherche en histoire - master 2 TNAH, ENC 🙧

Cet atelier apprend à construire une chaîne de traitement avec Python pour **collecter, structurer, enrichir et explorer des données de recherche** en histoire, à partir d'un véritable corpus archivistique publié par la BnF : **les photographies de Paris et ses alentours par Eugène Atget au tournant du XX<sup>e</sup> siècle**.

Ce sera l'occasion de découvrir plusieurs outils et processus courants du travail sur des données patrimoniales :
- interroger une **API** (SPARQL, IIIF, modèle de langage, géocodeur) ;
- manipuler un tableau avec **pandas** ;
- écrire des **fonctions** et des **scripts** en langage Python ;
- construire une petite **application** d'exploration visuelle des résultats et la **publier sur le Web**.

Manipuler concrètement un corpus historique avec des outils numériques est également l'occasion de se familiariser avec lui, de l'explorer, de l'analyser et, finalement, de construire petit à petit une expertise sur celui-ci.
Cet atelier propose donc, parallèlement aux réalisations techniques, de mener de bout en bout une petite enquête sur les photographies d'Atget, guidée par une **question de sciences sociales**.
Chaque séance s'achève par une **analyse du corpus** : on regarde ce que les données produites disent du corpus, et on le note dans un carnet de recherche.

## Le corpus : les photographies d'Eugène Atget, 1897-1927

<div style="display: flex; justify-content: center; align-items: center; gap: 20px; flex-wrap: wrap;">
    <img src="seance-1/assets/atget_1.jpg" alt="Le New Monico, Atget, 1925" width="560" />
    <img src="seance-1/assets/atget_2.jpg" alt="Portrait d'Eugène Atget vers 1890" width="225" />
</div>

Eugène Atget (1857-1927) est un photographe français, pionnier de la photographie documentaire. Pendant trente ans, il photographie le Paris de la Belle Époque, la Zone et les environs, avant et pendant les grandes transformations urbaines du début du XX<sup>e</sup> siècle.

On en apprendra davantage dans le [dossier complet](https://tinyurl.com/yz7m8jkv) que la Bibliothèque nationale de France consacre à la vie et à l'œuvre photographique d'Eugène Atget.

La BnF conserve plus de 4 000 de ses photographies. Elle les décrit dans son catalogue, les publie sous forme de **données ouvertes** sur [data.bnf.fr](https://data.bnf.fr/), et diffuse leurs numérisations sur [Gallica](https://gallica.bnf.fr). Ce fonds est assez riche pour poser une vraie question, et assez petit pour être traité en entier sur un ordinateur portable.

<small>Photos : à gauche, le « New Monico », 1925 ; à droite, portrait d'Eugène Atget vers 1890, auteur inconnu.</small>

<small>Pour aller plus loin : Rizov, V. (2021). Eugène Atget and documentary photography of the city. *Theory, Culture & Society*, 38(3), 141-163. Voir aussi https://expositions.bnf.fr/atget/arret/01.htm et https://gallica.bnf.fr/accueil/fr/html/sur-les-traces-du-paris-datget</small>

## Le fil rouge historique de l'atelier

Pendant six séances, nous allons construire pas à pas une **carte interactive du fonds Atget de la BnF**, où chaque photographie est placée à l'endroit où elle a été prise, et s'affiche quand on clique dessus.

Cette carte n'est pas une fin en soi : elle doit nous aider à répondre à une question de recherche, **quel Paris Atget a-t-il photographié ?**

1. 👁️ **Que regarde Atget ?** Quels lieux, quels sujets ?
2. ⏳ **Son regard change-t-il entre 1897 et 1927 ?** L'historiographie décrit un passage de l'architecture du Vieux Paris à la vie sociale et aux marges.
3. 🖼️ **L'Atget qu'on nous montre est-il celui du fonds ?** Les thèmes que Gallica et la BnF mettent en avant (petits métiers, vieilles boutiques, la Zone, ornements…) reflètent-ils ce que le fonds contient ?

Ce sont les questions que nous suivrons de séance en séance.

## Pour démarrer

1. Installer **uv** (une fois par ordinateur) : voir https://docs.astral.sh/uv/getting-started/installation/, puis relancer VS Code.

2. Cloner le dépôt, puis installer avec **uv** l'environnement Python, commun à toutes les séances :
```sh
git clone https://github.com/HueyNemud/TNAH-atelier-python.git atelier-tnah
cd atelier-tnah
uv sync # uv télécharge les dépendances Python listées dans pyproject.toml
uv run verifier_installation.py
# Doit afficher : « Tout est prêt 🎉 »
```

## Travailler avec ce dépôt

Chaque dossier `seance-N` correspond à une séance (voir le détail des séances dans la section suivante). On y trouve :
- le *notebook* de la séance, `seance_N.ipynb`, à suivre pas à pas ;
- un `README.md` qui présente les objectifs de la séance et se termine par une courte fiche « À retenir » ;
- selon les séances, des données de départ (dossier `donnees/`), des outils fournis ou un script.

À la racine, `carnet.md` est votre **carnet de recherche, commun à toutes les séances : vous y reportez, à chaque séance, les questions de l'analyse du corpus et vos réponses.**

**Au début de chaque séance**, on récupère le nouveau dossier :

```sh
git pull
```

## Séances

### [Séance 1](seance-1/) — Découvrir le fonds et sa description par la BnF

Avant de traiter des données, il faut comprendre d'où elles viennent.
On part d'une photographie, le *Cabaret du Soleil d'or*, et on la suit à travers les portails de la BnF : sa numérisation sur **Gallica**, sa notice dans le **catalogue général**, sa description dans le **graphe de connaissances** de [data.bnf.fr](https://data.bnf.fr/).

On apprend à lire ce graphe, puis à l'interroger depuis Python pour obtenir la liste de toutes les photographies d'Atget.

*Objectifs pédagogiques* :
- utiliser les identifiants ARK ;
- lire un graphe de connaissances (triplets, modèle OEMI) ;
- écrire une requête SPARQL ;
- appeler une API web avec la bibliothèque Python `requests` et lire sa réponse JSON ;
- faire un premier tableau avec la bibliothèque Python `pandas`.

### [Séance 2](seance-2/) — Constituer le jeu de données

La liste obtenue n'est pas encore exploitable : les dates ont des formes très variées, rien ne localise les photos, et leur description est éclatée sur plusieurs lignes.
On la transforme en un véritable jeu de données manipulable par une machine, avec une ligne par photographie :
- on y ajoute les sujets attribués par les archivistes ;
- on rend les dates utilisables ;
- on construit une première localisation géographique à l'aide de règles.

*Objectifs pédagogiques* :
- interroger le vocabulaire contrôlé **Rameau** ;
- regrouper des informations dans un dictionnaire (`dict`) ;
- écrire des fonctions Python et les tester ;
- construire une colonne dans un tableau `pandas` avec une boucle ;
- croiser deux variables ;
- obtenir un résultat reproductible ;
- enregistrer un tableau en CSV.

### [Séance 3](seance-3/) — Extraire des lieux avec un modèle de langage

Les titres écrits par Atget contiennent bien plus d'informations que les sujets : des adresses, des enseignes, des noms de rues abrégés (« F.b S.t Honoré »).

On fait appel à un grand modèle de langage pour extraire et structurer de manière automatique les **indices de localisation géographique** présents dans les titres.

*Objectifs pédagogiques* :
- interroger un modèle de langage par son API ;
- rédiger un *prompt* efficace ;
- obtenir une réponse structurée en JSON ;
- traiter un tableau en respectant un quota, sans s'arrêter à la première erreur ;
- passer d'un *notebook Jupyter* à un script Python exécutable.

### [Séance 4](seance-4/) — Géocoder automatiquement les photos

Une adresse est une description, pas des coordonnées géographiques.
Le géocodage transforme les lieux extraits en coordonnées géographiques, en interrogeant le **géocodeur libre et ouvert Nominatim**.

Cette séance est également l'occasion de se confronter au géocodage de lieux anciens, disparus, lorsque l'on dispose uniquement d'un géocodeur d'aujourd'hui, fondé sur des données contemporaines.

*Objectifs pédagogiques* :
- géocoder avec une bibliothèque dédiée ;
- mettre en place une stratégie de repli ;
- respecter les règles d'usage d'une initiative *open source* ;
- mettre en place une stratégie pour gérer les lieux disparus.

### [Séance 5](seance-5/) — Coupler la carte et les images

On construit une petite application web où chaque photographie est un point sur la carte.
Un clic sur un point affiche l'image dans une visionneuse, avec ses métadonnées.
Le code de l'atelier y est rangé en modules réutilisables.

*Objectifs pédagogiques* :
- lire un manifeste IIIF ;
- organiser son code en modules ;
- construire une application interactive avec les outils Python **Streamlit** et **Folium**.

### [Séance 6](seance-6/) — Explorer et conclure

On explore le corpus complet géocodé dans l'application, avec un curseur temporel.
Cela aide à répondre à la question de recherche initiale et à exposer les limites de l'approche mise en place.

L'atelier se termine avec la mise en ligne de l'application construite sur le [Streamlit Community Cloud](https://streamlit.io/cloud).

*Objectifs pédagogiques* :
- filtrer des données selon une valeur choisie dans l'application ;
- interpréter une carte et des tableaux croisés ;
- publier une application avec **GitHub** et **Streamlit Community Cloud**.

## Licence

Les supports de cet atelier (textes, *notebooks*, code) sont mis à disposition par Bertrand Duménieu selon les termes de la licence [Creative Commons Attribution - Pas d'utilisation commerciale - Partage dans les mêmes conditions 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr). Le texte complet de la licence est dans le fichier `LICENSE`.

Les données et les images du fonds Atget restent soumises aux conditions de réutilisation de la BnF (data.bnf.fr, Gallica).
