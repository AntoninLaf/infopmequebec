"""Outils interactifs d'InfoPME Québec : trouveur de subventions, calculateur du coût d'un employé, événements.

Les données sont dans data/*.yml. Chaque page reste utile sans JavaScript : tout le contenu est dans le HTML,
le script ne fait que filtrer ou calculer. Rien n'est envoyé ni enregistré.
"""
import html
import json
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote

import yaml

DATA = Path(__file__).parent / "data"
esc = lambda s: html.escape(str(s), quote=True)

BESOINS = {"investir": "Investir ou agrandir", "numerique": "Numérique et IA", "exporter": "Exporter",
           "tarifs": "Tarifs américains", "embaucher": "Embaucher", "former": "Former l'équipe",
           "etude": "Étude, conseil, innovation", "demarrer": "Démarrer une entreprise", "releve": "Vendre ou reprendre",
           "evenement": "Organiser un festival", "collectif": "Projet à plusieurs"}
SECTEURS = {"agricole": "Agriculture", "alimentaire": "Transformation alimentaire", "primaire": "Pêche, forêt, mines", "manufacturier": "Fabrication (manufacturier)",
            "metal": "Transformation des métaux", "techno": "Technologies", "construction": "Construction",
            "commerce": "Commerce de détail", "restauration": "Restauration", "tourisme": "Tourisme, hébergement, événements",
            "services": "Services, transport et autres"}
REGIONS = {"01": "Bas-Saint-Laurent", "02": "Saguenay–Lac-Saint-Jean", "03": "Capitale-Nationale", "04": "Mauricie", "05": "Estrie",
           "06": "Montréal", "07": "Outaouais", "08": "Abitibi-Témiscamingue", "09": "Côte-Nord", "10": "Nord-du-Québec",
           "11": "Gaspésie–Îles-de-la-Madeleine", "12": "Chaudière-Appalaches", "13": "Laval", "14": "Lanaudière",
           "15": "Laurentides", "16": "Montérégie", "17": "Centre-du-Québec"}
CA = [("aucun", "Pas encore de revenus"), ("0", "Moins de 200 000 $"), ("200000", "200 000 $ à 1 M$"), ("1000000", "1 M$ à 2 M$"), ("2000001", "2 M$ à 2,5 M$"),
      ("2500000", "2,5 M$ à 50 M$"), ("50000001", "Plus de 50 M$")]
CA_BORNES = {"aucun": (0, 0), "0": (1, 199999), "200000": (200000, 999999), "1000000": (1000000, 2000000), "2000001": (2000001, 2499999),
             "2500000": (2500000, 50000000), "50000001": (50000001, 10**12)}
EMP = [("0", "Aucun (vous seul)"), ("1", "1 ou 2"), ("3", "3 à 10"), ("11", "11 à 50"), ("51", "51 à 99"), ("100", "100 à 250"), ("251", "251 à 499"), ("500", "500 et plus")]
EMP_BORNES = {"0": (0, 0), "1": (1, 2), "3": (3, 10), "11": (11, 50), "51": (51, 99), "100": (100, 250), "251": (251, 499), "500": (500, 10**9)}
FORMES = {"subvention": "Non remboursable", "pret": "Aide remboursable", "mixte": "Remboursable ou non", "service": "Accompagnement"}
# Repères affichés au-dessus des résultats, selon le besoin choisi. Seulement des faits déjà publiés (et vérifiés) sur le site.
REPERES = {
    "investir": 'Pensez aussi à l\'impôt : le crédit d\'impôt C3i vise le matériel de fabrication ou de transformation et le matériel informatique acquis avant le 1er janvier 2028. L\'amortissement immédiat, '
                'annoncé mais pas encore adopté, vise la plupart des biens acquis depuis le 15 septembre 2026. Demandez à votre comptable ce qui s\'applique à vous. <a href="/mise-a-jour-economique-quebec-2026-pme/">Voir les mesures</a>.',
    "tarifs": 'Notre <a href="/aides-exportation-tarifs-douaniers-pme-quebec/">comparatif des aides liées aux tarifs</a> vous aide à choisir laquelle demander en premier.',
    "exporter": 'Notre <a href="/aides-exportation-tarifs-douaniers-pme-quebec/">comparatif des aides à l\'exportation</a> explique les différences entre ces programmes.',
    "demarrer": 'Par où commencer? Notre guide <a href="/aide-demarrer-reprendre-entreprise-quebec/">démarrer ou reprendre une entreprise</a> explique à qui parler et ce qui n\'existe plus.',
    "releve": 'Notre guide <a href="/aide-demarrer-reprendre-entreprise-quebec/#vendre-ou-transferer-son-entreprise">vendre, transférer ou reprendre une entreprise</a> donne les ressources officielles. '
              'Des <a href="/evenements-entrepreneurs-quebec/">journées sur la relève</a> ont aussi lieu en février.',
}

CSS_BASE = """
.hook{margin:20px 0 0}.hook p{margin:0 0 8px;font-weight:700;color:var(--navy)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.chips a,.chips label{display:inline-flex;align-items:center;min-height:40px;padding:6px 14px;border:1px solid #b9c2cf;border-radius:20px;background:#fff;color:var(--navy);font-size:15px;font-weight:600;line-height:1.25;text-decoration:none;cursor:pointer}
.chips a:hover,.chips label:hover{border-color:var(--navy);background:var(--soft)}
.ag{margin:4px 0 0;font-size:14px;color:var(--muted)}.ag a{display:inline-block;padding:4px 2px}.box code{display:inline-block;background:#fff;border:1px solid var(--line);padding:4px 8px;font-size:14px;user-select:all;overflow-wrap:anywhere}
.box{border:1px solid var(--line);border-top:3px solid var(--gold);background:var(--gold-bg);padding:16px 20px;margin:32px 0 0}.box b{display:block;font:700 19px/1.3 var(--serif);color:var(--navy)}.box p{margin:4px 0 8px;font-size:15px}.box a{font-weight:700;display:inline-block;padding:3px 0}.lk{border:0;background:none;padding:4px 0;font:700 15px var(--sans);color:var(--navy-2);text-decoration:underline;cursor:pointer}.lk:hover{color:var(--gold-ink)}
@media(max-width:640px){.chips a,.chips label{font-size:14px;padding:6px 12px}}
"""

CSS_OUTIL = """
.chips input{position:absolute;opacity:0;width:1px;height:1px}.chips input:checked+label{background:var(--navy);border-color:var(--navy);color:#fff}.chips input:focus-visible+label{outline:3px solid var(--gold-ink);outline-offset:2px}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.err{display:block;color:#b42318;font-size:14px;font-weight:600;line-height:1.45;margin-top:4px}#resultats:focus{outline:0}.f input[aria-invalid=true]{border:2px solid #b42318}
.f{background:var(--soft);border-top:3px solid var(--navy);padding:18px 20px 20px;margin:20px 0}.f fieldset{border:0;padding:0;margin:0 0 16px;min-width:0}.f legend,.f .l{display:block;font-weight:700;color:var(--navy);font-size:15px;padding:0;margin-bottom:6px}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}.f select,.f input[type=text]{width:100%;min-height:44px;padding:8px 10px;border:1px solid #707c8d;border-radius:3px;background:#fff;color:var(--ink);font:16px var(--sans)}
.f .h{display:block;color:var(--muted);font-size:13px;line-height:1.45;margin-top:4px}.f summary{cursor:pointer;font-weight:700;color:var(--navy);font-size:15px;padding:8px 0;margin-bottom:4px}.ck{display:flex;gap:10px;align-items:center;min-height:40px;font-size:15px;margin-top:10px}.ck input{width:20px;height:20px;flex:none;margin:0;accent-color:var(--navy)}
.btn{min-height:40px;padding:6px 14px;border:1px solid var(--navy);border-radius:3px;background:#fff;color:var(--navy);font:700 14px var(--sans);cursor:pointer}.btn:hover{background:var(--navy);color:#fff}
.bar{display:flex;align-items:center;gap:8px 16px;flex-wrap:wrap;background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin:0 0 12px}.bar h2{margin:0;font:700 20px/1.3 var(--serif);color:var(--navy);flex:1 1 auto}.bar .go{font-weight:700;font-size:15px;padding:8px 0}
@media(min-height:520px){.bar,.big{position:sticky;bottom:0;z-index:2}html{scroll-padding-bottom:9.5rem}}
.vos{font-size:15px;color:var(--muted);margin:0 0 12px}.vos .lk{font-size:15px;font-weight:400}.rep,.vide{background:var(--gold-bg);border-left:4px solid var(--gold);padding:12px 16px;margin:0 0 14px;font-size:15px}
.ec{border:1px solid var(--line);padding:6px 16px;margin:16px 0;font-size:15px}.ec summary{cursor:pointer;font-weight:700;color:var(--navy);padding:8px 0}.ec ul{margin:0 0 10px;padding-left:20px}.ec li{margin:4px 0}
.res{list-style:none;padding:0;margin:0}.res>li{border:1px solid var(--line);border-left:4px solid var(--navy);padding:14px 18px;margin:0 0 12px}.res>li.ferme{border-left-color:#b9c2cf}.res>li[hidden]{display:none}
.res h3{margin:2px 0 4px;font-size:19px}.res h3 a{color:var(--navy);text-decoration:none}.res h3 a:hover{text-decoration:underline}.res p{margin:4px 0 0;font-size:15px;line-height:1.5}.res .org{font-size:13px;color:var(--muted);margin:0}.res .etat{margin:2px 0 8px;display:flex;flex-wrap:wrap;gap:6px}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.tg{font-size:13px;font-weight:700;line-height:1.5;padding:2px 9px;border-radius:2px;background:#e7eaef;color:#39424e}.tg.ok{background:#e3f1e7;color:#1b5e33}.tg.wa{background:#fdf0d5;color:#734c00}.tg[hidden]{display:none}
.big{background:var(--navy);color:#fff;padding:14px 20px;margin:20px 0 0}.big h2{margin:0;font:400 15px/1.4 var(--sans);color:#cfd8e3}.big b{display:block;font:700 34px/1.15 var(--serif)}.big span{color:#cfd8e3;font-size:15px}.calc small{display:block;color:var(--muted);font-size:13px;line-height:1.4}.warn{background:#fdf0d5;color:#734c00;padding:10px 14px;margin:0;font-size:15px}
.calc td:last-child,.calc th:last-child{text-align:right;white-space:nowrap}.calc tr.tot td{font-weight:700;background:var(--gold-bg)}
.ev{list-style:none;padding:0;margin:0}.ev li{display:grid;grid-template-columns:74px 1fr;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}.ev .day{text-align:center;border:2px solid var(--navy);border-radius:2px;line-height:1.1;padding:6px 0;align-self:start}.ev .day b{display:block;font-family:var(--serif);font-size:28px;color:var(--navy)}.ev .day small{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ev h3{margin:0 0 2px;font-size:19px}.ev p{margin:3px 0 0;font-size:15px;line-height:1.5}.ev .meta{font-size:14px;margin:0}
@media(max-width:640px){.fg{grid-template-columns:1fr}.f{margin-left:-20px;margin-right:-20px}.ev li{grid-template-columns:60px 1fr;gap:12px}.ev .day b{font-size:22px}.big{margin-left:-20px;margin-right:-20px;padding:10px 20px}.big b{font-size:26px}.big span,.big h2{font-size:14px}.bar{margin-left:-20px;margin-right:-20px;padding:8px 20px}.bar h2{font-size:17px}}
@media(forced-colors:active){.chips input:checked+label{forced-color-adjust:none;background:Highlight;color:HighlightText;border-color:Highlight}.tg{border:1px solid CanvasText}}
@media print{.f,.btn,.go,.ec,.ag{display:none!important}.bar,.big{position:static}.big{border:1px solid #000;color:#000;background:none}.big h2,.big span{color:#000}.res>li,.ev li{break-inside:avoid}}
"""

OUTILS = [
    {"path": "/trouver-subvention-pme/", "court": "Trouver une subvention", "resume": "Besoin, secteur, région, taille : voyez les programmes qui correspondent à votre entreprise."},
    {"path": "/calculateur-cout-employe-quebec/", "court": "Calculateur du coût d'un employé", "resume": "Le salaire, plus les cotisations que l'employeur doit payer en 2027."},
    {"path": "/evenements-entrepreneurs-quebec/", "court": "Événements pour entrepreneurs", "resume": "Salons, forums et congrès au Québec, confirmés auprès des organisateurs."},
]


def load(name):
    return yaml.safe_load((DATA / name).read_text(encoding="utf-8"))


def chips_home():
    return ('<div class="hook"><p>De quoi votre entreprise a‑t‑elle besoin?</p><ul class="chips">' + "".join(
        f'<li><a href="/trouver-subvention-pme/?besoin={k}">{esc(v)}</a></li>' for k, v in BESOINS.items() if k != "evenement") + "</ul></div>")


def tool_box(category, guide=False):
    """Encadré de fin de page. Jamais de « Ce programme n'est pas pour vous? » sous une règle ou une obligation."""
    if category == "regles":
        t, p, h, l = ("Les prochaines échéances", "Feuillets, impôt, CNESST, nouvelles obligations : toutes les dates de 2027 pour une PME.",
                      "/calendrier-fiscal-pme-quebec/", "Voir le calendrier fiscal →")
    elif category == "emploi":
        t, p, h, l = ("Combien coûte vraiment un employé?", "Entrez un salaire : le calculateur ajoute les cotisations de l'employeur de 2027.",
                      "/calculateur-cout-employe-quebec/", "Ouvrir le calculateur →")
    elif category in ("subventions", "numerique", "appels-offres"):
        t, p, h, l = ("Quelles aides pour votre entreprise?" if guide else "Ce programme n'est pas pour vous?", "Répondez à quelques questions et voyez les autres aides offertes à votre entreprise.",
                      "/trouver-subvention-pme/", "Trouver une subvention →")
    else:
        return ""
    return f'<aside class="box"><b>{t}</b><p>{p}</p><a href="{h}">{l}</a></aside>'


# ------------------------------------------------------------------ trouveur

def _regle(r, toutes):
    """Traduit une règle oui/non/verifier en {code: 1 (oui) | 2 (à vérifier)}; code absent = exclu."""
    if not r:
        return {k: 1 for k in toutes}
    bad = [k for v in r.values() for k in v if k not in toutes]
    if bad or set(r) - {"oui", "non", "verifier"}:
        sys.exit(f"ERREUR : data/programmes.yml — code inconnu {bad or set(r)}")
    base = {k: 1 for k in (r["oui"] if "oui" in r else toutes) if k not in r.get("non", [])}
    base.update({k: 2 for k in r.get("verifier", [])})
    return base


def _bornes(lim, tranches):
    """1 si toute la tranche est admissible, 2 si une partie seulement; absente si hors limites."""
    lo, hi = lim or (None, None)
    lo, hi = lo or 0, hi or 10**13
    return {k: (1 if a >= lo and b <= hi else 2) for k, (a, b) in tranches.items() if b >= lo and a <= hi}


def argent(n):
    """Montant court : 2,5 M$, 200 000 $."""
    return (f"{n / 1e6:g}".replace(".", ",") + " M$") if n >= 1e6 else f"{n:,}".replace(",", " ") + " $"


def _taille(p):
    """Seuils de chiffre d'affaires et d'employés, en toutes lettres : ([texte ca], [texte employés])."""
    lo, hi = p.get("ca") or (None, None)
    ca = (f"{argent(lo)} à {argent(hi)}" if lo and hi else f"au moins {argent(lo)}" if lo else f"au plus {argent(hi)}" if hi else "")
    lo, hi = p.get("employes") or (None, None)
    emp = (f"{lo} à {hi} employés" if lo and hi else f"{hi} employés ou moins" if hi else f"au moins {lo} employés" if lo else "")
    return ("chiffre d'affaires : " + ca) if ca else "", emp


def trouveur(ctx):
    progs, cards, warn = load("programmes.yml"), [], []
    permis = {"page", "nom", "organisme", "forme", "forme_texte", "montant", "condition", "besoins", "secteurs", "regions", "ca", "employes",
              "autorise_avant", "ferme", "prochaine", "a_confirmer", "statut", "collectif", "demarrage", "ca_secteur", "ca_prudence", "lieu", "ancre", "priorite"}
    for p in progs:
        src = ctx.by_slug.get(p["page"])
        if not src:
            sys.exit(f"ERREUR : data/programmes.yml — page inconnue {p['page']}")
        if set(p) - permis:
            sys.exit(f"ERREUR : data/programmes.yml — champ inconnu {set(p) - permis} ({p['nom']})")
        for b in p["besoins"]:
            if b not in BESOINS:
                sys.exit(f"ERREUR : data/programmes.yml — besoin inconnu {b}")
        dl, aut = (None if p.get("statut") else src.get("deadline")), p.get("autorise_avant")
        etat, tag = 0, '<span class="tg ok">Demandes acceptées</span>'
        if p.get("ferme"):
            etat, tag = 2, f'<span class="tg">{esc(p["ferme"])}</span>'
        elif p.get("statut"):
            tag = f'<span class="tg wa">{esc(p["statut"])}</span>'
        elif dl and dl < ctx.today:
            etat, tag = 2, f'<span class="tg">Fermé depuis le {ctx.fr_date(dl)}{"; " + esc(p["prochaine"]) if p.get("prochaine") else ""}</span>'
        elif p.get("a_confirmer"):
            etat, tag = 1, f'<span class="tg wa">{esc(p["a_confirmer"])}</span>'
        elif aut and aut < ctx.today:
            etat, tag = 1, '<span class="tg wa">Reconduction à confirmer</span>'
            warn.append(p["nom"])
        elif dl:
            tag = f'<span class="tg ok">Date limite : {ctx.fr_date(dl)}<span data-deadline="{dl}"></span></span>'
            if src.get("deadline_note"):
                tag += f' <span class="tg wa">{esc(src["deadline_note"])}</span>'
        elif p["forme"] == "service":
            tag = '<span class="tg ok">Offert en tout temps</span>'
        elif aut:
            tag += f' <span class="tg wa">À faire autoriser au plus tard le {ctx.fr_date(aut)}</span>'
        t_ca, t_emp = _taille(p)
        tags = f'<span class="tg">{esc(p.get("forme_texte") or FORMES[p["forme"]])}</span>'
        if p.get("collectif"):
            tags += '<span class="tg wa">Projet à plusieurs seulement</span>'
        if p.get("regions"):
            tags += '<span class="tg wa" data-lieu>' + esc(p.get("lieu") or "Certaines régions seulement") + "</span>"
        taille = " · ".join(x for x in (t_ca, t_emp) if x)
        if taille:
            tags += f'<span class="tg">{esc(taille[0].upper() + taille[1:])}</span>'
        d = {"b": p["besoins"], "s": _regle(p.get("secteurs"), SECTEURS), "r": _regle(p.get("regions"), REGIONS),
             "c": _bornes(p.get("ca"), CA_BORNES), "e": _bornes(p.get("employes"), EMP_BORNES), "f": p["forme"], "x": etat,
             "n": {True: 1, False: -1}.get(p.get("demarrage"), 0), "m": int(bool(p.get("collectif"))), "tc": t_ca, "te": t_emp}
        if p.get("ca_prudence"):
            d["c"].update({k: 2 for k, (_, b) in CA_BORNES.items() if b < p["ca_prudence"]})
        if p.get("ca_secteur"):
            d["cs"] = {k: [_bornes(v, CA_BORNES), f"{SECTEURS[k].lower()} : au moins {argent(v[0])}"] for k, v in p["ca_secteur"].items()}
        if p.get("priorite"):
            d["p"] = p["priorite"]
        if dl and etat == 0:
            d["l"], d["lt"] = str(dl), ctx.fr_date(dl)
        cards.append((etat, str(dl or "9999"), f"""<li{' class="ferme"' if etat == 2 else ''} data-p="{esc(json.dumps(d, separators=(',', ':'), ensure_ascii=False))}">
<p class="org">{esc(p['organisme'])} · vérifié le {ctx.fr_date(src.get("verified") or src["updated"])}</p><h3><a href="{src['path']}{"#" + p["ancre"] if p.get("ancre") else ""}">{esc(p['nom'])}</a></h3><p class="etat">{tag}</p>
<p><strong>{esc(p['montant'])}</strong></p><p>{esc(p['condition'])}</p>
<div class="tags">{tags}<span class="tg wa" data-v hidden></span></div></li>"""))
    cards.sort(key=lambda c: c[:2])
    opt = lambda items, vide: f'<option value="">{vide}</option>' + "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in items)
    chips = "".join(f'<li><input type="radio" name="besoin" id="b-{k}" value="{k}"><label for="b-{k}">{esc(v)}</label></li>'
                    for k, v in [("", "Tous")] + list(BESOINS.items())).replace('id="b-" value=""', 'id="b-" value="" checked')
    n_ouverts = sum(1 for c in cards if c[0] == 0)
    upd = max(ctx.by_slug[p["page"]]["updated"] for p in progs)
    reps = "".join(f'<p class="rep" data-b="{k}" hidden>{v}</p>' for k, v in REPERES.items())
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Quelle subvention pour votre PME?</h1>
<p class="lead">Répondez à une question ou à toutes : la liste se met à jour. L'outil compare {len(progs)} programmes et services du Québec et d'Ottawa, dont {n_ouverts} sont ouverts en ce moment.</p>
<form class="f" id="trouveur">
<fieldset><legend>Votre besoin</legend><ul class="chips">{chips}</ul></fieldset>
<details id="plus" open><summary>Préciser : secteur, région, taille</summary><div class="fg">
<label><span class="l">Votre secteur</span><select name="secteur">{opt(SECTEURS.items(), "Tous les secteurs")}</select><span class="h">Vous transformez vos produits à la ferme (fromage, cidre)? Choisissez « Transformation alimentaire ».</span></label>
<label><span class="l">Votre région</span><select name="region">{opt(sorted(REGIONS.items(), key=lambda x: x[1].replace("É", "E")), "Tout le Québec")}</select></label>
<label><span class="l">Chiffre d'affaires annuel</span><select name="ca">{opt(CA, "Je ne précise pas")}</select></label>
<label><span class="l">Nombre d'employés</span><select name="employes">{opt(EMP, "Je ne précise pas")}</select></label>
</div>
<label class="ck"><input type="checkbox" name="nr" value="1">Seulement l'aide non remboursable, en tout ou en partie</label>
<label class="ck"><input type="checkbox" name="ouvert" value="1">Seulement les programmes ouverts</label></details>
<span class="h">Vos réponses ne sont ni envoyées ni enregistrées.</span>
</form>
<div id="resultats" tabindex="-1"></div>
<div class="bar"><h2><span id="compte" role="status">{len(progs)} programmes</span></h2><a class="go" href="#res" id="go" aria-label="Voir la liste" hidden>Voir ↓</a></div>
<p class="vos" id="ligne" hidden><span id="vos"></span> · <button class="lk" type="button" id="reset">Tout effacer</button></p>
{reps}
<p class="rep" id="debut" hidden>La plupart de ces programmes visent des entreprises déjà en activité. Pour vous lancer, commencez par notre guide <a href="/aide-demarrer-reprendre-entreprise-quebec/">démarrer ou reprendre une entreprise</a>.</p>
<p class="vide" id="vide" hidden>Aucun programme suivi ne correspond à toutes ces réponses. La liste ci-dessous dit ce qui bloque. Le <a href="/aide-demarrer-reprendre-entreprise-quebec/">Réseau accès PME</a>, gratuit, peut aussi vous orienter vers des aides locales qui ne sont pas dans cet outil.</p>
<ul class="res" id="res">{"".join(c[2] for c in cards)}</ul>
<details class="ec" id="ec" hidden><summary></summary><ul></ul></details>
<h2>Comment lire les résultats</h2>
<ul>
<li><strong>Non remboursable</strong> : de l'argent que vous n'avez pas à rendre si vous respectez l'entente.</li>
<li><strong>À vérifier</strong> : le programme est possible, mais une règle ne vise qu'une partie de votre secteur, de votre région ou de votre tranche de taille. Lisez l'article, puis confirmez auprès de l'organisme.</li>
<li><strong>À faire autoriser au plus tard le…</strong> : l'organisme doit avoir accepté votre demande au plus tard à cette date. L'envoyer avant ne suffit pas.</li>
<li><strong>Un sigle vous échappe?</strong> Voyez le <a href="/sigles-programmes-aide-pme-quebec/">lexique des sigles et des mots à connaître</a>.</li>
</ul>
<h2>D'où viennent ces informations?</h2>
<p>Chaque fiche résume une page d'InfoPME Québec, vérifiée à la source officielle. L'outil donne une première idée : il ne confirme pas votre admissibilité et ne couvre pas toutes les aides, notamment les fonds propres à chaque MRC et les crédits d'impôt. Pour une vue d'ensemble, voyez le <a href="/subventions-pme-quebec/">guide des subventions pour PME</a> et le <a href="/calendrier/">calendrier des dates limites</a>.</p>
</article>"""
    js = """<script>(function(){var $=function(i){return document.getElementById(i)},f=$('trouveur'),ul=$('res'),ec=$('ec'),J=new Date().toLocaleDateString('sv-SE',{timeZone:'America/Toronto'}),
K=['besoin','secteur','region','ca','employes','nr','ouvert'],N={s:'votre secteur',r:'votre région',c:"votre chiffre d'affaires",e:"votre nombre d'employés"},
L=[].slice.call(ul.children).map(function(e,i){var d=JSON.parse(e.dataset.p);
if(d.l&&d.l<J){d.x=2;e.className='ferme';var g=document.createElement('span');g.className='tg';g.textContent='Fermé depuis le '+d.lt;e.querySelector('.etat').replaceChildren(g)}
d.u=d.l&&(Date.parse(d.l)-Date.parse(J))/864e5<=30;return{e:e,i:i,d:d,nom:e.querySelector('h3').textContent}});
function val(k){var x=f.elements[k];return x.type==='checkbox'?(x.checked?'1':''):x.value||''}
function nom(k,v){var x=f.elements[k];return k==='besoin'?document.querySelector('label[for="b-'+v+'"]').textContent:x.options?x.options[x.selectedIndex].text+(k==='employes'&&v!=='0'?' employés':''):k==='nr'?'non remboursable':'ouverts seulement'}
function maj(url){var v={};K.forEach(function(k){v[k]=val(k)});var n=0,fer=0,sub=0,out=[];
L.forEach(function(o){var d=o.d,ok=!v.besoin||d.b.indexOf(v.besoin)>=0,q=[],w=[];
if(ok){[['s',v.secteur],['r',v.region],['c',v.ca],['e',v.employes]].forEach(function(t){if(!t[1])return;var cs=t[0]==='c'&&d.cs&&d.cs[v.secteur],r=(cs?cs[0]:d[t[0]])[t[1]];if(!r)w.push(cs?cs[1]:t[0]==='c'&&d.tc?d.tc:t[0]==='e'&&d.te?d.te:N[t[0]]);else if(r===2)q.push(N[t[0]])});
if(v.ca==='aucun'&&d.n<0)w.push('pas pour une entreprise en démarrage');if(v.ca==='aucun'&&!d.n&&!w.length)q.push('ouvert à une entreprise sans revenus');if(v.nr&&d.f==='pret')w.push('aide à rembourser');if(v.nr&&d.f==='service')w.push('accompagnement, pas une subvention');if(v.ouvert&&d.x)w.push(d.x===2?'fermé en ce moment':'conditions à confirmer');if(w.length){ok=false;out.push(o.nom+' : '+w.join('; '))}}
o.e.hidden=!ok;var g=o.e.querySelector('[data-v]'),z=o.e.querySelector('[data-lieu]');if(z)z.hidden=!!v.region;g.hidden=!q.length;g.textContent='À vérifier : '+q.join(', ');
o.k=(d.x===2?100:0)+(d.m&&v.besoin!=='collectif'&&v.besoin!=='former'?10:0)+(d.u?0:q.length)+(v.nr&&d.f==='mixte'?5:0)-(d.p&&d.p.indexOf(v.besoin)>=0?1:0);if(ok&&d.f==='subvention'&&d.x!==2)sub++;if(ok){n++;if(d.x===2)fer++}});
L.slice().sort(function(a,b){return a.k-b.k||a.i-b.i}).forEach(function(o){ul.appendChild(o.e)});
var any=K.some(function(k){return v[k]}),c=n===0?'Aucun programme':n===1?'1 programme'+(fer?', fermé':''):n+' programmes'+(fer?', dont '+fer+(fer>1?' fermés':' fermé'):'');
if($('compte').textContent!==c)$('compte').textContent=c;$('vide').hidden=n>0;
var s=$('vos');$('ligne').hidden=!any;s.textContent='Vos réponses : '+K.filter(function(k){return v[k]}).map(function(k){return nom(k,v[k])}).join(' · ')+'. ';var m=document.createElement('a');m.href='#trouveur';m.textContent='Modifier';m.addEventListener('click',function(){$('plus').open=true});s.appendChild(m);
document.querySelectorAll('.rep[data-b]').forEach(function(e){e.hidden=e.dataset.b!==v.besoin});$('debut').hidden=v.ca!=='aucun'||v.besoin==='demarrer'||v.besoin==='releve';
ec.hidden=!out.length;ec.open=!n||!!(v.nr&&!sub);ec.querySelector('summary').textContent=out.length===1?'1 programme écarté par vos réponses':out.length+' programmes écartés par vos réponses';ec.querySelector('ul').replaceChildren.apply(ec.querySelector('ul'),out.map(function(t){var x=document.createElement('li');x.textContent=t;return x}));
if(url&&history.replaceState){var p=K.filter(function(k){return v[k]}).map(function(k){return k+'='+encodeURIComponent(v[k])}).join('&');history.replaceState(null,'',location.pathname+(p?'?'+p:''))}return any}
var net=0;new URLSearchParams(location.search).forEach(function(x,k){if(K.indexOf(k)<0)return;var e=f.elements[k];if(e.type==='checkbox')e.checked=x==='1';else{e.value=x;if(e.options&&e.selectedIndex<0)e.selectedIndex=0}if(val(k)!==x)net=1});
var any=maj(net),nav=(performance.getEntriesByType&&performance.getEntriesByType('navigation')[0]||{}).type;
if(any||innerWidth<641)$('plus').open=!any&&innerWidth>640;
if(any&&nav!=='back_forward'&&nav!=='reload'&&!location.hash){var va=function(){$('resultats').scrollIntoView()};va();$('resultats').focus({preventScroll:true});requestAnimationFrame(function(){requestAnimationFrame(va)})}
f.addEventListener('change',function(){maj(1)});f.addEventListener('submit',function(e){e.preventDefault()});addEventListener('pageshow',function(e){if(e.persisted||nav==='back_forward')maj(1)});
$('reset').addEventListener('click',function(){f.reset();maj(1);$('b-').focus()});
if('IntersectionObserver' in window)new IntersectionObserver(function(E){$('go').hidden=E[0].isIntersecting||E[0].boundingClientRect.top<0}).observe(ul)})()</script>"""
    if warn:
        print(f"AVERTISSEMENT : data/programmes.yml — cadre échu, à mettre à jour : {', '.join(warn)}")
    return {"path": "/trouver-subvention-pme/", "title": "Quelle subvention pour votre PME?", "seo": "Trouver une subvention pour votre PME au Québec : outil gratuit",
            "desc": f"Outil gratuit : indiquez votre besoin, votre secteur, votre région et votre taille, et voyez lesquels des {len(progs)} programmes d'aide aux PME vous correspondent.",
            "body": body, "js": js, "updated": upd, "court": "Trouver une subvention"}


# ------------------------------------------------------------------ calculateur

def cout_employe(t, salaire, masse=0, primaire=False, cnesst=None, pourboires=0):
    """Cotisations de l'employeur pour un an. Même calcul que le script de la page (comparés dans les tests).
    Les pourboires déclarés s'ajoutent au salaire pour toutes les cotisations, mais ce sont les clients qui les paient."""
    r = lambda x: int(x * 100 + 0.5 + 1e-7) / 100
    salaire = r(salaire + pourboires)
    rrq = min(r(max(min(salaire, t["rrq"]["max_gains"]) - t["rrq"]["exemption"], 0) * t["rrq"]["taux"]), t["rrq"]["max_cotisation"])
    rrq2 = min(r(max(min(salaire, t["rrq2"]["plafond"]) - t["rrq"]["max_gains"], 0) * t["rrq2"]["taux"]), t["rrq2"]["max_cotisation"])
    rqap = r(min(salaire, t["rqap"]["max_gains"]) * t["rqap"]["taux"])
    ae = r(min(r(min(salaire, t["ae"]["max_gains"]) * t["ae"]["taux_employe"]), t["ae"]["max_employe"]) * t["ae"]["multiple"])
    tf = taux_fss(t, masse, primaire)
    fss = r(salaire * tf / 100)
    cnt = r(min(salaire, t["cnt"]["max_gains"]) * t["cnt"]["taux"])
    sst = r(min(salaire, t["cnesst"]["max_gains"]) * (t["cnesst"]["taux_moyen"] if cnesst is None else cnesst) / 100)
    L = {"rrq": r(rrq + rrq2), "rqap": rqap, "ae": ae, "fss": fss, "cnt": cnt, "cnesst": sst}
    return L, tf, r(sum(L.values()))


def taux_fss(t, masse, primaire=False):
    g = t["fss"]["primaire_manufacturier" if primaire else "autres"]
    return (g["taux_bas"] if masse <= t["fss"]["seuil_bas"] else t["fss"]["taux_max"] if masse >= t["fss"]["seuil_haut"]
            else int((g["a"] + g["b"] * masse / 1e6) * 100 + 0.5 + 1e-7) / 100)


def fr(x, d=2):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


NOMS = {"rrq": "RRQ (Régime de rentes du Québec)", "rqap": "RQAP (assurance parentale)", "ae": "Assurance-emploi",
        "fss": "FSS (Fonds des services de santé)", "cnt": "Normes du travail", "cnesst": "CNESST (santé et sécurité du travail)"}


def calculateur(ctx):
    t = load("taux-paie.yml")
    an, ex = t["annee"], 50000
    L, tf, tot = cout_employe(t, ex)
    pc = lambda x, d=2: fr(100 * x, d).rstrip("0").rstrip(",")
    base = {"rrq": f"{pc(t['rrq']['taux'])} % du salaire entre {fr(t['rrq']['exemption'], 0)} $ et {fr(t['rrq']['max_gains'], 0)} $, puis {pc(t['rrq2']['taux'])} % jusqu'à {fr(t['rrq2']['plafond'], 0)} $",
            "rqap": f"{pc(t['rqap']['taux'], 3)} % du salaire, jusqu'à {fr(t['rqap']['max_gains'], 0)} $",
            "ae": f"{fr(t['ae']['multiple'], 1)} fois la cotisation de l'employé ({pc(t['ae']['taux_employe'])} %), jusqu'à {fr(t['ae']['max_gains'], 0)} $ de salaire",
            "fss": f'<span id="tf">{fr(tf)}</span> % du salaire, sans maximum',
            "cnt": f"{pc(t['cnt']['taux'])} % du salaire, jusqu'à {fr(t['cnt']['max_gains'], 0)} $",
            "cnesst": f'<span id="ts">{fr(t["cnesst"]["taux_moyen"])}</span> $ par 100 $ de salaire, jusqu\'à {fr(t["cnesst"]["max_gains"], 0)} $'}
    lignes = "".join(f'<tr><td>{NOMS[k]}<small>{base[k]}</small></td><td id="c-{k}">{fr(v)} $</td></tr>' for k, v in L.items())
    sal = (40000, 60000, 80000, 100000)
    calc = [cout_employe(t, x) for x in sal]
    ex_rows = "".join(f"<tr><td>{fr(x, 0)} $</td><td>{fr(c[2])} $</td><td>{fr(100 * c[2] / x, 1)} %</td><td>{fr(x + c[2])} $</td></tr>" for x, c in zip(sal, calc))
    smin, spb = fr(t["salaire_minimum"]), fr(t["salaire_minimum_pourboire"])
    champ = lambda n, v, extra="": f'<input type="text" inputmode="decimal" name="{n}" id="i-{n}" value="{v}" autocomplete="off" aria-describedby="{extra + " " if extra else ""}e-{n}"><span class="err" id="e-{n}" hidden></span>'
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Combien coûte un employé au Québec en {an}?</h1>
<p class="lead">Entrez un salaire : le calculateur ajoute les cotisations que l'employeur doit payer en {an} et donne le coût total par année, par mois et par heure.</p>
<form class="f" id="calc">
<fieldset><legend>Je connais</legend><ul class="chips"><li><input type="radio" name="mode" id="m-a" value="a" checked><label for="m-a">Le salaire annuel</label></li><li><input type="radio" name="mode" id="m-h" value="h"><label for="m-h">Le taux horaire</label></li></ul></fieldset>
<div class="fg">
<div id="l-a"><label class="l" for="i-annuel">Salaire annuel brut ($)</label>{champ("annuel", fr(ex, 0))}</div>
<div id="l-h" hidden><label class="l" for="i-taux">Taux horaire ($)</label>{champ("taux", "25,00")}<button class="lk" type="button" id="smin">Mettre le salaire minimum (<span id="smt">{smin}</span> $)</button></div>
<div><label class="l" for="i-heures">Heures par semaine</label>{champ("heures", "40")}</div>
<div><label class="l" for="i-masse">Masse salariale totale de l'entreprise</label><select name="masse" id="i-masse" aria-describedby="h-masse"><option value="0">1 M$ ou moins</option><option value="x">Entre 1 M$ et 7,8 M$</option><option value="7800000">7,8 M$ ou plus</option></select><span class="h" id="h-masse">Tous les salaires versés dans l'année, y compris par les employeurs associés au vôtre.</span></div>
<div id="l-m" hidden><label class="l" for="i-montant">Montant de la masse salariale ($)</label>{champ("montant", "2 000 000", "h-montant")}<span class="h" id="h-montant">« 3,4 M$ » ou « 3 400 000 ».</span></div>
<div><label class="l" for="i-cnesst">Votre taux CNESST ($ par 100 $)</label>{champ("cnesst", fr(t['cnesst']['taux_moyen']), "h-cnesst")}<span class="h" id="h-cnesst">{fr(t['cnesst']['taux_moyen'])} $ est le taux moyen de {an}. La CNESST vous envoie le vôtre. Pas encore employeur? Gardez le taux moyen.</span></div>
</div>
<label class="ck"><input type="checkbox" name="pb" value="1">Cette personne reçoit des pourboires</label>
<div id="l-p" hidden style="max-width:340px"><label class="l" for="i-pourb">Pourboires déclarés par semaine ($)</label>{champ("pourb", "0", "h-pourb")}<span class="h" id="h-pourb">Les clients les paient, mais vous versez des cotisations sur ces montants.</span></div>
<label class="ck"><input type="checkbox" name="prim" value="1">Mon entreprise est du secteur primaire ou manufacturier (plus de 50 % de la masse salariale)</label>
<span class="h">Vos chiffres ne sont ni envoyés ni enregistrés.</span>
</form>
<p class="warn" id="alerte" hidden></p>
<p class="vh" role="status" id="dit"></p>
<div class="big"><h2>Coût total par année</h2><b id="tot">{fr(ex + tot)} $</b><span id="sous">soit {fr((ex + tot) / 12)} $ par mois et {fr((ex + tot) / 52 / 40)} $ par heure payée</span></div>
<table class="calc"><thead><tr><th>Élément</th><th>Par année</th></tr></thead><tbody>
<tr><td>Salaire brut</td><td id="c-sal">{fr(ex)} $</td></tr><tr id="r-pb" hidden><td>Pourboires déclarés<small>Payés par les clients : ils ne comptent pas dans votre coût, mais les taux ci-dessous s'y appliquent aussi.</small></td><td id="c-pb">0,00 $</td></tr>{lignes}
<tr class="tot"><td>Cotisations de l'employeur (<span id="pct">{fr(100 * tot / ex, 1)}</span> % du salaire)</td><td id="c-tot">{fr(tot)} $</td></tr></tbody></table>
<p class="warn" id="fd" hidden>Si votre propre masse salariale dépasse 2 M$, vous devez aussi en consacrer 1 % à la formation, ou verser la différence au Fonds de la main-d'œuvre (FDRCMO).</p>
<p class="meta">Chaque taux, avec sa source officielle, est dans notre page <a href="/cotisations-employeur-quebec/">cotisations de l'employeur au Québec en {an}</a>.</p>
<h2>Exemples pour quatre salaires en {an}</h2>
<p>Calcul pour une entreprise dont la masse salariale est de 1 M$ ou moins, hors des secteurs primaire et manufacturier, au taux moyen de la CNESST.</p>
{ctx.tables(f"<table><thead><tr><th>Salaire annuel</th><th>Cotisations de l'employeur</th><th>Part du salaire</th><th>Coût total</th></tr></thead><tbody>{ex_rows}</tbody></table>")}
<h2>Salaire minimum et pourboires</h2>
<p>Le salaire minimum est de {smin} $ l'heure, et de {spb} $ pour les salariés au pourboire. Le taux change d'habitude le 1er mai. Dans certains métiers, comme l'entretien d'édifices publics à Montréal, un décret impose un salaire plus élevé : voyez notre page <a href="/salaire-minimum-quebec/">salaire minimum au Québec</a>.</p>
<p>L'employeur doit <a href="https://www.revenuquebec.ca/fr/entreprises/mesures-particulieres/exploitant-dun-etablissement-de-restauration/" rel="noopener">ajouter les pourboires au salaire de base</a> pour calculer ses cotisations. Le calculateur le fait si vous cochez la case. En restauration et en hôtellerie, un <a href="https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/comment-remplir-votre-declaration-de-revenus/aide-par-ligne/451-a-480-remboursement-ou-solde-a-payer/ligne-462/point-10/" rel="noopener">crédit d'impôt remboursable</a> peut vous rendre les cotisations payées sur les pourboires : il n'est pas déduit ici.</p>
<h2>Ce que le calcul ne comprend pas</h2>
<ul>
<li>Les assurances collectives, le régime de retraite, l'équipement, la formation et le recrutement.</li>
<li>Le remplacement pendant les vacances et les congés. Le coût est calculé par heure payée, pas par heure travaillée.</li>
<li>Les cas particuliers : employé exempté d'une cotisation, année incomplète, congé de cotisation au FSS, pourboires attribués par l'employeur (exemptés du RQAP), entreprise de compétence fédérale. Votre logiciel de paie ou votre comptable donne le montant exact.</li>
</ul>
<h2>Comment réduire ce coût?</h2>
<ul>
<li>La <a href="/subvention-salariale-services-quebec-embauche-pme/">subvention salariale de Services Québec</a> peut rembourser jusqu'à 50 % du salaire, sans dépasser le salaire minimum par heure, pendant 30 semaines en général. Elle vise l'embauche d'une personne qui a de la difficulté à trouver ou à garder un emploi, à temps plein ou à temps partiel (15 heures ou plus par semaine).</li>
<li><a href="/emplois-ete-canada-2027-date-limite/">Emplois d'été Canada</a> aide les entreprises de 50 employés ou moins à embaucher des jeunes l'été. Les demandes pour l'été 2027 sont terminées depuis le 3 décembre 2026.</li>
<li>D'autres aides existent selon votre secteur et votre région : <a href="/trouver-subvention-pme/">trouvez une subvention</a>.</li>
</ul>
<p class="disclaimer">Estimation à titre indicatif, à partir des taux officiels vérifiés le {ctx.fr_date(t['verifie'])}. Une erreur? <a href="/corrections/">Signalez-la</a>.</p>
</article>"""
    js = "<script>(function(){var T=" + json.dumps({k: v for k, v in t.items() if k != "verifie"}, separators=(",", ":")) + """,f=document.getElementById('calc'),$=function(i){return document.getElementById(i)},E=f.elements,NB='\\u00a0',tm,dernier='';
/* lit(texte, simple) : null si vide, NaN si incompris. « 3,4 M$ », « 50k », « 50 000,00 », « 50,000.00 ». simple : taux et heures, la virgule est toujours une décimale. */
function lit(s,simple){s=String(s).toLowerCase().replace(/[\\s\\u00a0\\u202f$]/g,'').replace(/(\\/|par)?(h|heures?|an|année|semaine|sem)\\.?$/,'').replace(/[.,]$/,'');if(!s)return null;var q=s.match(/^(\\d{1,3})h(\\d{2})$/);if(q&&simple)return +q[1]+q[2]/60;var m=s.match(/^([\\d.,]+)(k|mille|m|millions?)?$/);if(!m)return NaN;
var n=m[1],x=m[2]?(m[2]==='k'||m[2]==='mille'?1e3:1e6):1;if(simple||x>1)return /^\\d*([.,]\\d+)?$/.test(n)?parseFloat(n.replace(',','.'))*x:NaN;
if(/^\\d+$/.test(n))return +n;if(/^\\d{1,3}(,\\d{3})+(\\.\\d{1,2})?$/.test(n))return parseFloat(n.replace(/,/g,''));if(/^\\d{1,3}(\\.\\d{3})+(,\\d{1,2})?$/.test(n))return parseFloat(n.replace(/\\./g,'').replace(',','.'));return /^\\d+[.,]\\d{1,2}$/.test(n)?parseFloat(n.replace(',','.')):NaN}
function r(x){return Math.floor(x*100+.5+1e-7)/100}function fr(x,d){d=d===undefined?2:d;var p=x.toFixed(d).split('.');return p[0].replace(/\\B(?=(\\d{3})+$)/g,NB)+(d?','+p[1]:'')}
function maj(fin){var h=E.mode.value==='h',pb=E.pb.checked,x=E.masse.value==='x',er={},SM=pb?T.salaire_minimum_pourboire:T.salaire_minimum;
$('l-a').hidden=h;$('l-h').hidden=!h;$('l-m').hidden=!x;$('l-p').hidden=!pb;$('smt').textContent=fr(SM);
function lu(k,simple,min,max,msg){var v=lit(E[k].value,simple);if(v===null||!(v>=min&&v<=max)){er[k]=msg;return 0}return v}
var hs=lu('heures',1,1,168,'Entrez un nombre d\\u2019heures entre 1 et 168.'),S=h?r(lu('taux',1,1,2000,'Entrez un taux horaire, par exemple 25,50.')*hs*52):r(lu('annuel',0,500,1e7,'Entrez un salaire annuel en chiffres, par exemple 50'+NB+'000.')),
P=pb?r(lu('pourb',0,0,20000,'Entrez un montant par semaine, par exemple 300.')*52):0,M=+E.masse.value,c=lit(E.cnesst.value,1);
if(x){M=lit(E.montant.value);if(M&&M<=10)M*=1e6;if(!(M>=T.fss.seuil_bas&&M<=T.fss.seuil_haut))er.montant='Entrez un montant entre 1 et 7,8 millions, par exemple 3'+NB+'400'+NB+'000. Sinon, changez la réponse précédente.'}
var moy=c===null;if(moy)c=T.cnesst.taux_moyen;else if(!(c>0&&c<=60))er.cnesst='Entrez un taux, par exemple 1,71.';
clearTimeout(tm);tm=setTimeout(function(){dire(er)},fin?0:900);['annuel','taux','heures','montant','cnesst','pourb'].forEach(function(k){if(!er[k]){$('e-'+k).hidden=true;$('e-'+k).textContent='';E[k].removeAttribute('aria-invalid')}});
if(Object.keys(er).length){['tot','c-sal','c-tot','c-rrq','c-rqap','c-ae','c-fss','c-cnt','c-cnesst'].forEach(function(i){$(i).textContent='\\u2014'});$('pct').textContent='\\u2014';$('sous').textContent='Un champ est à corriger.';$('alerte').hidden=true;$('fd').hidden=true;return}
var B=r(S+P),F=T.fss,g=F[E.prim.checked?'primaire_manufacturier':'autres'],a=Math.min(r(Math.max(Math.min(B,T.rrq.max_gains)-T.rrq.exemption,0)*T.rrq.taux),T.rrq.max_cotisation),b=Math.min(r(Math.max(Math.min(B,T.rrq2.plafond)-T.rrq.max_gains,0)*T.rrq2.taux),T.rrq2.max_cotisation);
var tf=M<=F.seuil_bas?g.taux_bas:M>=F.seuil_haut?F.taux_max:r(g.a+g.b*M/1e6);
var L={rrq:r(a+b),rqap:r(Math.min(B,T.rqap.max_gains)*T.rqap.taux),ae:r(Math.min(r(Math.min(B,T.ae.max_gains)*T.ae.taux_employe),T.ae.max_employe)*T.ae.multiple),fss:r(B*tf/100),cnt:r(Math.min(B,T.cnt.max_gains)*T.cnt.taux),cnesst:r(Math.min(B,T.cnesst.max_gains)*c/100)},t=0,k;
for(k in L){t+=L[k];$('c-'+k).textContent=fr(L[k])+NB+'$'}t=r(t);$('c-sal').textContent=fr(S)+NB+'$';$('r-pb').hidden=!P;$('c-pb').textContent=fr(P)+NB+'$';$('c-tot').textContent=fr(t)+NB+'$';$('pct').textContent=fr(100*t/S,1);$('tf').textContent=fr(tf);$('ts').textContent=fr(c);
$('tot').textContent=fr(S+t)+NB+'$';$('sous').textContent='soit '+fr((S+t)/12)+NB+'$ par mois et '+fr((S+t)/52/hs)+NB+'$ par heure payée';$('fd').hidden=M<=T.fdrcmo_seuil;
var w=S/52/hs,al=$('alerte');al.hidden=w>=SM-.005;al.textContent=al.hidden?'':'Attention : ce salaire équivaut à '+fr(w)+NB+'$ l\\u2019heure, sous le salaire minimum '+(pb?'des salariés au pourboire':'général')+' ('+fr(SM)+NB+'$).'+(pb?'':' Si la personne reçoit des pourboires, cochez la case : son minimum est de '+fr(T.salaire_minimum_pourboire)+NB+'$.')}
function dire(er){var k,m,p1;for(k in er){$('e-'+k).textContent=er[k];$('e-'+k).hidden=false;E[k].setAttribute('aria-invalid','true');m=er[k];if(!p1)p1=$('e-'+k)}if(p1)p1.scrollIntoView({block:'nearest'});
m=m||'Coût total : '+$('tot').textContent+' par année, '+$('sous').textContent+'. '+$('alerte').textContent+($('fd').hidden?'':' '+$('fd').textContent);if(dernier&&m!==dernier)$('dit').textContent=m;dernier=m}
f.addEventListener('input',function(){maj()});f.addEventListener('change',function(){maj(1)});f.addEventListener('submit',function(e){e.preventDefault();maj(1)});f.addEventListener('focusin',function(e){if(e.target.type==='text')setTimeout(function(){e.target.select()},0)});
$('smin').addEventListener('click',function(){E.taux.value=fr(E.pb.checked?T.salaire_minimum_pourboire:T.salaire_minimum);maj(1)});addEventListener('pageshow',function(){maj(1)});maj(1)})()</script>"""
    return {"path": "/calculateur-cout-employe-quebec/", "title": f"Combien coûte un employé au Québec en {an}?",
            "seo": f"Calculateur du coût d'un employé au Québec en {an}",
            "desc": f"Calculez le coût réel d'un employé au Québec en {an} : salaire, pourboires, RRQ, RQAP, assurance-emploi, FSS, normes du travail et CNESST. Gratuit.",
            "body": body, "js": js, "updated": t["verifie"], "court": "Calculateur du coût d'un employé"}


# ------------------------------------------------------------------ événements et agendas (.ics)

def _plage(e, ctx):
    a, b = e["debut"], e.get("fin") or e["debut"]
    if a == b:
        return ctx.fr_date(a)
    lien = "et" if (b - a).days == 1 else "au"
    if a.month == b.month:
        return f"{'1er' if a.day == 1 else a.day} {lien} {ctx.fr_date(b)}"
    return f"{ctx.fr_date(a).rsplit(' ', 1)[0]} {lien} {ctx.fr_date(b)}"


def evenements_a_venir(ctx):
    d = load("evenements.yml")
    for e in d["evenements"]:
        manque = [k for k in ("nom", "debut", "ville", "organisateur", "url", "resume", "theme", "verifie") if not e.get(k)]
        if manque:
            sys.exit(f"ERREUR : data/evenements.yml — {e.get('nom')} : champs manquants {manque}")
    L = sorted((e for e in d["evenements"] if (e.get("fin") or e["debut"]) >= ctx.today), key=lambda e: e["debut"])
    return L, d["mis_a_jour"]


def item_evenement(e, ctx):
    """Entrée d'agenda d'un événement : heures dans le titre, détails dans la description."""
    return {"uid": ctx.slugify(e["nom"]) + "-" + str(e["debut"]), "debut": e["debut"], "fin": e.get("fin") or e["debut"],
            "titre": e["nom"] + (f" ({e['heures']})" if e.get("heures") else ""), "lieu": ", ".join(x for x in (e.get("lieu"), e["ville"]) if x),
            "url": e["url"], "maj": e["verifie"],
            "details": f"{'Heures : ' + e['heures'] if e.get('heures') else 'Heures : à venir' if e.get('heures_a_venir') else 'Heures : voir la page de l’organisateur'}\n{e['resume']}\nOrganisateur : {e['organisateur']}\n{e['url']}"}


def evenements(ctx):
    L, upd = evenements_a_venir(ctx)
    an = L[0]["debut"].year if L else ctx.today.year
    villes = len({e["ville"] for e in L})
    out, mois = "", None
    for e in L:
        k = (e["debut"].year, e["debut"].month)
        if k != mois:
            out += ("</ul>" if mois else "") + f'<h2 class="section-title">{ctx.mois[k[1] - 1]} {k[0]}</h2><ul class="ev">'
            mois = k
        ou = ", ".join(x for x in (e.get("lieu"), e["ville"]) if x)
        out += f"""<li data-passe="{e.get('fin') or e['debut']}"><div class="day" aria-hidden="true"><b>{e['debut'].day}</b><small>{ctx.mois_c[e['debut'].month - 1]}</small></div>
<div><p class="meta"><span class="kicker">{esc(e['theme'])}</span></p><h3><a href="{esc(e['url'])}" rel="noopener">{esc(e['nom'])}</a></h3>
<p class="meta"><time datetime="{e['debut']}">{_plage(e, ctx)}</time>{', ' + esc(e['heures']) if e.get('heures') else ', heures à venir' if e.get('heures_a_venir') else ''} · {esc(ou)}<span class="left" data-deadline="{e['debut']}" data-fin="{e.get('fin') or e['debut']}" data-mot="dans"></span></p>
<p>{esc(e['resume'])}</p><p class="meta">Organisateur : {esc(e['organisateur'])}</p>{liens_agenda(item_evenement(e, ctx))}</div></li>"""
    out += "</ul>" if mois else "<p>Aucun événement confirmé pour le moment.</p>"
    prop = ("https://github.com/AntoninLaf/infopmequebec/issues/new?title=" + quote("Événement : ") + "&amp;body=" + quote(
        "Nom de l'événement :\n\nOrganisateur :\n\nDate et heures :\n\nLieu et ville :\n\nPublic visé (ouvert aux non-membres?) :\n\nPrix :\n\nPage officielle qui affiche la date :\n"))
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Événements pour entrepreneurs au Québec en {an}</h1>
<p class="meta">Mis à jour le <time datetime="{upd}">{ctx.fr_date(upd)}</time></p>
<p class="lead">Salons, forums et congrès utiles aux dirigeants de PME : {len(L)} événements dans {villes} villes, dont la date est confirmée par l'organisateur ou le lieu. Votre région n'y est pas? <a href="#proposer">Proposez un événement</a>.</p>
<p class="meta">Prix, inscription ou heures manquantes : informez-vous auprès de l'organisateur.</p>
{out}
{agenda_box("evenements.ics", "tous ces événements")}
<h2 id="proposer">Vous organisez un événement?</h2>
<p>L'ajout à la liste est gratuit. L'événement doit avoir lieu au Québec, s'adresser aux entrepreneurs ou aux dirigeants de PME et avoir une page officielle qui affiche sa date.</p>
<ol>
<li>Préparez le nom, l'organisateur, la date et les heures, le lieu, le public visé, le prix et l'adresse de la page officielle.</li>
<li><a href="{prop}" rel="noopener">Ouvrez le formulaire</a>. Il est sur GitHub : un compte gratuit est nécessaire, et votre message est public.</li>
<li>Nous vérifions la date sur votre page officielle, puis nous ajoutons l'événement à la liste.</li>
</ol>
<p>Vous exposez à l'extérieur du Québec? Une aide peut couvrir une partie de vos frais : voyez les <a href="/aides-exportation-tarifs-douaniers-pme-quebec/">aides à l'exportation</a>.</p>
<p class="disclaimer">Les dates et les lieux peuvent changer. Confirmez auprès de l'organisateur avant d'acheter un billet ou de vous déplacer.</p>
</article>"""
    return {"path": "/evenements-entrepreneurs-quebec/", "title": f"Événements pour entrepreneurs au Québec en {an}", "seo": f"Événements pour entrepreneurs et PME au Québec en {an}",
            "desc": f"Salons, forums et congrès {an} pour entrepreneurs et dirigeants de PME au Québec : dates, villes et liens officiels, confirmés auprès des organisateurs.",
            "body": body, "js": "", "updated": upd, "court": "Événements pour entrepreneurs"}


SITE = "https://infopmequebec.com"


def liens_agenda(it):
    """Ajout d'une seule date : Google (Android, ordinateur) ou fichier .ics (iPhone, Mac, Outlook)."""
    g = ("https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + quote(it["titre"]) + f"&dates={it['debut']:%Y%m%d}/{it['fin'] + timedelta(days=1):%Y%m%d}"
         + "&details=" + quote(it["details"]) + ("&location=" + quote(it["lieu"]) if it["lieu"] else ""))
    return (f'<p class="ag">Agenda : <a href="{esc(g)}" rel="noopener nofollow" aria-label="Ajouter à Google Agenda : {esc(it["titre"])}">Google</a> · '
            f'<a href="/agenda/{it["uid"]}.ics" aria-label="Ajouter à Apple ou Outlook : {esc(it["titre"])}">Apple ou Outlook</a></p>')


def agenda_box(fichier, quoi):
    u = f"{SITE}/{fichier}"
    copie = (f"var b=this;function k(){{b.textContent='Sélectionnez l’adresse ci-contre et copiez-la'}}try{{navigator.clipboard.writeText('{u}').then(function(){{b.textContent='Adresse copiée'}},k)}}catch(e){{k()}}")
    return (f'<aside class="box"><b>Recevez {quoi} dans votre agenda</b><p>Les nouvelles dates s\'ajoutent d\'elles-mêmes, sans courriel ni inscription.</p>'
            f'<p><strong>iPhone, Mac ou Outlook installé :</strong> <a href="webcal://infopmequebec.com/{fichier}">s\'abonner</a>.</p>'
            f'<p><strong>Google Agenda ou Outlook sur le Web, à l\'ordinateur :</strong> ajoutez un agenda à partir d\'une adresse Web, puis collez <code>{u}</code> <button class="lk" type="button" onclick="{esc(copie)}">Copier</button></p>'
            f"<p><strong>Téléphone Android :</strong> utilisez le lien « Google » sous chaque date.</p></aside>")


def ics(nom, items):
    """Agenda iCalendar d'événements d'une ou plusieurs journées. items : dict uid, debut, fin (incluse), titre, lieu, url, maj, details."""
    e = lambda s: str(s).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

    def plie(l):  # lignes de 75 octets au plus (RFC 5545)
        out, cur = [], ""
        for ch in l:
            if len((cur + ch).encode()) > (75 if not out else 74):
                out.append(cur)
                cur = ""
            cur += ch
        return "\r\n ".join(out + [cur])
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//InfoPME Quebec//FR", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", f"X-WR-CALNAME:{e(nom)}",
         "X-WR-TIMEZONE:America/Toronto", "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    for it in items:
        L += ["BEGIN:VEVENT", f"UID:{it['uid']}@infopmequebec.com", f"DTSTAMP:{it['maj']:%Y%m%d}T120000Z", f"DTSTART;VALUE=DATE:{it['debut']:%Y%m%d}",
              f"DTEND;VALUE=DATE:{it['fin'] + timedelta(days=1):%Y%m%d}", f"SUMMARY:{e(it['titre'])}"] + ([f"LOCATION:{e(it['lieu'])}"] if it["lieu"] else []) + [
              f"DESCRIPTION:{e(it['details'])}", f"URL:{it['url']}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    return ("\r\n".join(plie(x) for x in L + ["END:VCALENDAR"]) + "\r\n").encode("utf-8")
