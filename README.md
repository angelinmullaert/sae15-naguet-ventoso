# sae15-naguet-ventoso
README de la SAE 15 - Données

Ce projet a été réalisé dans le cadre de la SAE 15 : Traiter des données. Il consiste en une chaîne complète de traitement de données : de la collecte automatisée (Web Scraping) à l'analyse statistique, en passant par le nettoyage et la simplification des informations brutes.

L'objectif est de surveiller en temps réel et d'analyser l'occupation des parkings de la métropole de Montpellier via leurs flux Open Data.

Objectifs principaux :
Collecter : Mise en place de scripts pour récupérer les données via HTTP.
Traiter : Parsing de fichiers XML et vérification de la consistance des données.
Analyser : Calculs statistiques (Moyenne, Écart type) pour évaluer la dispersion et l'évolution temporelle.
Présenter : Affichage simplifié des disponibilités pour l'utilisateur final.

Le projet est développé en Python  et s'appuie sur les librairies suivantes :
requests : Pour l'envoi de requêtes HTTP et la récupération des données brutes.
lxml : Pour le parsing et l'extraction de données structurées depuis le format XML.
time : Pour la gestion de la temporalité et l'automatisation des requêtes périodiques.

Les données proviennent de l'Open Data de Montpellier Méditerranée Métropole.
Source : data.montpellier3m.fr
Format : Fichiers XML mis à jour en temps réel.
Données traitées : Statut des parkings, places libres, places totales, horodatage.


[Ventoso Angelin et Naguet Gabriel] - Étudiants en R&T1

Projet réalisé dans le cadre du module SAE 15 encadré par S. Druon et Y. Haddab.
