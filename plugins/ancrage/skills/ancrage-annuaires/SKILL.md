---
name: ancrage-annuaires
description: Mettre à jour les fiches Ancrage Studio sur Mariages.net, Google Business Profile, Leboncoin et PagesJaunes, ou lire les demandes Mariages.net.
---

# Annuaires — Ancrage Studio

État : `python3 ~/.claude/ancrage/scripts/ancrage_cli.py status` (bloc `annuaires`).

## Mariages.net
- Demandes : `emp-AdminSolicitudes.php` ; détail : `emp-AdminSolicitudesShow.php?id_solicitud=ID`. Réponse : éditeur « Ecrire un message », bouton « Répondre » (texte via skill `ancrage-couples`, accord de l'associé).
- Galerie : `emp-ModifGaleria.php`. Après tout upload ou modif : cliquer « Enregistrer » (sinon rien n'est gardé). Descriptions : inputs `ficherosDescription[n]`. Suppression : `.app-gallery-delete-item`, poser `window.confirm=()=>true` et `window.alert=()=>{}` avant de cliquer.
- Description de fiche : TinyMCE `tinymce.get('Descripcion')` ; le texte contient des `&nbsp;` → regex `(\s|&nbsp;)+`. Puis « Enregistrer ».
- Fourchette de prix : la garder telle quelle (décision collective).
- Connexion demandée → ne jamais saisir d'identifiant, prévenir l'associé.

## Google Business Profile
- Le dialogue d'édition est dans un iframe. Upload image : créer un `<input type=file>` relais dans la page, `file_upload` dessus, copier les fichiers dans l'input de l'iframe via `contentWindow.DataTransfer`.
- État : 13 zones de service et post « été 2027 » en vérification Google.

## Leboncoin
- Annonce « Photographe & vidéaste mariage - Nantes, Angers, Tours, Rennes » en ligne. Aucun prix.

## PagesJaunes
- À créer. Création de compte = accord de l'associé obligatoire ; il saisit lui-même mot de passe et codes.

## Bark
- Demandes payantes (crédits) : ne rien acheter, signaler à l'associé.
