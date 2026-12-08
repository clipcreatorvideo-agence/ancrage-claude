# Ancrage Studio — Claude commun

Plugin Claude Code partagé par Matéo, Marius et Nathan : mêmes règles, mêmes skills, mêmes agents. Quand l'un pousse une modif, les Claude des deux autres la récupèrent tout seuls (au plus tard le lendemain).

## Installation (3 étapes)

1. **Accès GitHub** : accepte l'invitation au dépôt reçue par mail, puis dans un terminal :
   ```bash
   gh auth login
   ```
2. **Dans Claude Code**, tape ces deux commandes :
   ```
   /plugin marketplace add clipcreatorvideo-agence/ancrage-claude
   /plugin install ancrage@ancrage-studio
   ```
3. **Redémarre Claude Code**, puis demande : `état Ancrage`. Claude doit répondre avec le statut du collectif.

## Ce que ton Claude sait faire ensuite
| Demande | Ce qui s'active |
|---|---|
| « Réponds à ce couple » | skill `ancrage-couples` + linter (lieu, prix, `!`, emoji bloqués) |
| « Poste dans ce groupe Facebook » | skill `ancrage-fb` (jour autorisé, règlement, un seul upload) |
| « Mets à jour Mariages.net / Google / Leboncoin » | skill `ancrage-annuaires` |
| « Analyse ce mail » | agent `lead-triager` → fiche lead JSON |
| Action navigateur | agent `chrome-worker`, contexte isolé |
| Idée, identité visuelle, recherche | `brainstorming`, `brand`, `research` |

## Mettre à jour pour tout le monde
Modifie un fichier dans `plugins/ancrage/`, puis :
```bash
git add -A && git commit -m "ce qui change" && git push
```
Les autres reçoivent la mise à jour à leur prochaine session (vérif 1x/jour). Pour forcer : `/plugin marketplace update ancrage-studio`.

## Ce qui reste sur chaque machine (jamais dans Git)
`~/.claude/ancrage/` : `state.json` (couples, groupes FB de chacun), brouillons. Le plugin le crée au premier lancement.
Jamais dans le dépôt : mots de passe, tokens, e-mails perso, données de couples.
