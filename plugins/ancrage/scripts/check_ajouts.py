#!/usr/bin/env python3
"""Garde-fou tokens pour tout ajout au Claude commun.
Hook PostToolUse (stdin JSON) : contrôle le fichier écrit ; exit 2 = Claude doit corriger.  --all : contrôle tout le dépôt (CI)."""
import json, os, re, sys, pathlib
REPO = pathlib.Path(os.path.expanduser(os.environ.get("ANCRAGE_REPO", "~/ancrage-claude"))).resolve()
ANCIENS = set()  # aucune exception
DESC_MAX, SKILL_MAX, MD_MAX, PERSO_CLAUDE_MAX, COMMUN_MAX, FICHIER_MAX = 200, 8000, 3000, 1024, 3072, 300_000
SECRET = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|password\s*[:=]\s*\S{6,})", re.I)

def controle(f, racine):
    err, rel = [], f.relative_to(racine).as_posix()
    if f.stat().st_size > FICHIER_MAX: return [f"{rel} : fichier > 300 Ko, à mettre sur le Drive, pas dans le dépôt"]
    try: t = f.read_text()
    except Exception: return []
    if SECRET.search(t) and f.name != "check_ajouts.py": err.append(f"{rel} : secret probable, à retirer")
    if f.suffix == ".json":
        try: json.loads(t)
        except Exception as e: err.append(f"{rel} : JSON invalide ({e})")
    if f.suffix != ".md": return err
    n = len(t.encode()); parts = rel.split("/")
    if rel == "plugins/ancrage/CLAUDE.md" and n > COMMUN_MAX: err.append(f"{rel} : {n} o > 3 Ko (chargé à chaque session) ; déplacer le détail dans une commande")
    if "perso" in parts and f.name == "CLAUDE.md" and n > PERSO_CLAUDE_MAX: err.append(f"{rel} : {n} o > 1 Ko (chargé à chaque session) ; resserrer")
    if f.name == "erreurs-prompt.md" and n > 2048: err.append(f"{rel} : {n} o > 2 Ko ; fusionner les doublons, garder les plus fréquentes")
    kind = next((k for k in ("skills", "agents", "commands") if k in parts), None)
    if not kind or (kind == "skills" and f.name != "SKILL.md"): return err
    m = re.search(r"^description:\s*(.+)$", t, re.M)
    if not t.startswith("---") or not m: err.append(f"{rel} : frontmatter avec description obligatoire")
    elif len(m.group(1).strip(' "\'')) > DESC_MAX: err.append(f"{rel} : description de {len(m.group(1))} car. > {DESC_MAX} (chargée à chaque session) ; une phrase : quoi + quand")
    if kind == "skills":
        if not re.search(r"^name:\s*\S", t, re.M): err.append(f"{rel} : name obligatoire")
        if n > SKILL_MAX and f.parent.name not in ANCIENS: err.append(f"{rel} : {n} o > 8 Ko ; garder l'essentiel, détail dans references/*.md lu à la demande")
    elif n > MD_MAX: err.append(f"{rel} : {n} o > 3 Ko ; resserrer")
    return err

if "--all" in sys.argv:
    racine = pathlib.Path(sys.argv[-1] if len(sys.argv) > 2 else ".").resolve()
    errs = [e for f in racine.rglob("*") if f.is_file() and ".git" not in f.parts for e in controle(f, racine)]
    print("\n".join(errs) or "OK"); sys.exit(1 if errs else 0)
try: p = pathlib.Path(json.load(sys.stdin).get("tool_input", {}).get("file_path", "")).resolve()
except Exception: sys.exit(0)
if not p.is_file() or REPO not in p.parents: sys.exit(0)
errs = controle(p, REPO)
if errs: print("Ajout non optimisé, corrige avant de continuer :\n- " + "\n- ".join(errs), file=sys.stderr); sys.exit(2)
