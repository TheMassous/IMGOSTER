# 🎨 Color the Calm - Coloriage Magique 🎨

Un jeu de coloriage interactif relaxant conçu pour les enfants, qui encourage la précision, la patience et les mouvements lents.

## ✨ Caractéristiques

- **Coloriage Interactif** : Clique et glisse pour colorier un beau dessin de fleur
- **12 Couleurs Vives** : Palette colorée avec sélection intuitive
- **Feedback Magique** : Des étoiles et effets visuels apparaissent quand tu colories lentement et précisément
- **Sans Stress** : Pas de chronomètre, pas de score d'échec, juste une expérience relaxante
- **Encouragements Doux** : Messages positifs pour guider l'enfant
- **Réinitialisation Facile** : Appuie sur R pour recommencer

## 🎯 Objectifs Pédagogiques

### ✅ Développement de la Motricité Fine
- **Coordination œil-main** : Contrôler la souris pour rester dans les lignes
- **Précision** : Apprendre à colorier sans dépasser les contours
- **Contrôle des mouvements** : Ralentir et maîtriser ses gestes

### ✅ Relaxation et Bien-être
- **Activité calmante** : Le coloriage réduit le stress et l'anxiété
- **Concentration** : Focus sur une tâche apaisante
- **Méditation active** : Les mouvements lents favorisent la pleine conscience
- **Expérience positive** : Pas de compétition, seulement du plaisir

### ✅ Développement de la Patience
- **Récompenses pour la lenteur** : Plus tu colories lentement, plus tu reçois d'étoiles ⭐
- **Apprentissage de l'autocontrôle** : Résister à l'envie d'aller trop vite
- **Satisfaction du travail bien fait** : Fierté d'un coloriage soigné

## 🎮 Comment Jouer

### Étape 1 : Choisir une Couleur
- Clique sur une des **12 couleurs** dans la palette en bas de l'écran
- La couleur sélectionnée brille avec des étincelles dorées ✨

### Étape 2 : Colorier
- **Clique et glisse DOUCEMENT** sur le dessin pour colorier
- Essaie de rester **dans les lignes** pour obtenir plus d'étoiles
- Plus tu colories **lentement**, plus tu reçois de feedback positif

### Système de Feedback

#### ⭐ EXCELLENT (Lent + Précis)
- **Conditions** : Tu colories lentement ET tu restes dans les lignes
- **Récompenses** :
  - Messages magiques : "✨ Magnifique !", "🌟 Parfait !"
  - **Particules dorées** apparaissent
  - **+1 étoile** ajoutée à ton score
  - **+10 points**

#### 🌸 BIEN (Lent mais imprécis)
- **Conditions** : Tu colories lentement mais tu dépasses un peu
- **Récompenses** :
  - Message encourageant : "🌸 Bien !"
  - **Particules bleues** apparaissent
  - **+5 points**

#### ⚠️ DOUCEMENT (Trop rapide)
- **Conditions** : Tu colories trop vite
- **Feedback** : Message doux "⚠️ Doucement !" ou "⚠️ Ralentis !"
- **But** : T'encourager à prendre ton temps

### Étape 3 : Recommencer
- Appuie sur **R** pour réinitialiser le dessin et recommencer
- Appuie sur **ESC** pour quitter

## 🎨 Les Zones à Colorier

Le dessin est une **belle fleur** composée de :
- **8 pétales** colorés autour du centre
- **1 centre** de fleur
- **1 tige** verte
- **2 feuilles** de chaque côté

Chaque zone peut être coloriée avec la couleur de ton choix !

## 🌟 Système de Score

### Tableau de Score (en haut à droite)
- **⭐ Étoiles** : Nombre de fois où tu as colorié PARFAITEMENT (lent + précis)
- **Bien** : Nombre de fois où tu as colorié lentement

Plus tu obtiens d'étoiles, plus tu deviens un expert du coloriage calme ! 🏆

## 💡 Conseils pour Réussir

1. **Prends ton temps** : Il n'y a pas d'urgence, profite du moment
2. **Respire calmement** : Inspire et expire doucement pendant que tu colories
3. **Suis les contours** : Essaie de rester dans les lignes pour les meilleures récompenses
4. **Bouge la souris doucement** : Les mouvements lents et réguliers sont les meilleurs
5. **Expérimente** : Essaie différentes combinaisons de couleurs !

## 🔧 Installation

### Prérequis
- Python 3.8 ou supérieur
- Windows, macOS, ou Linux

### Installation des Dépendances

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install pygame numpy
```

## 🚀 Lancer le Jeu

```bash
python main.py
```

## 📁 Structure du Projet

```
coloration/
├── main.py                # Fichier principal du jeu
├── coloring_page.py       # Gestion de la page et des zones de coloriage
├── feedback_system.py     # Système de feedback et récompenses
├── requirements.txt       # Dépendances Python
└── README.md             # Ce fichier
```

## 🎓 Utilisation Pédagogique

### Pour les Parents et Enseignants

Ce jeu est idéal pour :

1. **Temps calme** : Activité relaxante après l'école ou avant le coucher
2. **Développement de la concentration** : Améliore l'attention et la patience
3. **Gestion des émotions** : Aide à calmer l'anxiété et le stress
4. **Apprentissage autonome** : L'enfant apprend par le feedback positif
5. **Séances de relaxation** : Parfait pour les moments de pleine conscience

### Adaptations Possibles

- Ajouter d'autres dessins (animaux, paysages, personnages)
- Créer des niveaux de difficulté (formes simples → complexes)
- Sauvegarder les créations de l'enfant
- Ajouter une musique relaxante en fond

## 🐛 Dépannage

### Le jeu ne démarre pas
- Vérifie que Python 3.8+ est installé : `python --version`
- Réinstalle les dépendances : `pip install -r requirements.txt`

### Les couleurs ne s'affichent pas bien
- Assure-toi que pygame est bien installé
- Redémarre le jeu

### Le feedback est trop sensible
- Modifie la valeur `self.mouse_speed < 200` dans main.py (ligne ~86)
- Augmente la valeur pour être plus permissif

## 📝 Licence

Ce projet est libre d'utilisation pour des fins éducatives et personnelles.

## 🌈 Crédits

Développé avec ❤️ pour aider les enfants à développer leur créativité, leur patience et leur bien-être à travers le coloriage interactif.

---

**Profite de ton atelier de coloriage magique !** 🎨✨
