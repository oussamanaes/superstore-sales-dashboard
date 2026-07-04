# Superstore Sales Dashboard

## Objectif
Analyser les ventes d'une entreprise retail américaine pour identifier les tendances, régions et produits les plus rentables.

## Stack technique
- **Python / Pandas** — nettoyage des données
- **MySQL / DBeaver** — analyse SQL
- **Matplotlib / Seaborn** — visualisations
- **Power BI** — dashboard interactif

## Dataset
- Source : Kaggle Superstore Dataset
- Volume : 9 994 lignes, 21 colonnes

## Insights clés
- Chiffre d'affaires total : **2.3M$** avec une marge de **12.5%**
- La région **West** est la plus rentable (marge 14.9%)
- La région **Central** sous-performe malgré un CA élevé (marge 7.9%)
- **Furniture** génère 32% du CA mais seulement 2.5% de marge
- Les remises > 40% causent systématiquement des pertes

## Structure
```
Superstore_Project/
├── data/               # Dataset brut et nettoyé
├── scripts/            # Scripts Python et SQL
├── dashboard/          # Fichier Power BI
└── README.md
```