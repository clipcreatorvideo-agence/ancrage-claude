---
description: Modifier le Claude commun des trois associés (règle, skill, agent)
argument-hint: <ce qu'il faut changer>
---
Changement demandé : $ARGUMENTS

0. `git -C ~/ancrage-claude pull -q` avant toute modif. S'il existe des branches `conflit/*` listées dans `~/.claude/ancrage/conflits.txt` : les fusionner d'abord dans `main` en gardant les deux apports (jamais écraser), montrer le résultat, puis vider la liste et supprimer la branche distante.
1. Ajout perso → `perso/<associé>/skills|agents|commands/` (associé donné au démarrage de session). Modif du commun → racine du plugin. Repère le fichier dans `~/ancrage-claude/plugins/ancrage/` (`rg` d'abord, lecture ciblée ensuite). Jamais dans `~/.claude/plugins/cache`.
2. Montre le diff prévu en quelques lignes et demande `[1] valider [2] modifier [3] annuler`.
3. Sur [1] : applique, au plus court (description 1 phrase, skill ≤ 8 Ko, détail dans references/). Nom de skill perso préfixé `<associé>-`. Nouveau skill → suis le skill `writing-skills`, format `skills/<nom>/SKILL.md`. Le hook pousse tout seul ; ne fais pas de git toi-même.
4. Vérifie qu'aucun mot de passe, token, e-mail perso ou donnée de couple n'est dans le diff.
Réponse finale : une ligne « Partagé : … (actif chez les autres à leur prochaine session) ».
