---
description: Transformer une demande floue en plan court avant d'agir (projet, tournage, prospection)
argument-hint: <objectif>
---
Objectif : $ARGUMENTS

1. Si une info critique manque : UNE question fermée `[1] [2] [3]`, puis stop.
2. Sinon, plan de 3 à 7 étapes vérifiables (chacune avec son critère « fini quand… »), dans le gestionnaire de tâches.
3. Repère les étapes indépendantes : délègue la lecture large à `lecteur`, la navigation à `chrome-worker`, en parallèle.
4. Exécute, vérifie chaque étape (`verification-before-completion`), fais relire le livrable final par `relecteur`.
