# Kit de démarrage Claude — Ancrage Studio

Pour bien démarrer en 20 minutes. Fais les étapes dans l'ordre.

## 1. Installer le Claude commun (5 min)
Ouvre Claude (onglet **Code**), colle le prompt d'installation que Matéo t'a envoyé. Ensuite, redémarre Claude et tape `/ancrage:point` : si tu as un point du jour, c'est bon.

## 2. Brancher tes outils (5 min) — obligatoire
Le plus simple : tape `/ancrage:connecteurs`, Claude vérifie ce qui manque et te guide écran par écran. Sinon, à la main :
Dans l'app Claude : **Réglages → Connecteurs**, active :
| Connecteur | Pour quoi |
|---|---|
| Google Drive | ranger le Drive Ancrage, retrouver un fichier, un contrat, une sélection photo |
| Gmail | trier les demandes de couples, préparer des brouillons de réponse |
| Google Agenda | dates de mariage, tournages, rendez-vous couples |
| Claude in Chrome (extension) | Mariages.net, Facebook, Instagram, Google Business : Claude agit dans ton navigateur |

Claude ne t'envoie rien et n'achète rien sans ton accord. Tu tapes toi-même tes mots de passe et tes codes.

## 2 bis. Les sous-sessions (important)
- Une **session**, c'est une conversation avec Claude. Plus elle est longue, plus chaque message coûte cher.
- Donc : **chaque nouveau travail part tout seul dans une nouvelle session** (une « sous-session »). Claude l'ouvre pour toi et te dit où la trouver : dans la liste à gauche de l'app.
- Tu cliques dessus pour suivre ou parler au travail en cours ; ta session principale « Ancrage Studio : vision 2028 » reste propre.
- Tu veux vraiment rester dans la même session ? Dis : « non je veux absolument pas ».

## 3. Ce que tu peux lui demander dès maintenant
- « Réponds à cette demande Mariages.net » (colle le message) → réponse au modèle validé, contrôlée.
- « Analyse ce mail, c'est un lead ? » → fiche couple : date, lieu, prestation.
- « Fais-moi un plan pour le tournage du 14 juin » → `/ancrage:plan`.
- « Fais une bannière Instagram pour l'été 2027 » → skill `banner-design`.
- « Écris le texte de présentation pour notre site » → skill `write`.
- « Fais une présentation de nos formules pour un rendez-vous couple » → skill `slides`.
- « Trouve 10 wedding planners en Touraine » → skill `research` (aucun contact sans accord).
- « J'ai une idée de nouvelle offre, challenge-la » → skill `grilling`.
- Fichiers Word, Excel, PowerPoint, PDF : demande-le simplement, Claude sait les lire et les créer.

## 4. Les 4 commandes à retenir
| Commande | Quand |
|---|---|
| `/ancrage:point` | chaque matin |
| `/ancrage:plan <objectif>` | toute tâche de plus de 3 étapes |
| `/ancrage:partager <changement>` | améliorer le Claude des trois |
| `/ancrage:relais` | session longue, ou pour passer la main |

## 5. Bien parler à Claude (et payer moins de tokens)
- Une demande = un objectif clair + le résultat attendu. Ex. : « Réponds à ce couple, 10 lignes max, sans prix. »
- Donne le fichier ou le lien plutôt que de tout décrire.
- Une nouvelle session par sujet. Session qui s'allonge → `/ancrage:relais` puis `/compact`.
- Quand Claude propose `[1] [2] [3]`, réponds juste le chiffre.
- Il se trompe ? Dis ce qui ne va pas en une phrase : il corrige. Deux fois la même erreur → nouvelle session.
- Mode de permission : laisse « Demander » au début ; passe en « Auto » quand tu es à l'aise.

## 6. Améliorer le kit pour tout le monde
Tu trouves une meilleure façon de faire ? `/ancrage:partager <ta règle ou ton idée de skill>`. Matéo et Marius l'ont à leur session suivante.

## 7. Option : mémoire longue
Le plugin `claude-mem` (celui de Matéo) fait retenir à Claude tes sessions passées. Facultatif, à installer seulement quand les bases sont prises : `/plugin marketplace add thedotmack/claude-mem` puis `/plugin install claude-mem@thedotmack`.
