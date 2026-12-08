---
description: Optimiser un ajout, le dépôt ou la façon de travailler (tokens, prompts), avec astuces concrètes
argument-hint: [fichier | dossier | session]
---
Cible : $ARGUMENTS (vide = nouveaux ajouts depuis la dernière session + cette session).
1. `python3 ~/ancrage-claude/plugins/ancrage/scripts/check_ajouts.py --all ~/ancrage-claude` puis tailles (`wc -c`) des SKILL.md, agents, commandes ciblés. Lecture ciblée seulement.
2. Pour chaque fichier lourd ou flou : propose un diff qui coupe (description 1 phrase, étapes 1 ligne, détail → references/, mécanique → script). Fichier d'un autre associé → proposer, appliquer seulement avec accord.
3. Session / prompts : relis les demandes de l'associé dans cette session ; donne 3 astuces max, chacune « Au lieu de… → dis… » (ex. donner le fichier plutôt que le décrire, un objectif + un format attendu, une session par sujet).
4. `[1] appliquer [2] choisir [3] rien`. Puis gain estimé en tokens, 1 ligne.
