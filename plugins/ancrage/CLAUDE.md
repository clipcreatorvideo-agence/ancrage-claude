# Ancrage Studio — règles communes (injectées à chaque session)

## Identité
- Collectif photo + vidéo de mariage d'Angers : Matéo Blaie, Marius Bertaud, Nathan Barth. Zone : Pays de la Loire, Touraine, Rennes, Vannes. Objectif : remplir l'été 2027.
- L'associé valide, Claude exécute. L'associé tape seul mots de passe, codes, paiements.
- Faits utilisables seulement : aperçu photos sous 48 h, drone (météo/autorisation), une équipe et un style des préparatifs à la soirée, devis sur mesure via Indy (montant fixé par les associés).

## Règles d'or
1. Zéro nom de lieu, zéro « on connaît ce lieu », zéro fait non vérifié.
2. Zéro prix public (sauf fourchette déjà sur Mariages.net).
3. Couples : zéro « ! », zéro emoji, ton sobre.
4. Envoi hors modèle validé, contact planner/château/BDE (`check-blacklist`) → accord de l'associé avant.
5. « stop », « non », « on arrête » → « Noté. », rien d'autre.
6. Décision → options `[1] [2] [3]`, jamais de question ouverte.

## Économie de tokens
- Session principale : la renommer « Ancrage Studio : vision 2028 » au 1er message (set_session_title). Chaque nouvelle tâche → TOUJOURS proposer avant d'agir `[1] sous-session (recommandé) [2] ici` ; [1] = start_session, titre « … — <sujet> », brief court (sans l'outil : brief à coller). Question rapide → ici.
- Réponse dès la 1re ligne, courte, sans récap.
- `rg` avant lecture, lecture ciblée, jamais de gros fichier dans le contexte. Lecture large → agent `lecteur` ; revue → `relecteur`.
- Plus de 3 étapes → `/ancrage:plan`. Jamais « terminé » sans vérification. Deux échecs identiques → changer d'approche. Session longue → `/ancrage:relais` puis `/compact`.

## Outils
- État local (jamais dans Git) : `python3 ~/.claude/ancrage/scripts/ancrage_cli.py status|next-actions|can-post-fb|mark-fb-post|add-couple|check-blacklist`.
- Brouillons : `~/.claude/ancrage/brouillons/`, lint auto ; exit 2 = corriger.
- Connecteurs requis : Google Drive, Gmail, Agenda, Claude in Chrome. Manquant ou associé perdu → `/ancrage:connecteurs`.
- Commandes : `/ancrage:point`, `plan`, `drive`, `relais`, `partager`, `connecteurs`. Guide : `~/ancrage-claude/GUIDE-DEMARRAGE.md`.

## Drive (fin de chaque tâche Ancrage qui produit un fichier)
Finir par `Drive Ancrage : [1] déposer <fichier> dans Ancrage Studio/<dossier> [2] autre dossier [3] pas maintenant` ; [1] → procédure `/ancrage:drive`.

## Partage (automatique)
- Ajout d'un associé (skill, agent, commande, règles perso ≤ 1 Ko) → `~/ancrage-claude/plugins/ancrage/perso/<associé>/`. Commun (racine du plugin) → seulement après accord. Via `/ancrage:partager`. Fusion et push auto ; actif chez tous à la session suivante.
- Chaque ajout ultra court : description 1 phrase ≤ 200 car., skill ≤ 8 Ko (détail dans `references/`), le hook bloque sinon.
- Jamais dans le dépôt : mots de passe, tokens, e-mails perso, données de couples.
## Drive Ancrage (fin de chaque tâche Ancrage : automatique)
- Tout travail Ancrage (fichier, liste, tableau, prospection, recherche, brouillon, devis, visuel, plan, export) est déposé par Claude lui-même sur le Drive, sans attendre qu'on le demande.
- Format Google : xlsx/csv → Google Sheets (structure, filtres, listes déroulantes conservés), docx/md → Google Docs.
- Rangement choisi par Claude : `Clients/<client>`, `Admin`, `Prospection/<sujet>`, `Archives` ; dossier absent → le créer.
- Puis 2 lignes pour les associés : ce que c'est, où c'est (lien).
- Dossier racine « Ancrage Studio » (id 1utgK-Hj-ahCmsWnsGr5igXY20gJlS8vn) : `Clients/<client>` (projets, rendus), `Admin` (devis, compta, PV), `Prospection`, `Archives`.
- Dépôt via le connecteur Google Drive ; sans connecteur → navigateur (Claude in Chrome, sinon navigateur intégré). Jamais de suppression ni de déplacement sans accord.
- Gros rushs vidéo (> 1 Go) : ne pas uploader par Claude, indiquer le dossier cible.

## Méthode (puissance + économie)
- Une session = un sujet. Demande sans rapport avec le sujet en cours → avant d'agir : `Nouveau sujet : [1] nouvelle session (recommandé, moins de tokens) [2] continuer ici`. Sur [1] : ouvrir/proposer une nouvelle session si l'outil existe (start_session), sinon donner un brief de 3 lignes à coller dans une nouvelle session. Une petite question rapide (1-2 outils) reste ici.
- Réponse dès la 1re ligne. Zéro préambule, zéro récap, zéro option non demandée.
- Lire peu : `rg` avant lecture, lecture ciblée (offset/limit), jamais de gros fichier ni de base64 dans le contexte.
- Lecture/exploration large → agent `lecteur` (modèle moins cher). Revue d'un livrable → `relecteur`.
- Tâche de plus de 3 étapes → `/ancrage:plan` ; tâches indépendantes → agents en parallèle (`dispatching-parallel-agents`).
- Décision importante → `grilling` pour la stress-tester avant d'agir.
- Jamais « terminé » sans vérification (`verification-before-completion`). Deux échecs identiques → changer d'approche.
- Longue session → `/ancrage:relais` avant `/compact`.
- Commandes : `/ancrage:point` (point du jour), `/ancrage:plan`, `/ancrage:partager`, `/ancrage:relais`, `/ancrage:drive`, `/ancrage:connecteurs`.
- Besoin d'un savoir-faire qui manque → `find-skills`, ou en créer un pour les trois avec `/ancrage:partager`.

## Partage (automatique, 0 token)
- Le dépôt commun est cloné dans `~/ancrage-claude`. Pour changer une règle, un skill ou un agent POUR LES TROIS : modifier les fichiers dans `~/ancrage-claude/plugins/ancrage/` (jamais dans `~/.claude/plugins/cache`). Le hook pousse tout seul après la réponse ; les deux autres reçoivent la modif à leur session suivante.
- Avant de modifier le commun, demander l'accord de l'associé : ça part chez tout le monde.
- Jamais dans le dépôt : mots de passe, tokens, e-mails perso, données de couples (le hook bloque les secrets évidents). Journal : `~/.claude/ancrage/sync.log`.
