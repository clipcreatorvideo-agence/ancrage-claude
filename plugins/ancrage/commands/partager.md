---
description: Modifier le Claude commun des trois associés (règle, skill, agent)
argument-hint: <ce qu'il faut changer>
---
Changement demandé : $ARGUMENTS

1. Repère le fichier concerné dans `~/ancrage-claude/plugins/ancrage/` (`rg` d'abord, lecture ciblée ensuite). Jamais dans `~/.claude/plugins/cache`.
2. Montre le diff prévu en quelques lignes et demande `[1] valider [2] modifier [3] annuler`.
3. Sur [1] : applique. Nouveau skill → suis le skill `writing-skills`, format `skills/<nom>/SKILL.md`. Le hook pousse tout seul ; ne fais pas de git toi-même.
4. Vérifie qu'aucun mot de passe, token, e-mail perso ou donnée de couple n'est dans le diff.
Réponse finale : une ligne « Partagé : … (actif chez les autres à leur prochaine session) ».
