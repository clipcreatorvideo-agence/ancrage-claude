---
name: token-hygiene
description: Règles strictes d'économie de tokens appliquées automatiquement à toute exploration de code, lecture de fichiers, recherche ou exécution de commandes.
---
# Protocole d'Économie de Tokens
1. **Zéro lecture aveugle** : Ne lis JAMAIS un fichier entier de plus de 150 lignes sans avoir d'abord localisé les lignes exactes avec `rg` (ripgrep) ou `git grep`. Utilise ensuite `Read` avec `offset` et `limit`.
2. **Filtrage des sorties CLI** : Pour les logs de tests, builds ou diffs volumineux, filtre immédiatement (`| head -n 50`, `| tail -n 50`, ou flags `--quiet` / `--oneline`) afin de ne jamais saturer le contexte.
3. **Délégation aux sous-agents** : Dès qu'une recherche explore plus de 3 fichiers ou nécessite une investigation large, délègue à un sous-agent (`Task`) qui ne te renverra qu'une synthèse factuelle de moins de 200 mots.
4. **Réponses chirurgicales** : Va droit au but, pas de paraphrases ni de répétition du code déjà présent dans le fichier.
