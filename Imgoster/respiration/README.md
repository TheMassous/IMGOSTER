# 🌸 La Fleur Magique des Saisons 🌸

Une application Python apaisante et adaptée aux enfants qui encourage la respiration profonde à travers 4 saisons magiques. Les enfants font grandir une plante magique du printemps à l'hiver avec des interactions simples et amusantes !

## ✨ Caractéristiques

- **4 Saisons Progressives** : Printemps → Été → Automne → Hiver
- **Interactions Simples** : Maintenir ESPACE, cliquer sur des objets, attraper des rochers
- **Croissance Progressive** : La plante grandit étape par étape avec des animations douces
- **Mascotte Papillon** : Donne des messages encourageants en français
- **Visuels Apaisants** : Couleurs pastels, animations douces et étincelles magiques
- **Objectifs Clairs** : Boîte d'objectifs colorée pour chaque saison
- **Aucune Compétition** : Pas de score ni de limite de temps - juste une croissance paisible
- **Célébration Finale** : Belle fleur arc-en-ciel avec visage souriant !

## 🎮 Comment Jouer - 4 Étapes Simples

### 🌱 ÉTAPE 1 - PRINTEMPS
- **Action** : Maintiens la touche **ESPACE** pour respirer
- **Effet** : La plante pousse doucement et fait des feuilles
- **Objectif** : Faire grandir 10 feuilles
- **Astuce** : Maintiens le bouton de façon régulière pour une croissance douce

### ☀️ ÉTAPE 2 - ÉTÉ  
- **Action** : Clique sur les **gouttes d'eau bleues** qui apparaissent
- **Action 2** : Déplace le **soleil** vers la plante (clic et glisser)
- **Objectif** : Collecter 5 gouttes d'eau
- **Astuce** : Le soleil doit être proche de la plante pour l'aider à grandir

### 🍂 ÉTAPE 3 - AUTOMNE
- **Action** : Clique **rapidement** sur les **rochers magiques** qui tombent du ciel
- **Effet** : Chaque rocher attrapé fait grandir la plante
- **Objectif** : Attraper 8 rochers magiques
- **Astuce** : Les rochers ont des étincelles colorées - clique dessus avant qu'ils touchent le sol !

### ❄️ ÉTAPE 4 - HIVER
- **Action** : Maintiens la touche **ESPACE** pour le souffle magique final
- **Effet** : La plante fleurit avec une magnifique fleur arc-en-ciel
- **Objectif** : Faire apparaître la fleur magique finale
- **Astuce** : C'est la dernière étape - profite du moment magique !

## 💡 Conseils Supplémentaires

- **Progression** : Regarde la boîte colorée en haut à droite pour voir ton objectif actuel
- **Barre de Progression** : La barre en haut montre combien tu as avancé dans chaque saison
- **Papillon** : Lis les messages du papillon - il te guide et t'encourage !
- **Recommencer** : Appuie sur **R** quand tu as terminé pour recommencer l'aventure
- **Quitter** : Appuie sur **ESC** pour quitter à tout moment

## 🔧 Installation

### Prérequis

- Python 3.8 ou supérieur
- Windows, macOS, ou Linux

### Étapes d'Installation

1. **Clone ou télécharge ce projet** sur ton ordinateur

2. **Ouvre un terminal/invite de commande** dans le dossier du projet

3. **Installe les dépendances:**

```bash
pip install -r requirements.txt
```

Ou installe manuellement:

```bash
pip install pygame numpy
```

## 🚀 Lancer le Jeu

```bash
python main.py
```

Le jeu s'ouvrira dans une fenêtre. Suis les instructions à l'écran pour chaque saison !

## 📁 Structure du Projet

```
Imgoster/
├── main.py              # Fichier principal du jeu avec les 4 saisons
├── plant.py             # Classes pour la plante, gouttes d'eau, soleil, rochers
├── breath_detector.py   # Détection des entrées (clavier/souris)
├── requirements.txt     # Dépendances Python
└── README.md           # Ce fichier
```

## 🎨 Détails des Saisons

### Printemps (Vert) 🌱
- **Couleur dominante** : Vert frais
- **Décorations** : Petites fleurs colorées au sol
- **Mécanisme** : Respiration continue pour faire pousser

### Été (Jaune/Bleu) ☀️
- **Couleur dominante** : Jaune soleil et bleu ciel
- **Décorations** : Nuages souriants qui flottent
- **Mécanisme** : Collecte interactive de gouttes et déplacement du soleil

### Automne (Orange) 🍂
- **Couleur dominante** : Orange automnal
- **Décorations** : Feuilles qui tombent
- **Mécanisme** : Attraper des rochers magiques qui tombent (réflexes)

### Hiver (Bleu Clair) ❄️
- **Couleur dominante** : Bleu glacé
- **Décorations** : Flocons de neige
- **Mécanisme** : Respiration finale pour la floraison arc-en-ciel

## 🌈 La Fleur Finale

Quand tu complètes l'hiver, une magnifique fleur arc-en-ciel apparaît avec :
- 8 pétales colorés (rose, orange, jaune, vert, bleu, violet)
- Un visage souriant au centre
- Des étincelles magiques qui tournent
- Des reflets brillants sur les pétales

## 🐛 Dépannage

### Le jeu ne démarre pas
- Vérifie que Python 3.8+ est installé : `python --version`
- Réinstalle les dépendances : `pip install -r requirements.txt`

### La fenêtre est trop grande/petite
- La résolution est fixée à 1024x768 pixels
- Modifie `screen_width` et `screen_height` dans main.py si nécessaire

### Les rochers tombent trop vite
- Modifie `fall_speed` dans la classe `FallingRock` (plant.py, ligne ~522)
- Diminue la valeur pour les rendre plus lents

## 🎓 Utilisation Pédagogique

Ce jeu est parfait pour :
- **Apprendre la respiration profonde** : Encourage les enfants à respirer calmement
- **Développer la coordination** : Cliquer et attraper des objets en mouvement
- **Comprendre les saisons** : Visualisation ludique du cycle des saisons
- **Renforcer la patience** : Chaque étape demande du temps et de la concentration
- **Réduire le stress** : Activité apaisante sans compétition

## 📝 Licence

Ce projet est libre d'utilisation pour des fins éducatives et personnelles.

## 🤝 Contribution

Les suggestions d'amélioration sont les bienvenues ! N'hésite pas à créer une issue ou une pull request.

## 🌟 Crédits

Développé avec ❤️ pour aider les enfants à apprendre la respiration profonde de façon ludique et apaisante.

---

**Profite bien de ton jardin magique !** 🌸✨
