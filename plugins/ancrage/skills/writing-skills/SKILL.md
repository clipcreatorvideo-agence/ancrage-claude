---
name: writing-skills
description: "Créer ou modifier un skill, un agent ou une commande pour le Claude commun Ancrage (via /ancrage:partager), au format le plus économe."
---
# Écrire un skill économe

**Où** : `~/ancrage-claude/plugins/ancrage/perso/<associé>/skills/<associé>-<nom>/SKILL.md` (commun : `skills/<nom>/`, avec accord).

**Format**
```
---
name: <associé>-<nom>
description: "<quoi> + <quand l'utiliser>, 1 phrase ≤ 200 car."
---
# Titre
Étapes numérotées, impératives, 1 ligne chacune.
```

**Règles tokens** (le hook bloque au-delà)
- La description est lue à CHAQUE session : 1 phrase, mots que l'associé dirait (« répondre à un couple », « devis »).
- Corps ≤ 8 Ko, idéalement < 2 Ko. Détails, exemples, modèles → `references/<x>.md`, cité par son chemin et lu seulement si besoin.
- Pas de théorie, pas de « pourquoi » long, pas de répétition du CLAUDE.md commun.
- Scripts plutôt que longues instructions quand c'est mécanique (`scripts/<x>.py`, appel en 1 ligne).
- Agent : `agents/<nom>.md` avec `name`, `description`, `tools` minimal, `model: haiku` ou `sonnet` si la tâche est simple.
- Commande : `commands/<nom>.md`, `description`, `$ARGUMENTS`, ≤ 3 Ko.

**Test** : demander une tâche qui doit déclencher le skill dans une nouvelle session ; il doit se charger seul et suffire.
