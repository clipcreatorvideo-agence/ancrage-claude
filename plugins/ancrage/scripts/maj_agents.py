#!/usr/bin/env python3
"""Recalcule la liste des agents (communs + perso) dans plugin.json : Claude Code exige des chemins .md. --check : exit 1 si pas à jour."""
import json, sys, pathlib
P = pathlib.Path(__file__).resolve().parents[1]; f = P / ".claude-plugin/plugin.json"; d = json.loads(f.read_text())
liste = sorted("./" + a.relative_to(P).as_posix() for a in list(P.glob("agents/*.md")) + list(P.glob("perso/*/agents/*.md")))
if d.get("agents") == liste: sys.exit(0)
if "--check" in sys.argv: print("plugin.json : liste des agents pas à jour (lancer maj_agents.py)"); sys.exit(1)
d["agents"] = liste; f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
