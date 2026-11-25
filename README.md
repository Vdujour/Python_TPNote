# Projet Python — Graphes

Ce projet modélise un graphe orienté et pondéré. Il permet de charger un réseau depuis un fichier, de consulter ses sommets et ses arcs, d'analyser les degrés et les voisins, de rechercher des itinéraires et de calculer l'intersection de deux graphes.

## Installation et lancement

Le projet a été testé avec Python 3.14.10. Depuis un terminal PowerShell, placez-vous à la racine du projet puis créez et activez un environnement virtuel :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installez les dépendances indiquées dans `requirements.txt` :

```powershell
python -m pip install -r requirements.txt
```

Lancez la démonstration :

```powershell
python src\main.py
```

Lancez les tests automatisés :

```powershell
python -m pytest test -q
```

Pour quitter l'environnement virtuel :

```powershell
deactivate
```

## Organisation du projet

```text
src/
├── Arc.py
├── Graphe.py
├── Sommet.py
├── main.py
├── verification.py
└── data/
    └── reseau.txt
test/
├── conftest.py
└── test_modeles.py
requirements.txt
```

## Classes et fonctionnalités

- **`Sommet`** représente un sommet à partir de son identifiant. Les sommets sont comparés selon cet identifiant.
- **`Arc`** représente un arc orienté avec une origine, une destination et un poids. Son égalité compare l'origine et la destination ; le poids est vérifié séparément lorsque le projet en a besoin, par exemple pour l'intersection.
- **`Graphe`** gère une liste de sommets et une liste d'arcs. Il permet d'ajouter et de consulter ces éléments, de charger le réseau depuis un fichier, de calculer les degrés, prédécesseurs et successeurs, de rechercher le plus court chemin et un chemin évitant un sommet, ainsi que de calculer l'intersection avec un autre graphe.

Le fichier `src/data/reseau.txt` contient les données du graphe utilisé pour la démonstration et les tests. `main.py` présente quelques exemples d'utilisation. Les tests sont regroupés dans `test_modeles.py`.

## Vérifications et exceptions

Le fichier `verification.py` regroupe des fonctions de validation réutilisées par les classes : vérification des types, des poids, des doublons, du format du fichier et de la présence des sommets dans le graphe. Les exceptions sont levées par ces fonctions communes plutôt que de répéter les mêmes contrôles dans chaque classe.

## Utilisation de l'intelligence artificielle

J'ai commencé le projet sans utiliser l'intelligence artificielle. J'ai ensuite utilisé **GitHub Copilot** pour m'aider à avancer, notamment en découpant le travail en étapes et en demandant quelle était la prochaine étape à réaliser.

Les classes `Sommet`, `Arc` et le début de `Graphe` ont été rédigés par moi avec l'aide de l'IA (explications, suggestions et accompagnement). Pour les fonctions plus complexes, notamment l'algorithme de Dijkstra utilisé pour les recherches de chemin, le code a été entièrement produit par l'IA.

L'IA a aussi aidé pour écrire ce Readme et le PDF final.