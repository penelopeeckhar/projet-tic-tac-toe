# 🎮 Tic Tac Toe — Python & SQLite

> Un jeu de morpion interactif développé en Python avec une interface graphique Tkinter et une persistance des données via SQLite.

---

## 📋 Table des matières

- [Aperçu du projet](#aperçu-du-projet)
- [Fonctionnalités](#fonctionnalités)
- [Technologies utilisées](#technologies-utilisées)
- [Prérequis](#prérequis)
- [Installation et lancement](#installation-et-lancement)
- [Comment jouer](#comment-jouer)
- [Structure du code](#structure-du-code)
- [Base de données](#base-de-données)
- [Démonstration](#démonstration)
- [Auteur](#auteur)

---

## 📌 Aperçu du projet

Ce projet est une implémentation du jeu classique **Tic Tac Toe** (Morpion) en Python. Il propose une interface graphique moderne réalisée avec **Tkinter**, deux modes de jeu (joueur contre joueur, joueur contre ordinateur), un système de difficulté pour l'IA, ainsi qu'un tableau de scores persistant grâce à une base de données **SQLite**.

---

## ✨ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 🧑‍🤝‍🧑 **Player vs Player** | Deux joueurs s'affrontent sur le même écran |
| 🤖 **Player vs Computer** | Le joueur affronte une IA |
| 🎯 **Deux niveaux de difficulté** | Mode Facile (aléatoire) et mode Difficile (stratégique) |
| 📝 **Saisie des noms** | Les joueurs peuvent entrer leur prénom avant de jouer |
| 🏆 **Tableau de scores** | Les scores sont affichés en temps réel pendant la partie |
| 💾 **Persistance SQLite** | Les joueurs et leurs scores sont sauvegardés en base de données |
| 👁️ **Afficher les joueurs** | Consulter la liste de tous les joueurs enregistrés |
| 🗑️ **Supprimer l'historique** | Effacer toutes les données joueurs d'un seul clic |
| 🔄 **Rejouer** | Relancer une partie sans relancer l'application |

---

## 🛠️ Technologies utilisées

- **Python 3.x** — Langage principal
- **Tkinter** — Interface graphique (GUI) intégrée à Python
- **SQLite3** — Base de données légère embarquée
- **random** — Module standard pour les coups aléatoires de l'IA

---

## ✅ Prérequis

- Python **3.6 ou supérieur** installé sur votre machine
- Aucune bibliothèque externe à installer (tout est dans la bibliothèque standard Python)

Vérifiez votre version de Python :

```bash
python --version
```

---

## 🚀 Installation et lancement

### 1. Cloner le dépôt

```bash
git clone https://github.com/penelopeeckhar/projet-tic-tac-toe.git
cd projet-tic-tac-toe
```

### 2. Lancer le jeu

```bash
python "tic tac toe X sql.py"
```

> ⚠️ **Note :** Le nom du fichier contient des espaces. Pensez à bien l'entourer de guillemets dans votre terminal.

Une fenêtre graphique s'ouvre automatiquement — aucune configuration supplémentaire n'est nécessaire.

---

## 🎮 Comment jouer

1. **Choisir un mode** : cliquez sur `Player vs Player` ou `Player vs Computer`.
2. **Entrer les noms** : une boîte de dialogue vous invite à saisir les prénoms des joueurs.
3. **Choisir la difficulté** (mode vs Ordinateur) : `Facile` ou `Difficile`.
4. **Jouer** : cliquez sur une case du plateau pour placer votre symbole (`X` ou `O`).
5. **Gagner** : alignez 3 symboles identiques en ligne, colonne ou diagonale.
6. **Recommencer** : cliquez sur `Recommencer le jeu` pour relancer une partie.

### Raccourcis de l'interface

| Bouton | Action |
|---|---|
| `Player vs Player` | Lance une partie à deux joueurs humains |
| `Player vs Computer` | Lance une partie contre l'IA |
| `Facile` | IA avec coups aléatoires |
| `Difficile` | IA avec stratégie (attaque + défense) |
| `Afficher les Joueurs` | Affiche tous les joueurs enregistrés en base |
| `Supprimer l'Historique` | Supprime toutes les données de la base |
| `Recommencer le jeu` | Réinitialise le plateau |

---

## 🗂️ Structure du code

Le projet est contenu dans un seul fichier Python organisé autour de la classe `TicTacToe` :

```
projet-tic-tac-toe/
│
└── tic tac toe X sql.py      # Fichier principal (interface + logique + BDD)
```

### Principales méthodes de la classe `TicTacToe`

| Méthode | Rôle |
|---|---|
| `__init__()` | Initialise la fenêtre, la BDD, le plateau et les scores |
| `create_table()` | Crée la table SQLite si elle n'existe pas |
| `create_widgets()` | Construit tous les éléments visuels (boutons, grille, labels) |
| `start_pvp()` | Lance le mode joueur contre joueur |
| `start_pvc()` | Lance le mode joueur contre ordinateur |
| `get_player_names()` | Demande et enregistre les noms des joueurs |
| `set_difficulty()` | Définit le niveau de difficulté de l'IA |
| `make_move()` | Gère le coup d'un joueur (humain ou IA) |
| `computer_move()` | Choisit le coup de l'ordinateur selon la difficulté |
| `smart_move()` | IA difficile : essaie de gagner ou de bloquer l'adversaire |
| `check_winner()` | Vérifie si un joueur a aligné 3 symboles |
| `update_scores()` | Met à jour l'affichage du score |
| `update_database_score()` | Met à jour le score dans la BDD après une victoire |
| `reset_game()` | Réinitialise le plateau pour une nouvelle partie |
| `show_player_names()` | Affiche les joueurs depuis la base de données |
| `delete_player_history()` | Supprime tous les enregistrements de la base |

---

## 🗄️ Base de données

Le jeu crée automatiquement un fichier `tictactoe.db` (SQLite) dans le répertoire courant lors du premier lancement.

### Structure de la table `players`

```sql
CREATE TABLE IF NOT EXISTS players (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL,
    difficulty TEXT   NOT NULL,
    score     INTEGER DEFAULT 0
);
```

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant unique auto-incrémenté |
| `name` | TEXT | Prénom du joueur |
| `difficulty` | TEXT | Difficulté choisie (`Facile` / `Difficile`) |
| `score` | INTEGER | Nombre de victoires cumulées |

> Chaque nouvelle session de jeu insère un enregistrement pour chaque joueur. Le score est mis à jour après chaque victoire.

---

## 🎬 Démonstration

👉 [Voir la vidéo de démonstration](https://drive.google.com/file/d/1g1kOLBWBHq7spSMxPQwCcFld0wBmodjY/view?usp=drive_link)

---

## 👤 Auteur

**Pénélope Eckhar**
- GitHub : [@penelopeeckhar](https://github.com/penelopeeckhar)

---

## 📄 Licence

Ce projet est open-source. Libre à vous de le modifier et de l'améliorer !
