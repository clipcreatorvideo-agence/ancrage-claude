---
name: session-handoff
description: Compresse l'état complet de la session en un fichier HANDOFF.md ultra-dense avant un /compact ou un changement de session pour économiser jusqu'à 85% de tokens.
---
# Protocole de Relais de Session (Session Handoff)
Lorsque l'utilisateur demande un relais, un résumé de fin de session ou avant une compaction de contexte, génère ou mets à jour `.claude/HANDOFF.md` avec exactement ces 5 sections ultra-concises (puces courtes, chemins exacts, zéro blabla) :
1. **Objectif actif** (1 phrase)
2. **État & Fichiers modifiés** (`chemin/fichier:lignes` + statut)
3. **Décisions techniques verrouillées** (ce qu'il ne faut plus remettre en question)
4. **Problèmes connus / Pièges évités**
5. **Prochaine action immédiate** (la commande ou modification exacte à faire au redémarrage)
