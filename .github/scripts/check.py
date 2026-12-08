"""Contrôle du plugin à chaque push : manifestes JSON, frontmatter, taille du CLAUDE.md, secrets évidents."""
import json, re, sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; P = R / "plugins/ancrage"; err = []
for f in [R/".claude-plugin/marketplace.json", P/".claude-plugin/plugin.json", P/"hooks/hooks.json", P/"templates/state.json"]:
    try: json.loads(f.read_text())
    except Exception as e: err.append(f"{f.relative_to(R)} : JSON invalide ({e})")
for f in list(P.glob("skills/*/SKILL.md")) + list(P.glob("agents/*.md")) + list(P.glob("commands/*.md")):
    t = f.read_text()
    if not t.startswith("---") or not re.search(r"^description:\s*\S", t, re.M): err.append(f"{f.relative_to(R)} : frontmatter/description manquant")
    if f.name == "SKILL.md" and not re.search(r"^name:\s*\S", t, re.M): err.append(f"{f.relative_to(R)} : name manquant")
n = len((P/"CLAUDE.md").read_bytes())
if n > 3072: err.append(f"CLAUDE.md commun : {n} o > 3 Ko (chargé à chaque session, déplacer le détail dans une commande)")
SECRET = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|password\s*[:=]\s*\S{6,})", re.I)
for f in R.rglob("*"):
    if f.is_file() and ".git" not in f.parts and f.stat().st_size < 2_000_000:
        try: t = f.read_text()
        except Exception: continue
        if f.name != "check.py" and SECRET.search(t): err.append(f"{f.relative_to(R)} : secret probable")
print("\n".join(err) or "OK"); sys.exit(1 if err else 0)
