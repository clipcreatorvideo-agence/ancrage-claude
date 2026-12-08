---
description: Déposer les fichiers de la tâche en cours sur le Drive Ancrage Studio
argument-hint: [fichier ou dossier client]
---
Cible : $ARGUMENTS (sinon : les fichiers produits ou modifiés dans cette session).
1. Liste les fichiers concernés (chemins, taille). Rien de plus de 1 Go.
2. Propose le dossier : `Ancrage Studio/Clients/<client>`, `Admin` ou `Archives` (racine id 1utgK-Hj-ahCmsWnsGr5igXY20gJlS8vn). Vérifie qu'il existe avec le connecteur Drive ; sinon propose de le créer.
3. `[1] déposer [2] autre dossier [3] annuler`. Sur [1] : `create_file` pour chaque fichier, puis donne les liens.
Dossiers : `Clients/<client>` (projets, rendus ; créer le dossier client s'il manque), `Admin` (devis, compta, PV), `Archives`. Connecteur absent → donner le chemin exact. Rushs > 1 Go : indiquer le dossier, ne pas uploader.
Jamais de suppression, de déplacement ni de partage sans accord.
