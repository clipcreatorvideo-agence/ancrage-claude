#!/bin/bash
# Sync dépôt commun, 0 token : "pull" au début de session, "push" après chaque réponse (seulement si modifs).
MODE="$1"; REPO="${ANCRAGE_REPO:-$HOME/ancrage-claude}"; H="${ANCRAGE_HOME:-$HOME/.claude/ancrage}"
URL="https://github.com/clipcreatorvideo-agence/ancrage-claude.git"; LOG="$H/sync.log"; mkdir -p "$H"
log(){ echo "$(date '+%F %T') $MODE $*" >> "$LOG"; }
claude_bin(){ command -v claude || ls "$HOME/.local/bin/claude" 2>/dev/null || ls -t "$HOME"/Library/Application\ Support/Claude/claude-code/*/*/claude.app/Contents/MacOS/claude 2>/dev/null | head -1; }
refresh_plugin(){ CL=$(claude_bin); [ -n "$CL" ] && "$CL" plugin marketplace update ancrage-studio >/dev/null 2>&1 && "$CL" plugin update ancrage@ancrage-studio >/dev/null 2>&1; }
[ -d "$REPO/.git" ] || { git clone -q "$URL" "$REPO" 2>>"$LOG" || { log "clone échoué"; exit 0; }; }
cd "$REPO" || exit 0
L="$H/.sync.lock"; mkdir "$L" 2>/dev/null || { [ -n "$(find "$L" -mmin +5)" ] && rmdir "$L" && mkdir "$L"; } || exit 0; trap 'rmdir "$L"' EXIT
OLD=$(git rev-parse HEAD)
# Jamais d'écrasement : tout changement local est d'abord commité ; un conflit part sur une branche à part.
if [ -n "$(git status --porcelain)" ]; then MODE=push
elif [ "$MODE" = push ]; then [ -n "$(find "$H/.dernier-pull" -mmin -10 2>/dev/null)" ] && exit 0; MODE=pull; fi
python3 "$REPO/plugins/ancrage/scripts/maj_agents.py" 2>/dev/null
[ -n "$(git status --porcelain)" ] && MODE=push
if [ "$MODE" = push ]; then
  git add -A
  if git diff --cached --no-color | grep -qiE '^\+.*(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|password *[:=]|mot de passe *:|BEGIN [A-Z ]*PRIVATE KEY)'; then log "BLOQUÉ : secret détecté, rien poussé"; git reset -q; exit 0; fi
  python3 "$REPO/plugins/ancrage/scripts/check_ajouts.py" --all "$REPO" >"$H/controle.txt" 2>&1 || { log "pas poussé : ajout non optimisé (voir controle.txt)"; git reset -q; exit 0; }
  git commit -qm "auto: $(id -un) $(date '+%F %H:%M')" || exit 0
fi
sauver_conflit(){ # garde le travail local sur une branche, remet main sur la version commune
  git rebase --abort 2>/dev/null; BR="conflit/$(id -un)-$(date +%Y%m%d-%H%M%S)"
  git push -q origin "HEAD:refs/heads/$BR" 2>>"$LOG" && git reset -q --hard origin/main && echo "$BR" >> "$H/conflits.txt" && log "conflit : travail local sauvé sur $BR" || log "conflit : push de la branche échoué, travail gardé en local"
}
touch "$H/.dernier-pull"
for i in 1 2 3; do
  git fetch -q origin 2>>"$LOG" || { log "réseau indisponible"; exit 0; }
  # fusion toujours : .md/.txt = union des deux versions ; ailleurs, même ligne = version locale gagne ; dernier recours = branche conflit/*
  git rebase -q -X theirs origin/main >/dev/null 2>>"$LOG" || { sauver_conflit; break; }
  [ "$MODE" = pull ] && break
  [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] && break
  git push -q origin HEAD:main 2>>"$LOG" && { log "poussé $(git rev-parse --short HEAD)"; break; }
  sleep $((i*2))
done
[ "$(git rev-parse HEAD)" != "$OLD" ] && refresh_plugin && log "plugin à jour $(git rev-parse --short HEAD)"
exit 0
