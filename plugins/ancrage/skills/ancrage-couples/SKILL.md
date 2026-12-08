---
name: ancrage-couples
description: Rédiger ou relire une réponse à un couple pour Ancrage Studio (Mariages.net, Leboncoin, mail, message privé). Modèle validé, ton sobre, contrôle lint_draft obligatoire.
---

# Réponse à un couple — Ancrage Studio

## Procédure
1. Récupérer les infos du couple (prénoms, date, prestations déjà précisées) : `python3 ~/.claude/ancrage/scripts/ancrage_cli.py status`, ou le subagent `lead-triager` pour un mail brut. Nouveau couple : `ancrage_cli.py add-couple <id> <canal> "<prénoms>" --date-mariage AAAA-MM-JJ --lieu "<lieu>"` (le lieu est stocké pour le linter, JAMAIS écrit dans la réponse).
2. Écrire le brouillon dans `~/.claude/ancrage/brouillons/<id>.md` (suite d'échange : `<id>-suite.md`) en partant du modèle ci-dessous.
3. Lancer `python3 ~/.claude/ancrage/scripts/lint_draft.py --type couple --couple-id <id> <fichier>`. Exit 2 → corriger et relancer jusqu'à exit 0. Le hook le relance à chaque Write/Edit.
4. Présenter le brouillon à l'associé. Envoi seulement sur son accord explicite.

## Modèle validé (première réponse)
Bonjour [Prénom(s)],

Merci pour votre demande[, et toutes nos excuses pour ce délai de réponse — seulement si la demande a plus de 48 h].

Ancrage Studio est un collectif de trois photographes et vidéastes basé à Angers. Nous serions ravis de vous accompagner pour votre mariage du [date au format « 22 mai 2027 », jour et année en chiffres].

Notre approche est naturelle et discrète : nous privilégions les moments vécus plutôt que les longues séances de pose. Vous recevez un premier aperçu de vos photos sous 48 heures, et nous proposons également des prises de vue au drone.

Chaque devis est établi sur mesure. Afin de vous faire une proposition adaptée, pourriez-vous nous préciser :
– la ou les prestations souhaitées (photo, vidéo ou les deux)
– les moments à couvrir (préparatifs, cérémonie, cocktail, soirée)
– le nombre approximatif d'invités

Nous serons heureux de vous faire parvenir une sélection plus complète de nos mariages, et d'échanger avec vous par téléphone si vous le souhaitez. Vous pouvez également découvrir notre travail sur Instagram : @ancragestudio.

Bien cordialement,
[Prénom Nom de l'associé qui répond]
Ancrage Studio

Variante : si le couple a déjà précisé prestations et horaires, remplacer le paragraphe « Chaque devis… » par une seule question sur ce qui manque (souvent le nombre d'invités).

## Interdits (contrôlés par le linter)
Nom de lieu, « on connaît », prénom d'un autre couple, prix/tarif chiffré, « ! », emoji, « régulièrement », « nous serons 3 sur place ». Date passée → ne pas répondre, marquer `ignore_date_passee`.
Devis : jamais envoyé sans montant fixé par les associés (Indy).
