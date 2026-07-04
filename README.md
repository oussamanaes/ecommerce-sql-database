# E-commerce SQL Database

## Objectif
Concevoir une base de données relationnelle e-commerce complète et réaliser des analyses métier via des jointures SQL avancées.

## Stack technique
- **MySQL** — conception et gestion de la base de données
- **Python** — création des tables et insertion des données
- **DBeaver** — exécution des requêtes d'analyse

## Modèle de données
5 tables reliées par foreign keys :
- `customers` → `orders` → `order_items` → `products`
- `orders` → `payments`

## Insights clés
- **Electronique** domine avec 4 028$ de CA (73% du total)
- **Ahmed Ben Ali** est le meilleur client avec 1 725$ de dépenses
- Panier moyen global : **686$** par commande
- Février est le mois le plus performant : **2 229$**

## Compétences démontrées
- Conception de schéma relationnel avec clés étrangères
- Jointures multiples sur 3-4 tables
- Agrégations et sous-requêtes
- Analyse métier à partir de données structurées

## Structure
```
Ecommerce_Project/
├── scripts/            # Setup Python + requêtes SQL
└── README.md
```