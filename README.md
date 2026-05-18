# Système de Recommandation de Films — Projet de Fouille de Données

## Présentation

Ce projet a pour objectif de développer un système de recommandation de films basé sur des techniques de fouille de données.  
Deux approches complémentaires sont utilisées :

- **Fouille de données tabulaires** : clustering des utilisateurs selon leurs préférences.
- **Fouille de graphes** : modélisation des interactions utilisateurs–films et analyse réseau.

L’objectif est de comparer ces approches afin de proposer des recommandations pertinentes et interprétables.


# Objectifs

- Appliquer des algorithmes de clustering sur des données de notation.
- Construire des graphes à partir des interactions utilisateurs–films.
- Analyser les graphes (centralité, similarité).
- Générer des recommandations basées sur deux approches différentes.

# Dataset

- **Nom** : MovieLens Small Dataset  
- **Source** : GroupLens Research  

### Fichiers :
- `ratings.csv` : userId, movieId, rating, timestamp  
- `movies.csv` : movieId, title, genres  

### Statistiques :
- 610 utilisateurs  
- 9 724 films  
- 100 836 notations  
- Notes de 0.5 à 5  

---

## Technologies

- Python 3.9+
- pandas
- scikit-learn
- networkx
- matplotlib
- seaborn
- python-louvain
- scipy

---

## Méthodologie

### 1. Préparation des données
- Fusion des datasets
- Nettoyage des données
- Construction d’une matrice utilisateurs × films

### 2. Clustering
- Algorithme : K-Means
- Regroupement des utilisateurs selon leurs comportements
- Évaluation via Silhouette Score
- Recommandation basée sur les moyennes des clusters

### 3. Fouille de graphes
- Graphe biparti utilisateurs–films (rating ≥ 3.5)
- Graphe de similarité entre films (cosine similarity)
- Graphe de similarité entre utilisateurs
- Analyse : centralité de degré et PageRank

### 4. Recommandation par graphe
- Analyse du voisinage utilisateur
- Sélection des films les plus connectés ou populaires
- Recommandation des films non encore vus

---

## Résultats

- Le clustering permet une segmentation simple des utilisateurs.
- Les graphes révèlent des structures de similarité entre films et utilisateurs.
- Les deux approches sont complémentaires :
  - Clustering → simple et rapide
  - Graphe → plus riche et structurel

---

## Exécution du projet

pip install -r requirements.txt



## Acknowledgements

Certains extraits de code ont été générés ou inspirés par des outils d’intelligence artificielle tels que ChatGPT et GitHub Copilot. 
Ces contributions ont été analysées, comprises puis adaptées avant leur intégration dans une démarche personnelle conforme aux exigences académiques.

