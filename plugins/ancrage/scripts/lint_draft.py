#!/usr/bin/env python3
"""Linter déterministe des brouillons Ancrage Studio.

Usage direct :
  lint_draft.py --type couple [--couple-id ID] FICHIER
  lint_draft.py --type outreach --cible "<compte ou nom>" FICHIER
Mode hook (PostToolUse Write|Edit) : sans argument, lit le JSON du hook sur stdin
et ne contrôle que les fichiers de ~/.claude/ancrage/brouillons/.
  - nom [id].md ou [id]-suite.md  -> type couple, couple-id = id
  - nom outreach-*.md             -> type outreach, cible lue sur une ligne « cible: ... »
En-tête facultatif dans le brouillon : lignes « type: », « couple_id: », « cible: » avant une ligne « --- ».
Codes : 0 = OK, 2 = BLOQUÉ (motifs sur stderr), 1 = erreur d'usage.
"""
import json, os, re, sys, argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ancrage_cli import load, blacklist_hit  # noqa: E402

BROUILLONS = os.path.realpath(os.path.join(os.path.expanduser(os.environ.get("ANCRAGE_HOME","~/.claude/ancrage")),"brouillons"))

EMOJI = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF\U00002B00-\U00002BFF\U0000FE0F\U0000200D\U00002190-\U000021FF\U00003030\U0000303D\U00003297\U00003299]")
LIEU_MOTIF = re.compile(r"\b(ch[âa]teau|domaine|relais|manoir|abbaye|moulin|logis|prieur[ée]|grange|parc|golf|orangerie|clos|bastide)\s+(?:(?:de\s+la|de|du|des|d['’]|l['’]|la|le|les)\s*)?[A-ZÉÈÀÂÎÔÛ]", re.I)
NON_VERIFIE = [r"r[ée]guli[èe]rement", r"\bsouvent\b", r"nous\s+serons\s+(3|trois)", r"on\s+sera\s+(3|trois)", r"\b(3|trois)\s+sur\s+place",
               r"on\s+conna[iî]t", r"nous\s+connaissons", r"conna[iî]t\s+bien", r"bien\s+le\s+coin", r"d[ée]j[àa]\s+travaill[ée]\s+(au|à|dans)"]
PRIX = [r"\d[\d\s.,]*\s?(€|euros?\b|eur\b|k€)", r"€", r"\b[àa]\s+partir\s+de\s+\d", r"\b(tarifs?|prix)\s*(:|de\s+\d|est|sont|s['’]?[ée]l[èe]ve)"]


def entete(txt):
    meta, corps = {}, txt
    if "\n---" in txt[:400]:
        tete, corps = txt.split("\n---", 1)
        for l in tete.splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        if not meta:
            corps = txt
    return meta, corps


def lint_couple(txt, couple_id, s):
    motifs = []
    if "!" in txt:
        motifs.append("point d'exclamation")
    e = EMOJI.search(txt)
    if e:
        motifs.append(f"emoji ({e.group()!r})")
    low = txt.lower()
    lieux = list(s.get("lieux_connus", [])) + s["blacklist"]["wedding_planners_et_chateaux"]["chateaux"]
    for c in s["couples_traites"]:
        if c.get("lieu"):
            lieux.append(c["lieu"])
    for l in sorted(set(lieux)):
        if l and l.lower() in low:
            motifs.append(f"nom de lieu : {l}")
    m = LIEU_MOTIF.search(txt)
    if m:
        motifs.append(f"motif de lieu : « {txt[m.start():m.end()+20].splitlines()[0]} »")
    propres = set()
    for c in s["couples_traites"]:
        if str(c["id"]) == str(couple_id):
            propres |= {p.lower() for p in c["prenoms"]}
    for c in s["couples_traites"]:
        if str(c["id"]) == str(couple_id):
            continue
        for p in c["prenoms"]:
            if p.lower() not in propres and re.search(rf"(?<![\wÀ-ÿ]){re.escape(p)}(?![\wÀ-ÿ])", txt, re.I):
                motifs.append(f"prénom d'un autre couple : {p} (id {c['id']})")
    for r in NON_VERIFIE:
        m = re.search(r, txt, re.I)
        if m:
            motifs.append(f"affirmation non vérifiée : « {m.group()} »")
    for r in PRIX:
        m = re.search(r, txt, re.I)
        if m:
            motifs.append(f"prix/tarif : « {m.group().strip()} »")
            break
    return motifs


def lint_outreach(cible, s):
    if not cible:
        return ["outreach sans cible déclarée (--cible ou ligne « cible: »)"]
    hit = blacklist_hit(s, cible)
    return [f"cible en liste noire ({hit['categorie']}) : {hit['entree']}"] if hit else []


def run(path, typ=None, couple_id=None, cible=None):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    meta, corps = entete(txt)
    typ = typ or meta.get("type")
    couple_id = couple_id or meta.get("couple_id")
    cible = cible or meta.get("cible")
    base = os.path.basename(path)
    if not typ:
        typ = "outreach" if base.startswith("outreach") else "couple"
    if typ == "couple" and not couple_id:
        m = re.match(r"(\d+)", base)
        couple_id = m.group(1) if m else None
    s = load()
    motifs = lint_couple(corps, couple_id, s) if typ == "couple" else lint_outreach(cible, s)
    if motifs:
        sys.stderr.write(f"BLOQUÉ [{typ}] {path}\n" + "\n".join(f"- {m}" for m in motifs) + "\nCorrige le brouillon avant tout envoi.\n")
        return 2
    print(json.dumps({"ok": True, "type": typ, "fichier": base}, ensure_ascii=False))
    return 0


def main():
    if len(sys.argv) == 1 and not sys.stdin.isatty():
        try:
            data = json.load(sys.stdin)
        except Exception:
            return 0
        p = (data.get("tool_input") or {}).get("file_path") or ""
        if not p or not os.path.realpath(os.path.expanduser(p)).startswith(BROUILLONS + os.sep) or not os.path.isfile(p):
            return 0
        return run(p)
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("--type", choices=["couple", "outreach"])
    ap.add_argument("--couple-id")
    ap.add_argument("--cible")
    a = ap.parse_args()
    return run(a.fichier, a.type, a.couple_id, a.cible)


if __name__ == "__main__":
    sys.exit(main())
