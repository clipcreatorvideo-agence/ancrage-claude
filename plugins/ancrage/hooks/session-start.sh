#!/bin/bash
# 1) Prépare le dossier de données local (jamais versionné). 2) Met les scripts à jour. 3) Injecte le CLAUDE.md commun. 4) Mise à jour du plugin 1x/jour.
ROOT="${CLAUDE_PLUGIN_ROOT:?}"; H="${ANCRAGE_HOME:-$HOME/.claude/ancrage}"
mkdir -p "$H/scripts" "$H/brouillons"
[ -f "$H/state.json" ] || cp "$ROOT/templates/state.json" "$H/state.json"
[ -f "$H/prospects-partenaires.md" ] || cp "$ROOT/templates/prospects-partenaires.md" "$H/"
cp "$ROOT/scripts/ancrage_cli.py" "$ROOT/scripts/lint_draft.py" "$H/scripts/" 2>/dev/null
STAMP="$H/.derniere-maj"
if [ -z "$(find "$STAMP" -mtime -1 2>/dev/null)" ]; then
  touch "$STAMP"
  CL=$(command -v claude || ls "$HOME"/.local/bin/claude 2>/dev/null | head -1)
  [ -n "$CL" ] && ( "$CL" plugin marketplace update ancrage-studio && "$CL" plugin update ancrage@ancrage-studio ) >/dev/null 2>&1 &
fi
cat "$ROOT/CLAUDE.md"
