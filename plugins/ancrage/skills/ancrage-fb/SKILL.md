---
name: ancrage-fb
description: Publier l'annonce Ancrage Studio dans un groupe Facebook mariage, rejoindre un groupe ou y repérer des couples. Contrôle du jour autorisé, règlement, variante de texte, upload photo unique.
---

# Groupes Facebook — Ancrage Studio (profil perso de l'associé qui poste)

## Avant tout post
1. `python3 ~/.claude/ancrage/scripts/ancrage_cli.py can-post-fb "<nom exact ou id du groupe>"` → si `ok:false`, ne pas poster, rapporter la raison.
2. Groupe sans règlement lu (`promo_autorisee: null`) : lire /about et les règles, mettre à jour state.json. Promotion interdite → ne jamais poster d'annonce ; seulement répondre à un couple qui demande un photographe, avec accord de l'associé.
3. Vérifier que Facebook est sur le profil perso de l'associé qui poste (pas la page Ancrage Studio) ; chaque associé suit ses propres groupes dans son state.json.

## Texte (varier, ne jamais reposter une variante déjà dans `variantes_deja`)
Base validée :
Bonjour à tous,
Avec mes deux associés, on a monté Ancrage Studio à Angers : on photographie et on filme les mariages, avec une seule équipe et un seul style, des préparatifs à la soirée.
Notre façon de travailler est naturelle et discrète : on capte les moments tels qu'ils se passent, sans longues séances de pose. Vous recevez un premier aperçu de vos photos sous 48 heures, et on filme aussi au drone.
On se déplace en Pays de la Loire, en Touraine et en Bretagne : Angers, Nantes, Le Mans, Saumur, Tours, la Vendée, Rennes, Vannes.
Si vous vous mariez en 2027, écrivez-moi en message privé avec votre date et votre lieu. Je vous réponds moi-même et je vous prépare un devis adapté.
Variantes : adapter seulement la phrase de zone au groupe (« On se déplace en … »). Interdit : « on vient régulièrement », lieux, prix, emoji.

## Photos : UN SEUL upload, strict
- Fichiers : `…/scratch-…/photos-selection/gbp-07.jpg, gbp-09.jpg, gbp-08.jpg, gbp-10.jpg, gbp-21.jpg` (l'outil file_upload refuse ~/.claude).
- Ouvrir le composer, taper le texte, puis UN appel `file_upload` sur l'input file du dialogue « Créer une publication ».
- L'aperçu peut ne pas s'afficher : NE JAMAIS ré-uploader (incident 07/12 : 12 photos au lieu de 5). Attendre 8 s, publier.
- Après publication : ouvrir `/groups/<id>/my_pending_content` ou le post, compter les photos. Doublons → « Modifier la publication » → « Tout modifier » → retirer.

## Après
`ancrage_cli.py mark-fb-post "<groupe>" <variante> --statut publie|attente_admin`.
Jours imposés : Vendée = mardi ; Bretagne = lun/mer/ven (déjà dans state.json).
