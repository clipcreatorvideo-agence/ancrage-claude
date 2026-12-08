# Ancrage Studio — Claude commun

Plugin Claude Code partagé par Matéo, Marius et Nathan : mêmes règles, mêmes skills, mêmes agents. Quand l'un pousse une modif, les Claude des deux autres la récupèrent tout seuls (au plus tard le lendemain).

**Nouveau ? Lis [GUIDE-DEMARRAGE.md](GUIDE-DEMARRAGE.md).**

## Prérequis
Connecteurs **Google Drive, Gmail, Google Agenda** et extension **Claude in Chrome** obligatoires. Perdu ? Tape `/ancrage:connecteurs` : Claude te guide pas à pas.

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

## Commandes
| Commande | Effet |
|---|---|
| `/ancrage:point` | Point du jour en 5 lignes + meilleure action |
| `/ancrage:plan <objectif>` | Plan court vérifiable, agents en parallèle, relecture finale |
| `/ancrage:partager <changement>` | Modifie le Claude commun des trois (avec validation) |
| `/ancrage:drive` | Dépose les fichiers de la tâche sur le Drive Ancrage |
| `/ancrage:relais` | Sauvegarde la session (avant `/compact` ou pour passer la main) |

Économie de tokens : règles de méthode injectées à chaque session, lecture large déléguée à `lecteur` (modèle moins cher), skills chargés seulement quand ils servent.

## Synchronisation automatique (0 token)
- **Début de session** : le dépôt est cloné/mis à jour dans `~/ancrage-claude`, et le plugin se met à jour.
- **Après chaque réponse de Claude** : si quelque chose a changé dans `~/ancrage-claude`, c'est commit + push tout seul ; sinon, vérification des nouveautés toutes les 10 min.
- Pour changer une règle ou un skill pour les trois : dis à ton Claude « modifie le Claude commun : … ». Il édite `~/ancrage-claude/plugins/ancrage/`, le reste est automatique. Les deux autres l'ont à leur session suivante.
- Sécurité : un push contenant un token ou un mot de passe est bloqué. Journal : `~/.claude/ancrage/sync.log`.

## Ce qui reste sur chaque machine (jamais dans Git)
`~/.claude/ancrage/` : `state.json` (couples, groupes FB de chacun), brouillons. Le plugin le crée au premier lancement.
Jamais dans le dépôt : mots de passe, tokens, e-mails perso, données de couples.
