---
description: Déposer les fichiers de la tâche en cours sur le Drive Ancrage Studio
argument-hint: [fichier ou dossier client]
---
Cible : $ARGUMENTS (sinon : tout ce que la tâche a produit ou modifié : fichier, liste, tableau, prospection, recherche, brouillon, devis, visuel, plan, export).
Automatique : Claude dépose lui-même, sans demander, à la fin de chaque tâche Ancrage.
1. Liste les fichiers (chemins, taille). Rien de plus de 1 Go : rushs → indiquer le dossier, ne pas uploader.
2. Format Google : xlsx/csv → Google Sheets (en-tête figé, filtres, listes déroulantes conservés), docx/md → Google Docs.
3. Range seul dans `Ancrage Studio` (racine id 1utgK-Hj-ahCmsWnsGr5igXY20gJlS8vn) : `Clients/<client>` (projets, rendus), `Admin` (devis, compta, PV), `Prospection/<sujet>`, `Archives`. Dossier absent → le créer.
4. Outil : connecteur Google Drive (`create_file`) ; sans connecteur → navigateur (Claude in Chrome, sinon navigateur intégré) + connecteur Sheets pour remplir.
5. Vérifie le fichier déposé (lignes, colonnes), puis 2 lignes pour les associés : ce que c'est, où c'est (lien).
Jamais de suppression, de déplacement ni de partage sans accord.
