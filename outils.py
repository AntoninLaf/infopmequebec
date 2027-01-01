"""Outils interactifs d'InfoPME Québec : trouveur de subventions, calculateur du coût d'un employé, événements.

Les données sont dans data/*.yml. Chaque page reste utile sans JavaScript : tout le contenu est dans le HTML,
le script ne fait que filtrer ou calculer. Rien n'est envoyé ni enregistré.
"""
import html
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

DATA = Path(__file__).parent / "data"
esc = lambda s: html.escape(str(s), quote=True)

BESOINS = {"investir": "Investir ou agrandir", "numerique": "Numérique et IA", "exporter": "Exporter",
           "tarifs": "Tarifs américains", "embaucher": "Embaucher", "former": "Former l'équipe",
           "etude": "Étude, conseil, innovation", "collectif": "Projet à plusieurs"}
SECTEURS = {"agricole": "Agriculture", "alimentaire": "Transformation alimentaire", "manufacturier": "Fabrication (manufacturier)",
            "metal": "Transformation des métaux", "techno": "Technologies", "construction": "Construction",
            "commerce": "Commerce de détail", "restauration": "Restauration", "tourisme": "Tourisme, hébergement, événements",
            "services": "Services et autres"}
REGIONS = {"01": "Bas-Saint-Laurent", "02": "Saguenay–Lac-Saint-Jean", "03": "Capitale-Nationale", "04": "Mauricie", "05": "Estrie",
           "06": "Montréal", "07": "Outaouais", "08": "Abitibi-Témiscamingue", "09": "Côte-Nord", "10": "Nord-du-Québec",
           "11": "Gaspésie–Îles-de-la-Madeleine", "12": "Chaudière-Appalaches", "13": "Laval", "14": "Lanaudière",
           "15": "Laurentides", "16": "Montérégie", "17": "Centre-du-Québec"}
CA = [("0", "Moins de 200 000 $"), ("200000", "200 000 $ à 1 M$"), ("1000000", "1 M$ à 2 M$"), ("2000001", "2 M$ à 2,5 M$"),
      ("2500000", "2,5 M$ à 50 M$"), ("50000001", "Plus de 50 M$")]
CA_BORNES = {"0": (0, 199999), "200000": (200000, 999999), "1000000": (1000000, 2000000), "2000001": (2000001, 2499999),
             "2500000": (2500000, 50000000), "50000001": (50000001, 10**12)}
EMP = [("1", "1 ou 2"), ("3", "3 à 10"), ("11", "11 à 50"), ("51", "51 à 99"), ("100", "100 à 250"), ("251", "251 à 499"), ("500", "500 et plus")]
EMP_BORNES = {"1": (1, 2), "3": (3, 10), "11": (11, 50), "51": (51, 99), "100": (100, 250), "251": (251, 499), "500": (500, 10**9)}
FORMES = {"subvention": "Non remboursable", "pret": "Aide remboursable", "mixte": "Remboursable ou non"}

CSS_BASE = """
.hook{margin:20px 0 0}.hook p{margin:0 0 8px;font-weight:700;color:var(--navy)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.chips a,.chips label{display:inline-flex;align-items:center;min-height:40px;padding:6px 14px;border:1px solid #b9c2cf;border-radius:20px;background:#fff;color:var(--navy);font-size:15px;font-weight:600;line-height:1.25;text-decoration:none;cursor:pointer}
.chips a:hover,.chips label:hover{border-color:var(--navy);background:var(--soft)}
.box{border:1px solid var(--line);border-top:3px solid var(--gold);background:var(--gold-bg);padding:16px 20px;margin:32px 0 0}.box b{display:block;font:700 19px/1.3 var(--serif);color:var(--navy)}.box p{margin:4px 0 8px;font-size:15px}.box a{font-weight:700}.lk{border:0;background:none;padding:4px 0;font:700 15px var(--sans);color:var(--navy-2);text-decoration:underline;cursor:pointer}.lk:hover{color:var(--gold-ink)}
@media(max-width:640px){.chips a,.chips label{font-size:14px;padding:6px 12px}}
"""

CSS_OUTIL = """
.chips input{position:absolute;opacity:0;width:1px;height:1px}.chips input:checked+label{background:var(--navy);border-color:var(--navy);color:#fff}.chips input:focus-visible+label{outline:3px solid var(--gold);outline-offset:2px}
.f{background:var(--soft);border-top:3px solid var(--navy);padding:18px 20px 20px;margin:20px 0}.f fieldset{border:0;padding:0;margin:0 0 16px;min-width:0}.f legend,.f .l{display:block;font-weight:700;color:var(--navy);font-size:15px;padding:0;margin-bottom:6px}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}.f select,.f input[type=text]{width:100%;min-height:44px;padding:8px 10px;border:1px solid #8d98a7;border-radius:3px;background:#fff;color:var(--ink);font:16px var(--sans)}
.f .h{display:block;color:var(--muted);font-size:13px;line-height:1.45;margin-top:4px}.f summary{cursor:pointer;font-weight:700;color:var(--navy);font-size:15px;padding:8px 0;margin-bottom:4px}.ck{display:flex;gap:10px;align-items:center;min-height:40px;font-size:15px;margin-top:10px}.ck input{width:20px;height:20px;flex:none;margin:0;accent-color:var(--navy)}
.btn{min-height:40px;padding:6px 14px;border:1px solid var(--navy);border-radius:3px;background:#fff;color:var(--navy);font:700 14px var(--sans);cursor:pointer}.btn:hover{background:var(--navy);color:#fff}
.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin:22px 0 8px}.bar h2{margin:0;font:700 20px/1.3 var(--serif);color:var(--navy)}
.res{list-style:none;padding:0;margin:0}.res>li{border:1px solid var(--line);border-left:4px solid var(--navy);padding:14px 18px;margin:0 0 12px}.res>li.ferme{border-left-color:#b9c2cf}.res>li[hidden]{display:none}
.res h3{margin:2px 0 4px;font-size:19px}.res h3 a{color:var(--navy);text-decoration:none}.res h3 a:hover{text-decoration:underline}.res p{margin:4px 0 0;font-size:15px;line-height:1.5}.res .org{font-size:13px;color:var(--muted);margin:0}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.tg{font-size:13px;font-weight:700;line-height:1.5;padding:2px 9px;border-radius:2px;background:#e7eaef;color:#39424e}.tg.ok{background:#e3f1e7;color:#1b5e33}.tg.wa{background:#fdf0d5;color:#734c00}.tg[hidden]{display:none}
.big{background:var(--navy);color:#fff;padding:18px 20px;margin:20px 0 0}.big b{display:block;font:700 38px/1.15 var(--serif)}.big span{color:#cfd8e3;font-size:15px}.warn{background:#fdf0d5;color:#734c00;padding:10px 14px;margin:0;font-size:15px}
.calc td:last-child,.calc th:last-child{text-align:right;white-space:nowrap}.calc tr.tot td{font-weight:700;background:var(--gold-bg)}
.ev{list-style:none;padding:0;margin:0}.ev li{display:grid;grid-template-columns:74px 1fr;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}.ev .day{text-align:center;border:2px solid var(--navy);border-radius:2px;line-height:1.1;padding:6px 0;align-self:start}.ev .day b{display:block;font-family:var(--serif);font-size:28px;color:var(--navy)}.ev .day small{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ev h3{margin:0 0 2px;font-size:19px}.ev p{margin:3px 0 0;font-size:15px;line-height:1.5}.ev .meta{font-size:14px;margin:0}
@media(max-width:640px){.fg{grid-template-columns:1fr}.f{margin-left:-20px;margin-right:-20px}.ev li{grid-template-columns:60px 1fr;gap:12px}.ev .day b{font-size:22px}.big b{font-size:32px}}
"""

OUTILS = [
    {"path": "/trouver-subvention-pme/", "court": "Trouver une subvention", "resume": "Besoin, secteur, région, taille : voyez les programmes qui correspondent à votre entreprise."},
    {"path": "/calculateur-cout-employe-quebec/", "court": "Calculateur du coût d'un employé", "resume": "Salaire et charges sociales de l'employeur en 2027, ligne par ligne."},
    {"path": "/evenements-entrepreneurs-quebec/", "court": "Événements pour entrepreneurs", "resume": "Salons, forums et congrès au Québec, confirmés auprès des organisateurs."},
]


def load(name):
    return yaml.safe_load((DATA / name).read_text(encoding="utf-8"))


def chips_home():
    return ('<div class="hook"><p>De quoi votre entreprise a-t-elle besoin?</p><ul class="chips">' + "".join(
        f'<li><a href="/trouver-subvention-pme/?besoin={k}">{esc(v)}</a></li>' for k, v in BESOINS.items()) + "</ul></div>")


def tool_box(category):
    if category == "emploi":
        t, p, h, l = ("Combien coûte vraiment un employé?", "Entrez un salaire : le calculateur ajoute les cotisations de l'employeur de 2027.",
                      "/calculateur-cout-employe-quebec/", "Ouvrir le calculateur →")
    elif category in ("subventions", "numerique", "regles", "appels-offres"):
        t, p, h, l = ("Ce programme n'est pas pour vous?", "Répondez à quelques questions et voyez les autres aides offertes à votre entreprise.",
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


def trouveur(ctx):
    progs, cards, warn = load("programmes.yml"), [], []
    for p in progs:
        src = ctx.by_slug.get(p["page"])
        if not src:
            sys.exit(f"ERREUR : data/programmes.yml — page inconnue {p['page']}")
        for b in p["besoins"]:
            if b not in BESOINS and b != "evenement":
                sys.exit(f"ERREUR : data/programmes.yml — besoin inconnu {b}")
        dl, aut = src.get("deadline"), p.get("autorise_avant")
        etat, tag = 0, '<span class="tg ok">Demandes acceptées</span>'
        if p.get("ferme"):
            etat, tag = 2, f'<span class="tg">{esc(p["ferme"])}</span>'
        elif dl and dl < ctx.today:
            etat, tag = 2, f'<span class="tg">Fermé depuis le {ctx.fr_date(dl)}{"; " + esc(p["prochaine"]) if p.get("prochaine") else ""}</span>'
        elif p.get("a_confirmer"):
            etat, tag = 1, f'<span class="tg wa">{esc(p["a_confirmer"])}</span>'
        elif aut and aut < ctx.today:
            etat, tag = 1, '<span class="tg wa">Reconduction à confirmer</span>'
            warn.append(p["nom"])
        elif dl:
            tag = f'<span class="tg ok">Date limite : {ctx.fr_date(dl)}<span data-deadline="{dl}"></span></span>'
        elif aut:
            tag += f'<span class="tg wa">À faire autoriser au plus tard le {ctx.fr_date(aut)}</span>'
        if p.get("regions"):
            tag += '<span class="tg wa" data-lieu>Certaines régions seulement</span>'
        d = {"b": p["besoins"], "s": _regle(p.get("secteurs"), SECTEURS), "r": _regle(p.get("regions"), REGIONS),
             "c": _bornes(p.get("ca"), CA_BORNES), "e": _bornes(p.get("employes"), EMP_BORNES), "f": p["forme"], "x": etat}
        cards.append((etat, str(dl or "9999"), f"""<li{' class="ferme"' if etat == 2 else ''} data-p="{esc(json.dumps(d, separators=(',', ':')))}">
<p class="org">{esc(p['organisme'])}</p><h3><a href="{src['path']}">{esc(p['nom'])}</a></h3>
<p><strong>{esc(p['montant'])}</strong></p><p>{esc(p['condition'])}</p>
<div class="tags">{tag}<span class="tg">{FORMES[p['forme']]}</span><span class="tg wa" data-v hidden></span></div></li>"""))
    cards.sort(key=lambda c: c[:2])
    opt = lambda items, vide: f'<option value="">{vide}</option>' + "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in items)
    chips = "".join(f'<li><input type="radio" name="besoin" id="b-{k}" value="{k}"><label for="b-{k}">{esc(v)}</label></li>'
                    for k, v in [("", "Tous")] + list(BESOINS.items())).replace('id="b-" value=""', 'id="b-" value="" checked')
    n_ouverts = sum(1 for c in cards if c[0] == 0)
    upd = max(ctx.by_slug[p["page"]]["updated"] for p in progs)
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Quelle subvention pour votre PME?</h1>
<p class="lead">Répondez à une question ou à toutes : la liste se met à jour. L'outil compare {len(progs)} programmes du Québec et d'Ottawa, dont {n_ouverts} acceptent des demandes en ce moment.</p>
<form class="f" id="trouveur">
<fieldset><legend>Votre besoin</legend><ul class="chips">{chips}</ul></fieldset>
<details id="plus" open><summary>Préciser : secteur, région, taille</summary><div class="fg">
<label><span class="l">Votre secteur</span><select name="secteur">{opt(SECTEURS.items(), "Tous les secteurs")}</select></label>
<label><span class="l">Votre région</span><select name="region">{opt(sorted(REGIONS.items(), key=lambda x: x[1].replace("É", "E")), "Tout le Québec")}</select></label>
<label><span class="l">Chiffre d'affaires annuel</span><select name="ca">{opt(CA, "Je ne précise pas")}</select></label>
<label><span class="l">Nombre d'employés</span><select name="employes">{opt(EMP, "Je ne précise pas")}</select></label>
</div>
<label class="ck"><input type="checkbox" name="nr" value="1">Seulement l'aide non remboursable, en tout ou en partie</label>
<label class="ck"><input type="checkbox" name="ouvert" value="1">Seulement les programmes ouverts</label></details>
<span class="h">Vos réponses ne sont ni envoyées ni enregistrées.</span>
</form>
<div class="bar"><h2 id="compte" aria-live="polite">{len(progs)} programmes</h2><button class="btn" type="button" id="reset" hidden>Tout effacer</button></div>
<p id="vide" hidden>Aucun programme suivi ne correspond à toutes ces réponses. Élargissez un critère, ou consultez votre MRC ou votre service de développement économique : certaines aides locales ne sont pas dans cet outil.</p>
<ul class="res" id="res">{"".join(c[2] for c in cards)}</ul>
<h2>Comment lire les résultats</h2>
<ul>
<li><strong>À vérifier</strong> : le programme est possible, mais une règle ne vise qu'une partie de votre secteur, de votre région ou de votre tranche de taille. Lisez l'article, puis confirmez auprès de l'organisme.</li>
<li><strong>À faire autoriser au plus tard le…</strong> : la demande doit être acceptée, pas seulement déposée, avant cette date.</li>
<li><strong>Non remboursable</strong> : une subvention ou une contribution que vous ne remettez pas si vous respectez l'entente.</li>
</ul>
<h2>D'où viennent ces informations?</h2>
<p>Chaque fiche résume un article d'InfoPME Québec, vérifié à la source officielle. L'outil donne une première idée : il ne confirme pas votre admissibilité et ne couvre pas toutes les aides, notamment les fonds locaux des MRC et les crédits d'impôt. Pour une vue d'ensemble, voyez le <a href="/subventions-pme-quebec/">guide des subventions pour PME</a> et le <a href="/calendrier/">calendrier des dates limites</a>.</p>
</article>"""
    js = """<script>(function(){var f=document.getElementById('trouveur'),ul=document.getElementById('res'),L=[].slice.call(ul.children).map(function(e,i){return{e:e,i:i,d:JSON.parse(e.dataset.p)}}),N={s:'votre secteur',r:'votre région',c:"votre chiffre d'affaires",e:"votre nombre d'employés"},K=['besoin','secteur','region','ca','employes','nr','ouvert'];
function val(k){var x=f.elements[k];return x.type==='checkbox'?(x.checked?'1':''):x.value}
function maj(url){var v={};K.forEach(function(k){v[k]=val(k)});var n=0,m=[];L.forEach(function(o){var d=o.d,ok=true,q=[];if(v.besoin&&d.b.indexOf(v.besoin)<0)ok=false;if(v.nr&&d.f==='pret')ok=false;if(v.ouvert&&d.x===2)ok=false;[['s',v.secteur],['r',v.region],['c',v.ca],['e',v.employes]].forEach(function(t){if(!t[1])return;var r=d[t[0]][t[1]];if(!r)ok=false;else if(r===2)q.push(N[t[0]])});o.e.hidden=!ok;var g=o.e.querySelector('[data-v]'),z=o.e.querySelector('[data-lieu]');if(z)z.hidden=!!v.region;g.hidden=!q.length;g.textContent='À vérifier : '+q.join(', ');o.k=(d.x===2?100:0)+q.length;if(ok){n++;m.push(o)}});
L.slice().sort(function(a,b){return a.k-b.k||a.i-b.i}).forEach(function(o){ul.appendChild(o.e)});
var any=K.some(function(k){return v[k]});document.getElementById('compte').textContent=n===0?'Aucun programme':n===1?'1 programme':n+' programmes';document.getElementById('vide').hidden=n>0;document.getElementById('reset').hidden=!any;
if(url&&history.replaceState){var p=K.filter(function(k){return v[k]}).map(function(k){return k+'='+encodeURIComponent(v[k])}).join('&');history.replaceState(null,'',location.pathname+(p?'?'+p:''))}}
new URLSearchParams(location.search).forEach(function(x,k){if(K.indexOf(k)<0)return;var e=f.elements[k];if(e.type==='checkbox')e.checked=x==='1';else e.value=x});
if(innerWidth<641&&!K.slice(1).some(val))document.getElementById('plus').open=false;f.addEventListener('change',function(){maj(1)});f.addEventListener('submit',function(e){e.preventDefault()});document.getElementById('reset').addEventListener('click',function(){f.reset();maj(1)});maj()})()</script>"""
    if warn:
        print(f"AVERTISSEMENT : data/programmes.yml — cadre échu, à mettre à jour : {', '.join(warn)}")
    return {"path": "/trouver-subvention-pme/", "title": "Quelle subvention pour votre PME?", "seo": "Trouver une subvention pour votre PME au Québec : outil gratuit",
            "desc": f"Outil gratuit : indiquez votre besoin, votre secteur, votre région et votre taille, et voyez lesquels des {len(progs)} programmes d'aide aux PME vous correspondent.",
            "body": body, "js": js, "updated": upd, "court": "Trouver une subvention"}


# ------------------------------------------------------------------ calculateur

def cout_employe(t, salaire, masse=0, primaire=False, cnesst=None):
    """Cotisations de l'employeur pour un an. Même calcul que le script de la page (comparés dans les tests)."""
    r = lambda x: int(x * 100 + 0.5 + 1e-7) / 100
    rrq = min(r(max(min(salaire, t["rrq"]["max_gains"]) - t["rrq"]["exemption"], 0) * t["rrq"]["taux"]), t["rrq"]["max_cotisation"])
    rrq2 = min(r(max(min(salaire, t["rrq2"]["plafond"]) - t["rrq"]["max_gains"], 0) * t["rrq2"]["taux"]), t["rrq2"]["max_cotisation"])
    rqap = r(min(salaire, t["rqap"]["max_gains"]) * t["rqap"]["taux"])
    ae = r(min(r(min(salaire, t["ae"]["max_gains"]) * t["ae"]["taux_employe"]), t["ae"]["max_employe"]) * t["ae"]["multiple"])
    g = t["fss"]["primaire_manufacturier" if primaire else "autres"]
    tf = g["taux_bas"] if masse <= t["fss"]["seuil_bas"] else t["fss"]["taux_max"] if masse >= t["fss"]["seuil_haut"] else r(g["a"] + g["b"] * masse / 1e6)
    fss = r(salaire * tf / 100)
    cnt = r(min(salaire, t["cnt"]["max_gains"]) * t["cnt"]["taux"])
    sst = r(min(salaire, t["cnesst"]["max_gains"]) * (t["cnesst"]["taux_moyen"] if cnesst is None else cnesst) / 100)
    L = {"rrq": r(rrq + rrq2), "rqap": rqap, "ae": ae, "fss": fss, "cnt": cnt, "cnesst": sst}
    return L, tf, r(sum(L.values()))


def fr(x, d=2):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


NOMS = {"rrq": "RRQ (Régime de rentes du Québec)", "rqap": "RQAP (assurance parentale)", "ae": "Assurance-emploi",
        "fss": "FSS (Fonds des services de santé)", "cnt": "Normes du travail", "cnesst": "CNESST (santé et sécurité du travail)"}


def calculateur(ctx):
    t = load("taux-paie.yml")
    an, ex = t["annee"], 50000
    L, tf, tot = cout_employe(t, ex)
    lignes = "".join(f'<tr><td>{NOMS[k]}</td><td id="c-{k}">{fr(v)} $</td></tr>' for k, v in L.items())
    sal = (40000, 60000, 80000, 100000)
    calc = [cout_employe(t, x) for x in sal]
    ex_rows = "".join(f"<tr><td>{fr(x, 0)} $</td><td>{fr(c[2])} $</td><td>{fr(100 * c[2] / x, 1)} %</td><td>{fr(x + c[2])} $</td></tr>" for x, c in zip(sal, calc))
    smin = fr(t["salaire_minimum"])
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Combien coûte un employé au Québec en {an}?</h1>
<p class="lead">Entrez un salaire : le calculateur ajoute les cotisations que l'employeur doit payer en {an} et donne le coût total par année, par mois et par heure.</p>
<form class="f" id="calc">
<fieldset><legend>Je connais</legend><ul class="chips"><li><input type="radio" name="mode" id="m-a" value="a" checked><label for="m-a">Le salaire annuel</label></li><li><input type="radio" name="mode" id="m-h" value="h"><label for="m-h">Le taux horaire</label></li></ul></fieldset>
<div class="fg">
<label id="l-a"><span class="l">Salaire annuel brut ($)</span><input type="text" inputmode="decimal" name="annuel" value="{fr(ex, 0)}" autocomplete="off"></label>
<label id="l-h" hidden><span class="l">Taux horaire ($)</span><input type="text" inputmode="decimal" name="taux" value="25,00" autocomplete="off"></label>
<label><span class="l">Heures par semaine</span><input type="text" inputmode="decimal" name="heures" value="40" autocomplete="off"></label>
<label><span class="l">Masse salariale totale de l'entreprise</span><select name="masse"><option value="0">1 M$ ou moins</option><option value="x">Entre 1 M$ et 7,8 M$</option><option value="7800000">7,8 M$ ou plus</option></select></label>
<label id="l-m" hidden><span class="l">Montant de la masse salariale ($)</span><input type="text" inputmode="decimal" name="montant" value="2 000 000" autocomplete="off"></label>
<label><span class="l">Votre taux CNESST ($ par 100 $)</span><input type="text" inputmode="decimal" name="cnesst" value="{fr(t['cnesst']['taux_moyen'])}" autocomplete="off"><span class="h">{fr(t['cnesst']['taux_moyen'])} $ est le taux moyen de {an}. Le vôtre vous est envoyé par la CNESST.</span></label>
</div>
<label class="ck"><input type="checkbox" name="prim" value="1">Mon entreprise est du secteur primaire ou manufacturier</label>
<span class="h">Vos chiffres ne sont ni envoyés ni enregistrés.</span>
</form>
<p class="warn" id="alerte" hidden></p>
<div class="big" aria-live="polite"><span>Coût total par année</span><b id="tot">{fr(ex + tot)} $</b><span id="sous">soit {fr((ex + tot) / 12)} $ par mois et {fr((ex + tot) / 52 / 40)} $ par heure payée</span></div>
<table class="calc"><thead><tr><th>Élément</th><th>Par année</th></tr></thead><tbody>
<tr><td>Salaire brut</td><td id="c-sal">{fr(ex)} $</td></tr>{lignes}
<tr class="tot"><td>Cotisations de l'employeur (<span id="pct">{fr(100 * tot / ex, 1)}</span> % du salaire)</td><td id="c-tot">{fr(tot)} $</td></tr></tbody></table>
<p class="meta" id="note">Taux du FSS utilisé : <span id="tf">{fr(tf)}</span> %.<span id="fd" hidden> Votre masse salariale dépasse 2 M$ : vous devez aussi consacrer 1 % de celle-ci à la formation, ou verser la différence au Fonds de la main-d'œuvre (FDRCMO).</span></p>
<h2>Exemples pour quatre salaires en {an}</h2>
<p>Calcul pour une entreprise dont la masse salariale est de 1 M$ ou moins, hors des secteurs primaire et manufacturier, au taux moyen de la CNESST.</p>
{ctx.tables(f"<table><thead><tr><th>Salaire annuel</th><th>Cotisations de l'employeur</th><th>Part du salaire</th><th>Coût total</th></tr></thead><tbody>{ex_rows}</tbody></table>")}
<h2>Ce que le calcul comprend</h2>
<p>Le calculateur applique les taux et maximums de {an} du RRQ, du RQAP, de l'assurance-emploi, du Fonds des services de santé (FSS), des normes du travail et de la CNESST. Chaque taux, avec sa source officielle, est expliqué dans notre page <a href="/cotisations-employeur-quebec/">cotisations de l'employeur au Québec</a>.</p>
<h2>Ce qu'il ne comprend pas</h2>
<ul>
<li>Les assurances collectives, le régime de retraite, l'équipement, la formation et le recrutement.</li>
<li>Le remplacement pendant les vacances et les congés. Le coût est calculé par heure payée, pas par heure travaillée.</li>
<li>Les cas particuliers : employé exempté d'une cotisation, année incomplète, congé de cotisation au FSS, entreprise de compétence fédérale. Votre logiciel de paie ou votre comptable donne le montant exact.</li>
</ul>
<h2>Comment réduire ce coût?</h2>
<ul>
<li>La <a href="/subvention-salariale-services-quebec-embauche-pme/">subvention salariale de Services Québec</a> peut rembourser jusqu'à 50 % du salaire pendant 30 semaines en général, pour une personne admissible.</li>
<li><a href="/emplois-ete-canada-2027-date-limite/">Emplois d'été Canada</a> aide les entreprises de 50 employés ou moins à embaucher des jeunes l'été.</li>
<li>D'autres aides existent selon votre secteur et votre région : <a href="/trouver-subvention-pme/">trouvez une subvention</a>.</li>
</ul>
<p class="disclaimer">Estimation à titre indicatif, à partir des taux officiels vérifiés le {ctx.fr_date(t['verifie'])}. Une erreur? <a href="/corrections/">Signalez-la</a>.</p>
</article>"""
    js = "<script>(function(){var T=" + json.dumps({k: v for k, v in t.items() if k != "verifie"}, separators=(",", ":")) + """,f=document.getElementById('calc'),$=function(i){return document.getElementById(i)},E=f.elements;
function num(s){s=String(s).replace(/[\\s\\u00a0\\u202f$]/g,'');var v=s.lastIndexOf(','),p=s.lastIndexOf('.');if(v>p){s=s.replace(/\\./g,'');s=/^\\d{1,3}(,\\d{3})+$/.test(s)?s.replace(/,/g,''):s.replace(',','.')}else{s=s.replace(/,/g,'');if(/^\\d{1,3}(\\.\\d{3})+$/.test(s))s=s.replace(/\\./g,'')}var n=parseFloat(s);return isFinite(n)&&n>0?n:0}
function r(x){return Math.floor(x*100+.5+1e-7)/100}function fr(x,d){d=d===undefined?2:d;var p=x.toFixed(d).split('.');return p[0].replace(/\\B(?=(\\d{3})+$)/g,'\\u00a0')+(d?','+p[1]:'')}
function maj(){var h=E.mode.value==='h',hs=num(E.heures.value)||40;$('l-a').hidden=h;$('l-h').hidden=!h;$('l-m').hidden=E.masse.value!=='x';
var S=r(h?num(E.taux.value)*hs*52:num(E.annuel.value)),M=E.masse.value==='x'?num(E.montant.value):+E.masse.value,c=num(E.cnesst.value),g=T.fss[E.prim.checked?'primaire_manufacturier':'autres'],F=T.fss;
var a=Math.min(r(Math.max(Math.min(S,T.rrq.max_gains)-T.rrq.exemption,0)*T.rrq.taux),T.rrq.max_cotisation),b=Math.min(r(Math.max(Math.min(S,T.rrq2.plafond)-T.rrq.max_gains,0)*T.rrq2.taux),T.rrq2.max_cotisation);
var tf=M<=F.seuil_bas?g.taux_bas:M>=F.seuil_haut?F.taux_max:r(g.a+g.b*M/1e6);
var L={rrq:r(a+b),rqap:r(Math.min(S,T.rqap.max_gains)*T.rqap.taux),ae:r(Math.min(r(Math.min(S,T.ae.max_gains)*T.ae.taux_employe),T.ae.max_employe)*T.ae.multiple),fss:r(S*tf/100),cnt:r(Math.min(S,T.cnt.max_gains)*T.cnt.taux),cnesst:r(Math.min(S,T.cnesst.max_gains)*c/100)},t=0,k;
for(k in L){t+=L[k];$('c-'+k).textContent=fr(L[k])+'\\u00a0$'}t=r(t);$('c-sal').textContent=fr(S)+'\\u00a0$';$('c-tot').textContent=fr(t)+'\\u00a0$';$('pct').textContent=S?fr(100*t/S,1):'0';$('tf').textContent=fr(tf);
$('tot').textContent=fr(S+t)+'\\u00a0$';$('sous').textContent='soit '+fr((S+t)/12)+'\\u00a0$ par mois et '+fr((S+t)/52/hs)+'\\u00a0$ par heure payée';$('fd').hidden=M<=T.fdrcmo_seuil;
var w=S/52/hs,al=$('alerte');al.hidden=!(S&&w<T.salaire_minimum-.005);al.textContent='Ce salaire équivaut à '+fr(w)+'\\u00a0$ l\\u2019heure, sous le taux général du salaire minimum ('+fr(T.salaire_minimum)+'\\u00a0$). Un taux différent existe pour les salariés au pourboire.'}
f.addEventListener('input',maj);f.addEventListener('change',maj);f.addEventListener('submit',function(e){e.preventDefault()});maj()})()</script>"""
    return {"path": "/calculateur-cout-employe-quebec/", "title": f"Combien coûte un employé au Québec en {an}?",
            "seo": f"Calculateur du coût d'un employé au Québec en {an}",
            "desc": f"Calculez le coût réel d'un employé au Québec en {an} : salaire, RRQ, RQAP, assurance-emploi, FSS, normes du travail et CNESST. Gratuit, sans inscription.",
            "body": body, "js": js, "updated": t["verifie"], "court": "Calculateur du coût d'un employé"}


# ------------------------------------------------------------------ événements et agendas (.ics)

def _plage(e, ctx):
    a, b = e["debut"], e.get("fin") or e["debut"]
    if a == b:
        return ctx.fr_date(a)
    if a.month == b.month:
        return f"{'1er' if a.day == 1 else a.day} au {ctx.fr_date(b)}"
    return f"{ctx.fr_date(a).rsplit(' ', 1)[0]} au {ctx.fr_date(b)}"


def evenements_a_venir(ctx):
    d = load("evenements.yml")
    for e in d["evenements"]:
        manque = [k for k in ("nom", "debut", "ville", "organisateur", "url", "resume", "theme", "verifie") if not e.get(k)]
        if manque:
            sys.exit(f"ERREUR : data/evenements.yml — {e.get('nom')} : champs manquants {manque}")
    L = sorted((e for e in d["evenements"] if (e.get("fin") or e["debut"]) >= ctx.today), key=lambda e: e["debut"])
    return L, d["mis_a_jour"]


def evenements(ctx):
    L, upd = evenements_a_venir(ctx)
    an = L[0]["debut"].year if L else ctx.today.year
    out, mois = "", None
    for e in L:
        k = (e["debut"].year, e["debut"].month)
        if k != mois:
            out += ("</ul>" if mois else "") + f'<h2 class="section-title">{ctx.mois[k[1] - 1]} {k[0]}</h2><ul class="ev">'
            mois = k
        ou = ", ".join(x for x in (e.get("lieu"), e["ville"]) if x)
        out += f"""<li><div class="day" aria-hidden="true"><b>{e['debut'].day}</b><small>{ctx.mois_c[e['debut'].month - 1]}</small></div>
<div><p class="meta"><span class="kicker">{esc(e['theme'])}</span></p><h3><a href="{esc(e['url'])}" rel="noopener">{esc(e['nom'])}</a></h3>
<p class="meta"><time datetime="{e['debut']}">{_plage(e, ctx)}</time>{', ' + esc(e['heures']) if e.get('heures') else ''} · {esc(ou)}<span class="left" data-deadline="{e['debut']}" data-fin="{e.get('fin') or e['debut']}" data-mot="dans"></span></p>
<p>{esc(e['resume'])}</p><p class="meta">Organisateur : {esc(e['organisateur'])}</p></div></li>"""
    out += "</ul>" if mois else "<p>Aucun événement confirmé pour le moment.</p>"
    prop = ("https://github.com/AntoninLaf/infopmequebec/issues/new?title=%C3%89v%C3%A9nement%20%3A%20&amp;body=Nom%20%3A%0A%0ADate%20et%20heures%20%3A%0A%0A"
            "Lieu%20et%20ville%20%3A%0A%0APublic%20vis%C3%A9%20%3A%0A%0APage%20officielle%20de%20l%27%C3%A9v%C3%A9nement%20%3A%0A")
    body = f"""<article>
<a class="kicker" href="/outils/">Outil gratuit</a>
<h1>Événements pour entrepreneurs au Québec en {an}</h1>
<p class="meta">Mis à jour le <time datetime="{upd}">{ctx.fr_date(upd)}</time></p>
<p class="lead">Salons, forums et congrès utiles aux dirigeants de PME, partout au Québec. Chaque date est confirmée auprès de l'organisateur ou du lieu de l'événement.</p>
{agenda_box("evenements.ics", "ces événements")}
{out}
<h2>Vous organisez un événement?</h2>
<p>L'inscription est gratuite. L'événement doit avoir lieu au Québec, s'adresser aux entrepreneurs ou aux dirigeants de PME et avoir une page officielle avec sa date. <a href="{prop}" rel="noopener">Proposez votre événement</a> (un compte GitHub gratuit est nécessaire, et la proposition est publique).</p>
<p>Une aide peut couvrir une partie de vos frais de salon ou de mission à l'extérieur du Québec : voyez les <a href="/aides-exportation-tarifs-douaniers-pme-quebec/">aides à l'exportation</a>.</p>
<p class="disclaimer">Les dates et les lieux peuvent changer. Confirmez auprès de l'organisateur avant d'acheter un billet ou de vous déplacer.</p>
</article>"""
    return {"path": "/evenements-entrepreneurs-quebec/", "title": f"Événements pour entrepreneurs au Québec en {an}", "seo": f"Événements pour entrepreneurs et PME au Québec en {an}",
            "desc": f"Salons, forums et congrès {an} pour entrepreneurs et dirigeants de PME au Québec : dates, villes et liens officiels, confirmés auprès des organisateurs.",
            "body": body, "js": "", "updated": upd, "court": "Événements pour entrepreneurs"}


def agenda_box(fichier, quoi):
    u = f"https://infopmequebec.com/{fichier}"
    copie = f"navigator.clipboard.writeText('{u}').then(()=>this.textContent='Adresse copiée')"
    return (f'<aside class="box"><b>Ajoutez {quoi} à votre agenda</b><p>Outlook et Apple : <a href="webcal://infopmequebec.com/{fichier}">s\'abonner en un clic</a>. '
            f'Google Agenda, sur ordinateur : « Autres agendas », « À partir de l\'URL », puis collez cette adresse : <button class="lk" type="button" onclick="{esc(copie)}">Copier l\'adresse</button></p>'
            f"<p>Les nouvelles dates s'ajoutent d'elles-mêmes, sans courriel ni inscription.</p></aside>")


def ics(nom, items):
    """Agenda iCalendar d'événements d'une ou plusieurs journées. items : (uid, début, fin incluse, titre, lieu, url, modifié)."""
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
    for uid, a, b, titre, lieu, url, mod in items:
        L += ["BEGIN:VEVENT", f"UID:{uid}@infopmequebec.com", f"DTSTAMP:{mod:%Y%m%d}T120000Z", f"DTSTART;VALUE=DATE:{a:%Y%m%d}",
              f"DTEND;VALUE=DATE:{b + timedelta(days=1):%Y%m%d}", f"SUMMARY:{e(titre)}"] + ([f"LOCATION:{e(lieu)}"] if lieu else []) + [
              f"DESCRIPTION:{e(url)}", f"URL:{url}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    return "\r\n".join(plie(x) for x in L + ["END:VCALENDAR"]) + "\r\n"
