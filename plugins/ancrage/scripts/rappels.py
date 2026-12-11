#!/usr/bin/env python3
"""Hook UserPromptSubmit : rappel sous-session (~30 tokens) à chaque message. Rappel /relais+/clear au 25e message ; rappel reformulation si message très court et vague."""
import json, os, re, sys, pathlib
try: d = json.load(sys.stdin)
except Exception: sys.exit(0)
H = pathlib.Path(os.path.expanduser(os.environ.get("ANCRAGE_HOME", "~/.claude/ancrage"))) / "tours"; H.mkdir(parents=True, exist_ok=True)
sid = re.sub(r"[^\w-]", "", d.get("session_id", "x"))[:64]; f = H / sid
n = int(f.read_text() or 0) + 1 if f.exists() else 1; f.write_text(str(n))
for old in H.iterdir():  # ménage : compteurs de plus de 7 jours
    if old != f and old.stat().st_mtime < __import__("time").time() - 7 * 86400: old.unlink(missing_ok=True)
msg = ["[Ancrage] Si ce message lance un nouveau travail (pas une question rapide) : start_session (initiation user_asked, titre \"Ancrage Studio — <sujet>\") en PREMIER appel, puis 1 ligne à l'associé."]
if n in (25, 50):
    msg.append(f"[Rappel Ancrage] Session longue ({n} messages) : proposer en 1 ligne `/ancrage:relais` puis `/clear`.")
p = (d.get("prompt") or "").strip()
REPONSE = re.compile(r"^(\[?\d\]?|oui|non|ok|okay|go|stop|noté|merci|valide|d'accord|parfait|top|nickel)[\s.!]*$", re.I)
if p and not p.startswith("/") and len(p.split()) < 4 and not REPONSE.match(p):
    msg.append("[Rappel Ancrage] Message très court : s'il est ambigu, proposer « Prompt plus efficace : … » puis l'exécuter.")
if msg: print("\n".join(msg))
