#!/bin/bash
# 1) Prépare le dossier de données local (jamais versionné). 2) Met les scripts à jour. 3) Sync dépôt (arrière-plan). 4) Injecte le CLAUDE.md commun.
ROOT="${CLAUDE_PLUGIN_ROOT:?}"; H="${ANCRAGE_HOME:-$HOME/.claude/ancrage}"
mkdir -p "$H/scripts" "$H/brouillons"
[ -f "$H/state.json" ] || cp "$ROOT/templates/state.json" "$H/state.json"
[ -f "$H/prospects-partenaires.md" ] || cp "$ROOT/templates/prospects-partenaires.md" "$H/"
cp "$ROOT/scripts/ancrage_cli.py" "$ROOT/scripts/lint_draft.py" "$H/scripts/" 2>/dev/null
( bash "$ROOT/hooks/sync.sh" pull & ) >/dev/null 2>&1
if [ ! -s "$H/associe.txt" ]; then
  case "$(gh api user --jq .login 2>/dev/null)" in
    NathanBarth) echo nathan ;; MariusBertaud) echo marius ;; clipcreatorvideo-agence|matblaie-create) echo mateo ;;
  esac > "$H/associe.txt"
fi
A=$(cat "$H/associe.txt" 2>/dev/null)
R="${ANCRAGE_REPO:-$HOME/ancrage-claude}"; VU=$(cat "$H/.vu-head" 2>/dev/null); NOW=$(git -C "$R" rev-parse HEAD 2>/dev/null)
if [ -n "$VU" ] && [ -n "$NOW" ] && [ "$VU" != "$NOW" ]; then
  N=$(git -C "$R" log --format= --name-only "$VU..$NOW" --author="^(?!$(case "$A" in mateo) echo Mat;; marius) echo Marius;; nathan) echo Nathan;; *) echo ZZZ;; esac))" --perl-regexp 2>/dev/null | grep -E '^plugins/ancrage/.*\.md$' | sort -u | head -5 | tr '\n' ' ')
  [ -n "$N" ] && echo "Nouveaux ajouts des associés : $N→ proposer en 1 ligne de les optimiser (/ancrage:optimise)."
fi
[ -n "$NOW" ] && echo "$NOW" > "$H/.vu-head"
cat "$ROOT/CLAUDE.md"
[ -n "$A" ] && echo "Associé de cette session : $A. Ses ajouts perso : ~/ancrage-claude/plugins/ancrage/perso/$A/." && [ -f "$ROOT/perso/$A/CLAUDE.md" ] && cat "$ROOT/perso/$A/CLAUDE.md"
[ -s "$H/conflits.txt" ] && echo "⚠ Conflit de partage à fusionner (branches : $(tr '\n' ' ' < "$H/conflits.txt")). Proposer : [1] fusionner maintenant via /ancrage:partager [2] plus tard."
