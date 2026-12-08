#!/usr/bin/env python3
"""CLI d'état Ancrage Studio. Sorties JSON compactes.

Usage :
  ancrage_cli.py status
  ancrage_cli.py next-actions [--date AAAA-MM-JJ]
  ancrage_cli.py can-post-fb "<nom ou url du groupe>" [--date AAAA-MM-JJ]
  ancrage_cli.py mark-fb-post "<groupe>" <variante> [--statut publie|attente_admin] [--date AAAA-MM-JJ]
  ancrage_cli.py add-couple <id> <canal> "<prénoms séparés par ,>" [--date-mariage AAAA-MM-JJ] [--lieu L] [--statut S]
  ancrage_cli.py check-blacklist "<cible>"
"""
import json, sys, os, argparse, datetime, unicodedata, tempfile

BASE = os.path.expanduser(os.environ.get("ANCRAGE_HOME","~/.claude/ancrage"))
STATE = os.path.join(BASE, "state.json")
JOURS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def load():
    with open(STATE, encoding="utf-8") as f:
        return json.load(f)


def save(s):
    s["maj"] = datetime.date.today().isoformat()
    fd, tmp = tempfile.mkstemp(dir=BASE, suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(s, f, ensure_ascii=False, indent=2)
    os.replace(tmp, STATE)


def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return "".join(c for c in t if c.isalnum())


def out(o, code=0):
    print(json.dumps(o, ensure_ascii=False, separators=(",", ":")))
    sys.exit(code)


def day(arg):
    return datetime.date.fromisoformat(arg) if arg else datetime.date.today()


def find_group(s, q):
    """Exact > URL > sous-chaîne unique. Ambigu -> None + liste (pas de devinette)."""
    nq = norm(q)
    if not nq:
        return None
    gs = s["facebook_groups"]
    exact = [g for g in gs if norm(g["nom"]) == nq or (g.get("url") and norm(g["url"]) == nq)]
    if exact:
        return exact[0]
    url = [g for g in gs if g.get("url") and nq in norm(g["url"])]
    if len(url) == 1:
        return url[0]
    sub = [g for g in gs if nq in norm(g["nom"])]
    if len(sub) == 1:
        return sub[0]
    if len(sub) > 1:
        out({"ok": False, "raison": "nom ambigu, préciser", "candidats": [g["nom"] for g in sub]}, 1)
    return None


def blacklist_hit(s, cible):
    n = norm(cible)
    if not n:
        return None
    b = s["blacklist"]
    bde = b["bde_angers"]
    for cat, items in (("bde_angers", bde["contactes_2026-12-07"] + bde["comptes_supprimes"] + bde["ne_pas_contacter"] + bde["noms_affichage"]),
                       ("wedding_planner", b["wedding_planners_et_chateaux"]["wedding_planners"]),
                       ("chateau", b["wedding_planners_et_chateaux"]["chateaux"]),
                       ("personne", b.get("personnes", []))):
        for it in items:
            ni = norm(it)
            if ni and (ni == n or (len(ni) >= 5 and ni in n) or (len(n) >= 5 and n in ni)):
                return {"categorie": cat, "entree": it}
    if n.startswith("bde") or "bureaudeseleves" in n or "bureaudesetudiants" in n:
        return {"categorie": "bde_angers", "entree": "règle générale stop_definitif"}
    return None


def can_post(g, d):
    if g["statut"] != "membre":
        return False, "statut=" + g["statut"]
    if g.get("promo_autorisee") is False:
        return False, "promotion interdite par le règlement"
    if g.get("promo_autorisee") is None:
        return False, "règlement non lu"
    if g.get("jours") and JOURS[d.weekday()] not in g["jours"]:
        return False, "jour non autorisé (autorisés : " + ",".join(g["jours"]) + ")"
    if g.get("dernier_post") and (d - datetime.date.fromisoformat(g["dernier_post"])).days < 7:
        return False, "dernier post il y a moins de 7 jours"
    return True, "ok"


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    na = sub.add_parser("next-actions"); na.add_argument("--date")
    cp = sub.add_parser("can-post-fb"); cp.add_argument("groupe"); cp.add_argument("--date")
    mp = sub.add_parser("mark-fb-post"); mp.add_argument("groupe"); mp.add_argument("variante")
    mp.add_argument("--statut", default="publie"); mp.add_argument("--date")
    ac = sub.add_parser("add-couple"); ac.add_argument("id"); ac.add_argument("canal"); ac.add_argument("prenoms")
    ac.add_argument("--date-mariage"); ac.add_argument("--lieu"); ac.add_argument("--statut", default="nouveau")
    cb = sub.add_parser("check-blacklist"); cb.add_argument("cible")
    a = p.parse_args()
    s = load()

    if a.cmd == "status":
        fg = s["facebook_groups"]
        out({"couples_actifs": [f'{"/".join(c["prenoms"])} {c["date_mariage"]} {c["statut"]}' for c in s["couples_traites"] if not c["statut"].startswith("ignore")],
             "pistes": [f'{x["nom"]} {x["date_mariage"]} {x["statut"]}' for x in s["pistes"]],
             "fb": {k: sum(1 for g in fg if g["statut"] == k) for k in ("membre", "en_attente", "a_rejoindre")},
             "annuaires": {k: v.get("statut", v.get("zones_statut")) for k, v in s["annuaires"].items()}})

    if a.cmd == "next-actions":
        d = day(a.date)
        acts = []
        for g in s["facebook_groups"]:
            ok, why = can_post(g, d)
            if ok:
                acts.append(f'poster FB : {g["nom"]}')
            elif g["statut"] == "en_attente":
                acts.append(f'vérifier adhésion FB : {g["nom"]}')
            elif g["statut"] == "a_rejoindre":
                acts.append(f'rejoindre FB : {g["nom"]}')
        acts += [f'décision associé : {x["nom"]} ({x["date_mariage"]})' for x in s["pistes"] if x["statut"].startswith("attente")]
        acts += [f'{k} : {v["bloquant"]}' for k, v in s["annuaires"].items() if v.get("bloquant")]
        out({"date": d.isoformat(), "jour": JOURS[d.weekday()], "actions": acts})

    if a.cmd == "can-post-fb":
        g = find_group(s, a.groupe)
        if not g:
            out({"ok": False, "raison": "groupe inconnu dans state.json"}, 1)
        ok, why = can_post(g, day(a.date))
        out({"ok": ok, "groupe": g["nom"], "raison": why, "variantes_deja": g.get("variantes", [])}, 0 if ok else 1)

    if a.cmd == "mark-fb-post":
        g = find_group(s, a.groupe)
        if not g:
            out({"ok": False, "raison": "groupe inconnu"}, 1)
        g["dernier_post"] = day(a.date).isoformat(); g["post_statut"] = a.statut
        g.setdefault("variantes", []).append(a.variante)
        save(s); out({"ok": True, "groupe": g["nom"]})

    if a.cmd == "add-couple":
        if any(c["id"] == a.id for c in s["couples_traites"]):
            out({"ok": False, "raison": "déjà présent"}, 1)
        s["couples_traites"].append({"id": a.id, "canal": a.canal, "prenoms": [x.strip() for x in a.prenoms.split(",") if x.strip()],
                                     "nom": None, "date_mariage": a.date_mariage, "lieu": a.lieu, "statut": a.statut,
                                     "dernier_contact": datetime.date.today().isoformat()})
        if a.lieu and a.lieu not in s["lieux_connus"]:
            s["lieux_connus"].append(a.lieu)
        save(s); out({"ok": True, "id": a.id})

    if a.cmd == "check-blacklist":
        hit = blacklist_hit(s, a.cible)
        out({"autorise": hit is None, **({"bloque": hit} if hit else {})}, 2 if hit else 0)


if __name__ == "__main__":
    main()
