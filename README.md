# 🌍 EasyMap : Visualisation Géospatiale Interactive

## 🔗 Démo Interactive
[![Aperçu de la carte](docs/screenshot.png)](https://neezynj.github.io/EasyMapWebsite/)
*Cliquez sur l'image pour ouvrir la carte interactive*

## 📌 Présentation du projet
Ce projet a été réalisé dans le cadre de ma formation en **BUT Science des Données (Parcours EMS)**. L'objectif est de fournir une interface interactive permettant de cartographier et d'analyser des points d'intérêt (POI) de manière dynamique.

Ce travail met en avant des compétences en **Data Engineering** (structuration et externalisation des données) et en **Data Visualization**.

## 🚀 Fonctionnalités
- **Carte Interactive** : Rendu dynamique via Leaflet.js.
- **Architecture Pro** : Séparation stricte entre le moteur de rendu (Python) et les données (JSON).
- **Interface Riche** : Inclusion d'une mini-map, d'une légende automatique et d'une boussole.
- **Anonymisation** : Système conçu pour traiter des données réelles ou fictives de manière sécurisée.

## 🛠 Stack Technique
- **Langage** : ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
- **Librairies** : `Folium`, `Jinja2`, `Branca`
- **Données** : JSON (Geo-encoding)

## 📂 Structure du Projet
```bash
├── data/               # Données source (places.json)
├── src/                # Script Python de génération (main.py)
├── output/             # Rendu HTML final
├── requirements.txt    # Dépendances du projet
└── README.md           # Documentation