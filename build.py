#!/usr/bin/env python3
"""Générateur statique d'InfoPME Québec.

Usage : python3 build.py
Lit content/ et écrit le site complet dans docs/ (servi par GitHub Pages).
Échoue (code 1) si un lien interne est brisé ou si un article est incomplet.
"""
import html
import json
import math
import re
import shutil
import sys
from datetime import date, datetime
from email.utils import format_datetime
from pathlib import Path
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import markdown
import yaml

import outils

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
CONFIG = yaml.safe_load((ROOT / "site.yml").read_text(encoding="utf-8"))
BASE = CONFIG["url"].rstrip("/")
TZ = ZoneInfo("America/Toronto")
TODAY = datetime.now(TZ).date()  # date de Montréal, pas celle du serveur (UTC)

REQUIRED = ["title", "description", "date", "category", "sources", "verified"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]


def fr_date(d):
    d = to_date(d)
    return f"{d.day}{'er' if d.day == 1 else ''} {MOIS[d.month - 1]} {d.year}"


def to_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return date.fromisoformat(str(v))


def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def read_md(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"ERREUR : front matter manquant dans {path}")
    meta = yaml.safe_load(m.group(1)) or {}
    if re.search(r"^ {1,3}[-*+] ", m.group(2), re.M):  # sinon la sous-puce s'affiche au même niveau que sa puce
        sys.exit(f"ERREUR : {path.name} — une sous-puce doit être décalée de 4 espaces")
    md = markdown.Markdown(extensions=["tables", "attr_list", "sane_lists", "toc"],
                           extension_configs={"toc": {"slugify": lambda v, sep: slugify(v)}})
    body = responsive_tables(md.convert(m.group(2)))
    if re.search(r"<p>\s*\|", body):  # ligne de tableau isolée par une ligne vide
        sys.exit(f"ERREUR : {path.name} — tableau brisé (ligne vide au milieu ou en-tête manquant)")
    meta["toc"] = [(t["id"], t["name"]) for t in md.toc_tokens if t["level"] == 2]
    return meta, body


def iso(d):
    """Date de publication ISO avec le bon décalage horaire de Montréal (été ou hiver)."""
    return datetime(d.year, d.month, d.day, 8, tzinfo=TZ).isoformat()


def responsive_tables(h):
    """Tableaux lisibles sur téléphone : en fiches si les cellules sont longues, sinon défilement horizontal."""
    def one(m):
        t = m.group(0)
        h2 = re.findall(r"<h[23][^>]*>(.*?)</h[23]>", h[:m.start()], re.S)
        nom = esc(html.unescape(re.sub(r"<[^>]+>", "", h2[-1]))) if h2 else "Tableau"
        heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
        cells = [re.sub(r"<[^>]+>", "", x) for x in re.findall(r"<td[^>]*>(.*?)</td>", t, re.S)]
        long_cells = cells and sum(map(len, cells)) / len(cells) > 22
        if (len(heads) == 2 and not long_cells) or 'class="tot"' in t:
            return t
        if len(heads) == 3 and not long_cells:
            return f'<div class="tw" tabindex="0" role="region" aria-label="Tableau : {nom}">{t}</div>'

        def row(r):
            it = iter(heads)
            return re.sub(r"<td([^>]*)>(.*?)</td>",
                          lambda c: f'<td role="cell" data-label="{nbsp(next(it, ""))}"{c.group(1)}><div>{c.group(2)}</div></td>',
                          r.group(0), flags=re.S).replace("<tr>", '<tr role="row">').replace('role="cell"', 'role="rowheader"', 1)
        t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
        t = t.replace("<th>", '<th role="columnheader" scope="col">')
        return t.replace("<table>", f'<table class="tc{" t2" if len(heads) == 2 else ""}" role="table">', 1)
    return re.sub(r"<table>.*?</table>", one, h, flags=re.S)


NB = "\u00a0"


def nbsp(h):
    """Espaces insécables du français (50 %, 2 M$, 200 000 $, « », : ; ? !, 31 mars) dans le texte, jamais dans les balises."""
    def fix(t):
        t = re.sub(r" (?=[%$:;?!»¢])", NB, t)
        t = t.replace("« ", "«" + NB)
        t = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NB, t)
        t = re.sub(r"(?<=\d) (?=(?:[MkG]\$|h\b))", NB, t)
        return re.sub(rf"(?<=\d) (?=(?:{'|'.join(MOIS)})\b)|(?<=1er) (?=(?:{'|'.join(MOIS)})\b)", NB, t)
    parts = re.split(r"(<script.*?</script>|<[^>]+>)", h, flags=re.S)
    return "".join(x if x.startswith("<") else fix(x) for x in parts)


def contacts(h):
    """Rend cliquables les numéros de téléphone et les courriels du texte (jamais dans un lien, un bouton ou un script)."""
    def fix(t):
        t = re.sub(r"(?<![\w-])(1)[ \u00a0-](\d{3})[ \u00a0-](\d{3})-(\d{4})(?![\w-])",
                   lambda m: f'<a class="nw" href="tel:+{"".join(m.groups())}">1{NB}{m[2]}{NB}{m[3]}\u2011{m[4]}</a>', t)
        return re.sub(r"([\w.+-]+@)([\w-]+(?:\.[\w-]+)+)", r'<a href="mailto:\1\2"><span class="em">\1</span><wbr><span class="em">\2</span></a>', t)
    out, dans = [], 0
    for x in re.split(r"(<script.*?</script>|<[^>]+>)", h, flags=re.S):
        if x.startswith("<"):
            dans += bool(re.match(r"<(a|button|code)\b", x)) - bool(re.match(r"</(a|button|code)\b", x))
            out.append(x)
        else:
            out.append(x if dans else fix(x))
    return "".join(out)


def esc(s):
    return html.escape(str(s), quote=True)


FLAG = '<img class="flag" src="/drapeau-quebec.png" alt="" width="45" height="30">'
FLAG_FOOT = '<img class="flag-f" src="/drapeau-quebec.png" alt="Drapeau du Québec" width="27" height="18" loading="lazy">'

CSS = """
:root{--ink:#14171c;--muted:#5d6672;--line:#e2e5ea;--soft:#f4f6f9;--navy:#0f2a4a;--navy-2:#1d3d66;--gold:#b8892b;--gold-ink:#8a6414;--gold-bg:#faf5ea;--paper:#fff;--serif:Georgia,"Times New Roman",serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:16px}
body{margin:0;font:17px/1.65 var(--sans);color:var(--ink);background:var(--paper);overflow-wrap:break-word}
a{color:var(--navy-2);text-underline-offset:2px}a:hover{color:var(--gold-ink)}
:focus-visible{outline:3px solid var(--gold-ink);outline-offset:2px;border-radius:2px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:8px;z-index:9;background:#fff;padding:8px 14px}
h1,h2,h3,.brand{font-family:var(--serif);text-wrap:pretty}.nw{white-space:nowrap}.em{display:inline-block;max-width:100%;overflow-wrap:anywhere}
.wrap{max-width:780px;margin:0 auto;padding:0 20px}
.topbar{background:var(--navy);color:#cfd8e3;font-size:13px}.topbar .wrap{padding-top:6px;padding-bottom:6px;display:flex;justify-content:space-between;gap:12px}
.site-h{border-bottom:3px double var(--navy)}
.site-h .wrap{text-align:center;padding-top:22px}
.brand{display:inline-flex;align-items:center;gap:12px;font-weight:700;font-size:38px;line-height:1;color:var(--navy);text-decoration:none;letter-spacing:-.02em}.brand b{font-weight:inherit}.brand span{color:var(--gold)}.flag{height:.8em;width:auto;flex:none;box-shadow:0 0 0 1px rgba(15,42,74,.25)}
.tag{margin:6px 0 14px;color:var(--muted);font:italic 14px var(--serif)}
nav.main{display:flex;justify-content:center;flex-wrap:wrap;gap:0 22px;border-top:1px solid var(--line);padding:5px 0}
nav.main a{color:var(--ink);text-decoration:none;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;white-space:nowrap;padding:6px 0 4px;border-bottom:2px solid transparent}nav.main a:hover{color:var(--gold-ink)}nav.main a[aria-current]{color:var(--navy);border-color:var(--gold)}
main{padding:30px 0 48px}
h1{font-size:34px;line-height:1.18;letter-spacing:-.01em;margin:.15em 0 .45em;color:var(--navy)}h1.home{font-size:27px;margin-top:0}
h2{font-size:24px;line-height:1.3;margin:1.8em 0 .5em;color:var(--navy)}h3{font-size:20px;line-height:1.35;margin:1.5em 0 .4em}
.lead{font-size:18px;color:#333}
.meta{color:var(--muted);font-size:14px;margin:0 0 12px}
.kicker{display:inline-block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--gold-ink);text-decoration:none}a.kicker{padding:4px 0}a.kicker:hover{text-decoration:underline}
.section-title{font:800 13px var(--sans);text-transform:uppercase;letter-spacing:.1em;color:var(--navy);border-bottom:2px solid var(--navy);padding-bottom:8px;margin:44px 0 4px}.lead+.section-title{margin-top:28px}
.deadline{display:inline-block;background:var(--navy);color:#fff;font-weight:700;font-size:13px;line-height:1.5;padding:3px 10px;border-radius:2px}.deadline.done{background:#e7eaef;color:#4a525d}
.left{font-weight:700;color:var(--gold-ink)}.left.soon{color:#b42318}.deadline .left,.deadline .left.soon{color:#fff}
.retenir{background:var(--gold-bg);border-left:4px solid var(--gold);padding:16px 20px;margin:22px 0;border-radius:2px}
.retenir h2{margin:0 0 6px;font-size:18px}.retenir ul{margin:0;padding-left:20px}.retenir li+li{margin-top:6px}
.toc{border:1px solid var(--line);border-top:3px solid var(--navy);padding:14px 20px;margin:22px 0;font-size:15px}.toc b{font-family:var(--serif);font-size:17px;color:var(--navy)}.toc ol{margin:6px 0 0;padding-left:20px;columns:2;column-gap:32px}.toc li{break-inside:avoid;padding:3px 0}
table{border-collapse:collapse;width:100%;margin:16px 0;font-size:15px;line-height:1.5}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--soft);color:var(--navy)}
.tw{overflow-x:auto;margin:16px 0}.tw table{margin:0}
.sources{border-top:1px solid var(--line);margin-top:36px;padding-top:16px;font-size:15px}.sources li{margin:4px 0}
.disclaimer{font-size:14px;color:var(--muted);background:var(--soft);padding:12px 16px;border-radius:2px}
ul.list{list-style:none;padding:0;margin:0}ul.list li{padding:18px 0;border-bottom:1px solid var(--line)}
ul.list h2,ul.list h3{margin:3px 0 5px;font-size:21px;line-height:1.3}ul.list h2 a,ul.list h3 a{color:var(--ink);text-decoration:none}ul.list h2 a:hover,ul.list h3 a:hover{color:var(--navy-2);text-decoration:underline}
ul.list p{margin:0;color:var(--muted);font-size:15px;line-height:1.55}ul.list .meta{font-size:13px;margin:0}ul.list .deadline{margin-top:8px}
.dl{list-style:none;padding:0;margin:0 0 8px}
.dl li{display:grid;grid-template-columns:74px 1fr;gap:16px;align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}
.dl .day{text-align:center;border:2px solid var(--navy);border-radius:2px;line-height:1.1;padding:6px 0}
.dl .day b{display:block;font-family:var(--serif);font-size:28px;color:var(--navy)}.dl .day small{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.dl a.t{font-family:var(--serif);font-size:19px;font-weight:700;color:var(--ink);text-decoration:none;line-height:1.3}.dl a.t:hover{color:var(--navy-2);text-decoration:underline}.dl p{margin:3px 0 0;font-size:14px;color:var(--muted)}.dl .nt{color:#734c00;font-weight:600}.nt{color:#734c00}[hidden]{display:none!important}
.cards{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:1fr 1fr;gap:14px}.cards li{border:1px solid var(--line);border-top:3px solid var(--navy);padding:14px 16px;position:relative}.cards li:hover{border-top-color:var(--gold);background:var(--soft)}
.cards a{font-family:var(--serif);font-size:18px;font-weight:700;line-height:1.3;color:var(--navy);text-decoration:none}.cards a::after{content:"";position:absolute;inset:0}.cards p{margin:6px 0 0;font-size:14px;line-height:1.5;color:var(--muted)}
.arch{list-style:none;padding:0;margin:0}.arch li{display:grid;grid-template-columns:96px 1fr;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);line-height:1.45}.arch time{color:var(--muted);font-size:14px;padding-top:2px}
.rel{border-top:3px double var(--navy);margin-top:40px}.rel h2{font-size:20px;margin:22px 0 6px}.rel ul{padding-left:20px;margin:0}.rel li{padding:4px 0}
.more{display:inline-block;padding:6px 0;font-size:15px;font-weight:700;text-decoration:none}.more:hover{text-decoration:underline}
footer.site{border-top:3px double var(--navy);background:var(--soft);color:var(--muted);font-size:14px;padding:28px 0 36px}
footer.site a{color:var(--navy-2);text-decoration:none}footer.site a:hover{text-decoration:underline}
.fcols{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:24px;margin:18px 0}.fcols b{display:block;color:var(--navy);font-size:12px;text-transform:uppercase;letter-spacing:.08em;margin-bottom:4px}.fcols a{display:block;padding:4px 0}.fil{font-size:14px;margin:0 0 6px;color:var(--muted)}.fil a{display:inline-block;padding:3px 0}.fil .kicker{font-size:12px}
.flag-f{height:18px;width:auto;vertical-align:-3px;margin-right:8px;box-shadow:0 0 0 1px rgba(15,42,74,.25)}
@media(max-width:640px){
.topbar span:first-child,.tag{display:none}.topbar .wrap{justify-content:center}body{font-size:16px}main{padding-top:24px}.lead{font-size:16px}h1{font-size:27px}h1.home{font-size:25px}h2{font-size:22px}
.site-h .wrap{padding-top:18px}.brand{font-size:30px;gap:9px;margin-bottom:14px}nav.main{gap:0 14px;justify-content:space-evenly}nav.main a{font-size:12.5px;letter-spacing:0;padding:10px 1px 8px}
.dl li{grid-template-columns:60px 1fr;gap:12px;align-items:start}.dl .day b{font-size:22px}.dl a.t{font-size:17px}ul.list h2,ul.list h3{font-size:19px}
.toc ol{columns:1}.cards{grid-template-columns:1fr}.fcols{grid-template-columns:1fr 1fr}.fcols div:first-child{grid-column:1/-1}.fcols a{padding:6px 0}.arch li{grid-template-columns:1fr;gap:0}
.tc,.tc tbody,.tc tr,.tc td{display:block;border:0}.tc thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.tc tr{border:1px solid var(--line);border-top:3px solid var(--navy);margin-bottom:14px}.tc td{display:grid;grid-template-columns:104px minmax(0,1fr);gap:12px;padding:8px 12px;border-bottom:1px solid var(--line)}.tc td:last-child{border-bottom:0}
.tc td::before{content:attr(data-label);font-size:13px;font-weight:700;color:var(--muted)}.tc td:first-child{display:block;background:var(--soft);font-weight:700}.tc td:first-child::before{content:none}.t2 td{display:block}.t2 td::before{content:none}
@supports (content:"a"/""){.tc td::before{content:attr(data-label)/""}.tc td:first-child::before,.t2 td::before{content:none}}
th,td{overflow-wrap:anywhere;hyphens:auto}.tw th,.tw td{overflow-wrap:normal;hyphens:manual}
}
@media(max-width:300px){.fcols{grid-template-columns:1fr}}
@media(forced-colors:active){nav.main a:not([aria-current]){border-color:Canvas}}
@media print{.topbar,nav.main,footer.site,.rel,.toc,.box,.hook,.skip,.fil{display:none}body{font-size:10.5pt;line-height:1.45}main{padding:12px 0}h1{font-size:20pt}h2{font-size:14pt}h1,h2,h3{break-after:avoid}tr,li,.retenir{break-inside:avoid}.wrap{max-width:none}
.sources a::after,.src a::after{content:" (" attr(href) ")";font-size:8.5pt;overflow-wrap:anywhere}}
"""
# Tailles de texte en rem : la page suit la taille de police choisie dans le navigateur ou le téléphone.
en_rem = lambda css: re.sub(r"(font-size:|font:[^;}]*?)([\d.]+)px", lambda m: f"{m[1]}{float(m[2]) / 16:g}rem", css)

# Compte à rebours en jours de calendrier, à l'heure de Montréal (0 = dernier jour)
COUNTDOWN = """<script>(function(){var t=Date.parse(new Date().toLocaleDateString('sv-SE',{timeZone:'America/Toronto'}));document.querySelectorAll('[data-deadline]').forEach(function(e){var n=Math.round((Date.parse(e.dataset.deadline)-t)/864e5),m=e.dataset.mot||'il reste',f=e.dataset.fin;e.textContent=' · '+(n<0?(f&&Date.parse(f)>=t?'en cours':'terminé'):n===0?(f?"c'est aujourd'hui":"dernier jour aujourd'hui"):n===1?(f?'demain':'dernier jour demain'):m+' '+n+' jours');if(n>=0&&n<=7&&!f)e.classList.add('soon')});document.querySelectorAll('[data-passe]').forEach(function(e){if(Date.parse(e.dataset.passe)<t)e.hidden=true});document.querySelectorAll('.ev').forEach(function(u){if(!u.querySelector('li:not([hidden])')){u.hidden=true;if(u.previousElementSibling&&u.previousElementSibling.tagName==='H2')u.previousElementSibling.hidden=true}});document.querySelectorAll('.deadline[data-fin-le]').forEach(function(e){if(Date.parse(e.dataset.finLe)<t){e.className='deadline done';e.textContent='Terminé depuis le '+e.dataset.txt}})})()</script>"""

GUIDES = []  # rempli par build() avant l'écriture des pages


def layout(title, description, path, body, *, schema=None, og_type="website", noindex=False, seo_title=None, active=None, css="", js=""):
    url = BASE + path
    active = active or path
    links = [("/calendrier/", "Dates limites"), ("/outils/", "Outils"), ("/guides/", "Guides")] + [
        (f"/categorie/{c['slug']}/", c.get("short", c["name"])) for c in CONFIG["categories"] if c.get("nav")]
    nav = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == active else ""}>{esc(n)}</a>' for h, n in links)
    t = seo_title or title  # titre_seo : titre court pour <title> (Google coupe vers 60 caractères)
    suffix = f" | {CONFIG['name']}"
    full_title = t if path == "/" or len(t + suffix) > 65 else t + suffix
    if schema:
        schema = {"@context": "https://schema.org", "@graph": schema}
    schema_tag = (
        f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    )
    fguides = "".join(f'<a href="{g["path"]}">{esc(g["court"])}</a>' for g in GUIDES[:7])
    ftools = "".join(f'<a href="{o["path"]}">{esc(o["court"])}</a>' for o in outils.OUTILS)
    fcats = "".join(f'<a href="{h}">{esc(n)}</a>' for h, n in links if h.startswith("/categorie/"))
    script = COUNTDOWN if "data-deadline" in body else ""
    return f"""<!doctype html>
<html lang="fr-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta property="og:site_name" content="{esc(CONFIG['name'])}">
<meta property="og:locale" content="fr_CA">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(t)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/partage.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(CONFIG['name'])} — {esc(CONFIG['tagline'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="{esc(CONFIG['name'])}" href="/feed.xml">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0f2a4a">
<style>{en_rem(CSS + outils.CSS_BASE + css)}</style>
{schema_tag}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header><div class="topbar"><div class="wrap"><span>Subventions · Programmes d'aide · Dates limites</span><span>Sources officielles vérifiées</span></div></div>
<div class="site-h"><div class="wrap">
<a class="brand" href="/">{FLAG}<b>InfoPME<span> Québec</span></b></a>
<p class="tag">{esc(CONFIG['tagline'])}</p>
<nav class="main" aria-label="Navigation principale">{nav}</nav>
</div></div></header>
<main id="contenu"><div class="wrap">
{contacts(nbsp(body))}
</div></main>
<footer class="site"><div class="wrap">
<p>{FLAG_FOOT}<a href="/"><strong>{esc(CONFIG['name'])}</strong></a> — {esc(CONFIG['tagline'])}</p>
<div class="fcols"><div><b>Guides</b>{fguides}<a href="/guides/">Tous les guides</a></div>
<div><b>Outils gratuits</b>{ftools}<b style="margin-top:16px">Rubriques</b><a href="/calendrier/">Dates limites</a><a href="/nouvelles/">Toutes les nouvelles</a>{fcats}</div>
<div><b>Le site</b><a href="/">Accueil</a><a href="/sigles-programmes-aide-pme-quebec/">Sigles et mots à connaître</a><a href="/a-propos/">À propos</a><a href="/politique-editoriale/">Politique éditoriale</a><a href="/corrections/">Corrections et contact</a><a href="/feed.xml">Fil RSS</a><a href="#contenu">Haut de la page ↑</a></div></div>
<p>Information générale seulement. Vérifiez toujours les conditions auprès de l'organisme responsable avant de déposer une demande.</p>
</div></footer>
{script}{js}
</body>
</html>
"""


def write(path, content):
    target = OUT / path.lstrip("/")
    if path.endswith("/"):
        target = target / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def org_schema():
    return {
        "@type": "NewsMediaOrganization",
        "@id": BASE + "/#organisation",
        "name": CONFIG["name"],
        "alternateName": CONFIG["autres_noms"],
        "url": BASE + "/",
        "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512},
        "publishingPrinciples": BASE + "/politique-editoriale/",
        "correctionsPolicy": BASE + "/corrections/",
    }


def crumbs(*items):
    """Fil d'Ariane schema.org : crumbs((nom, chemin), ...), Accueil ajouté automatiquement."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": BASE + p}
        for i, (n, p) in enumerate([("Accueil", "/"), *items], 1)]}


def article_schema(kind, a, section):
    return {
        "@type": kind,
        "headline": a["title"] if len(a["title"]) <= 110 else a["court"],
        "description": a["description"],
        "image": [BASE + "/partage.png"],
        "datePublished": iso(a["date"]),
        "dateModified": iso(a["updated"]),
        "inLanguage": "fr-CA",
        "mainEntityOfPage": BASE + a["path"],
        "articleSection": section,
        "author": {"@type": "Organization", "name": "La rédaction d'InfoPME Québec", "url": BASE + "/a-propos/"},
        "publisher": org_schema(),
    }


def load_articles():
    arts = []
    cat_slugs = {c["slug"] for c in CONFIG["categories"]}
    for p in sorted((CONTENT / "articles").glob("*.md")):
        meta, body = read_md(p)
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            sys.exit(f"ERREUR : {p.name} — champs manquants : {missing}")
        if meta["category"] not in cat_slugs:
            sys.exit(f"ERREUR : {p.name} — catégorie inconnue {meta['category']}")
        if meta.get("draft"):
            continue
        meta["slug"] = meta.get("slug") or p.stem
        meta["date"] = to_date(meta["date"])
        meta["updated"] = to_date(meta.get("updated") or meta["date"])
        meta["verified"] = to_date(meta["verified"])
        if meta.get("deadline"):
            meta["deadline"] = to_date(meta["deadline"])
        meta["path"] = f"/{meta['slug']}/"
        meta["body"] = body
        meta["court"] = meta.get("titre_seo") or meta["title"]  # titre des listes, du calendrier et des liens connexes
        arts.append(meta)
    slugs = [a["slug"] for a in arts]
    dupes = {s for s in slugs if slugs.count(s) > 1}
    if dupes:
        sys.exit(f"ERREUR : slugs en double : {dupes}")
    return sorted(arts, key=lambda a: (a["date"], a["updated"]), reverse=True)


def load_pages():
    """Pages fixes. Une page qui a une `category` est un guide : `court`, `date` et `updated` sont alors obligatoires."""
    cat_slugs = {c["slug"] for c in CONFIG["categories"]}
    pages = []
    for p in sorted((CONTENT / "pages").glob("*.md")):
        meta, body = read_md(p)
        need = ["title", "description"] + (["court", "date", "updated"] if meta.get("category") else [])
        missing = [k for k in need if not meta.get(k)]
        if missing:
            sys.exit(f"ERREUR : {p.name} — champs manquants : {missing}")
        meta["path"], meta["body"], meta["guide"] = f"/{p.stem}/", body, bool(meta.get("category"))
        if meta["guide"]:
            if meta["category"] not in cat_slugs:
                sys.exit(f"ERREUR : {p.name} — catégorie inconnue {meta['category']}")
            if re.search(r"<p><em>Mis à jour le", body):
                sys.exit(f"ERREUR : {p.name} — la date de mise à jour va dans le champ `updated`, pas dans le texte")
            meta["date"], meta["updated"] = to_date(meta["date"]), to_date(meta["updated"])
        pages.append(meta)
    return pages


def cat(slug):
    return next(c for c in CONFIG["categories"] if c["slug"] == slug)


def badge(a, note=True):
    """Pastille de date limite : en gris une fois la date passée. `deadline_note` : réserve affichée à côté de la date."""
    if not a.get("deadline"):
        return ""
    d = fr_date(a["deadline"])
    if a["deadline"] < TODAY:
        return f'<span class="deadline done">Terminé depuis le {d}</span>'
    n = f' <span class="nt">{esc(a["deadline_note"])}</span>' if note and a.get("deadline_note") else ""
    return f'<span class="deadline" data-fin-le="{a["deadline"]}" data-txt="{d}">Date limite : {d}<span class="left" data-deadline="{a["deadline"]}"></span></span>{n}'


def item_echeance(x):
    """Entrée d'agenda d'une échéance."""
    return {"uid": x["uid"], "debut": x["date"], "fin": x["date"], "titre": x["agenda"], "lieu": "", "url": BASE + x["path"], "maj": x["maj"],
            "details": "\n".join(y for y in (f"À savoir : {x['note']}." if x["note"] else "", f"Pour : {x['pour']}." if x["pour"] else "", BASE + x["path"]) if y)}


def echeances(arts, pages):
    """Dates limites des articles + échéances de data/echeances.yml, de la plus proche à la plus lointaine."""
    by = {x["path"].strip("/"): x for x in arts + pages}
    L = [dict(uid=a["slug"], date=a["deadline"], titre=a["court"], agenda="Date limite : " + a["court"], path=a["path"], maj=a["updated"],
              pour=a.get("pour", ""), note=a.get("deadline_note", "")) for a in arts if a.get("deadline")]
    for e in yaml.safe_load((ROOT / "data" / "echeances.yml").read_text(encoding="utf-8")) or []:
        if e["page"] not in by:
            sys.exit(f"ERREUR : data/echeances.yml — page inconnue {e['page']}")
        L.append(dict(uid=f"{e['date']}-{slugify(e['titre'])[:60]}", date=e["date"], titre=e["titre"], agenda=e["titre"], path=by[e["page"]]["path"],
                      maj=by[e["page"]]["updated"], pour=e.get("pour", ""), note=e.get("note", "")))
    return sorted((x for x in L if x["date"] >= TODAY), key=lambda x: x["date"])


STOP = set("le la les de des du un une et en au aux pour par sur dans d l à a qu que qui est ce ne pas plus jusqu ou avec entreprise "
           "entreprises pme québec projet projets programme programmes aide 2026 2027 année date limite".split())


def related_articles(a, arts, n=4):
    """Articles les plus proches par le sujet (mots rares en commun), avec un léger avantage à la même catégorie."""
    if not hasattr(related_articles, "idf"):
        toks = {x["slug"]: set(re.findall(r"[a-zà-ÿ0-9]{2,}", f"{x['title']} {x['court']} {x['description']} {' '.join(x.get('retenir') or [])}".lower())) - STOP for x in arts}
        df = {}
        for t in toks.values():
            for w in t:
                df[w] = df.get(w, 0) + 1
        related_articles.idf = {w: math.log(len(arts) / c) for w, c in df.items()}
        related_articles.toks = toks
    T, idf = related_articles.toks, related_articles.idf
    norm = lambda t: math.sqrt(sum(idf[w] ** 2 for w in t)) or 1

    def score(x):
        A, B = T[a["slug"]], T[x["slug"]]
        return (sum(idf[w] ** 2 for w in A & B) / (norm(A) * norm(B)) + (0.1 if x["category"] == a["category"] else 0)
                - (0.05 if x.get("deadline") and x["deadline"] < TODAY else 0))
    return sorted((x for x in arts if x["slug"] != a["slug"]), key=score, reverse=True)[:n]


def choisis(a, arts):
    """Champ facultatif `lies` : liens connexes choisis à la main (slugs d'articles ou de guides)."""
    by = {x["path"].strip("/"): x for x in arts + GUIDES}
    if [x for x in a.get("lies") or [] if x not in by]:
        sys.exit(f"ERREUR : {a['path']} — page inconnue dans `lies`")
    return [by[x] for x in a.get("lies") or []]


def rel_block(a, arts):
    """Guides qui citent l'article (sinon guides de la même catégorie), puis articles proches."""
    guides = [g for g in GUIDES if g["path"] != a["path"] and f'href="{a["path"]}"' in g["body"]]
    guides = [g for g in guides if g not in arts]
    guides += [g for g in GUIDES if g not in guides and g not in arts and g["path"] != a["path"] and g["category"] == a["category"]]
    out = '<nav class="rel" aria-label="À lire aussi">'
    if guides:
        out += "<h2>Guides pratiques</h2><ul>" + "".join(f'<li><a href="{g["path"]}">{esc(g["court"])}</a></li>' for g in guides[:3]) + "</ul>"
    if arts:
        out += "<h2>À lire aussi</h2><ul>" + "".join(f'<li><a href="{x["path"]}">{esc(x["court"])}</a></li>' for x in arts) + "</ul>"
    return out + "</nav>"


def bloc_retenir(L):
    items = "".join(f"<li>{markdown.markdown(x)[3:-4]}</li>" for x in L)
    return f'<aside class="retenir"><h2>Ce qu\'il faut retenir</h2><ul>{items}</ul></aside>'


def article_page(a, arts):
    c = cat(a["category"])
    retenir = ""
    if a.get("retenir"):
        retenir = bloc_retenir(a["retenir"])
    upd = f" · Mis à jour le <time datetime=\"{a['updated']}\">{fr_date(a['updated'])}</time>" if a["updated"] != a["date"] else ""
    dl = f"<p>{badge(a)}</p>" if a.get("deadline") else ""
    if a.get("deadline") and a["deadline"] >= TODAY:
        dl += outils.liens_agenda(item_echeance(dict(uid=a["slug"], date=a["deadline"], agenda="Date limite : " + a["court"], path=a["path"], maj=a["updated"],
                                                     pour=a.get("pour", ""), note=a.get("deadline_note", ""))))
    avis = ("Information générale, pas un avis juridique ou fiscal. Vérifiez la règle auprès de l'organisme responsable." if a["category"] in ("regles", "fiscalite")
            else "Information à titre indicatif. Vérifiez les conditions auprès de l'organisme responsable avant de déposer une demande.")
    srcs = "".join(
        f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["name"])}</a></li>' for s in a["sources"]
    )
    body = f"""<article>
<p class="fil"><a href="/">Accueil</a> › <a class="kicker" href="/categorie/{c['slug']}/">{esc(c['name'])}</a></p>
<h1>{esc(a['title'])}</h1>
<p class="meta">Par <a href="/a-propos/">La rédaction</a> · Publié le <time datetime="{a['date']}">{fr_date(a['date'])}</time>{upd}</p>
{dl}
{retenir}
{a['body']}
<div class="sources">
<p><strong>Sources officielles</strong> (vérifiées le {fr_date(a['verified'])}) :</p>
<ul>{srcs}</ul>
<p class="disclaimer">{avis} Une erreur? <a href="/corrections/">Signalez-la</a>.</p>
</div>
</article>
{outils.tool_box(a['category'])}
{rel_block(a, choisis(a, arts) or related_articles(a, arts))}"""
    sec = f"/categorie/{c['slug']}/"
    schema = [article_schema("NewsArticle", a, c["name"]), crumbs((c["name"], sec), (a["court"], a["path"]))]
    write(a["path"], layout(a["title"], a["description"], a["path"], body, schema=schema, og_type="article",
                            seo_title=a.get("titre_seo"), active=sec))


def fixed_page(m, arts):
    if not m["guide"]:
        kind = {"/a-propos/": "AboutPage", "/corrections/": "ContactPage"}.get(m["path"], "WebPage")
        schema = [{"@type": kind, "name": m["title"], "url": BASE + m["path"], "inLanguage": "fr-CA", "publisher": org_schema()},
                  crumbs((m["title"], m["path"]))]
        body = f"<h1>{esc(m['title'])}</h1>{m['body']}"
        return write(m["path"], layout(m["title"], m["description"], m["path"], body, schema=schema, seo_title=m.get("titre_seo")))
    toc = ""
    if len(m["toc"]) >= 4:
        toc = '<nav class="toc" aria-label="Sommaire"><b>Dans ce guide</b><ol>' + "".join(
            f'<li><a href="#{i}">{n}</a></li>' for i, n in m["toc"]) + "</ol></nav>"
    i = m["body"].find("<h2")  # le sommaire vient après l'introduction
    inner = m["body"][:i] + toc + m["body"][i:] if i > 0 else toc + m["body"]
    linked = [a for a in arts if f'href="{a["path"]}"' in m["body"]]
    extra = [] if len(linked) >= 4 else [a for a in arts if a["category"] == m["category"] and a not in linked][:4]
    body = f"""<article>
<p class="fil"><a href="/">Accueil</a> › <a class="kicker" href="/guides/">Guides pratiques</a></p>
<h1>{esc(m['title'])}</h1>
<p class="meta">Par <a href="/a-propos/">La rédaction</a> · Mis à jour le <time datetime="{m['updated']}">{fr_date(m['updated'])}</time></p>
{bloc_retenir(m["retenir"]) if m.get("retenir") else ""}
{inner}
<p class="disclaimer">Information à titre indicatif. Vérifiez les conditions auprès de l'organisme responsable. Une erreur? <a href="/corrections/">Signalez-la</a>.</p>
</article>
{outils.tool_box(m['category'], guide=True)}
{rel_block(m, choisis(m, arts) or extra)}"""
    schema = [article_schema("Article", m, "Guides"), crumbs(("Guides", "/guides/"), (m["court"], m["path"]))]
    write(m["path"], layout(m["title"], m["description"], m["path"], body, schema=schema, og_type="article",
                            seo_title=m.get("titre_seo"), active="/guides/"))


def list_html(arts, h="h2", kicker=True):
    out = []
    for a in arts:
        c = cat(a["category"])
        k = f'<a class="kicker" href="/categorie/{c["slug"]}/">{esc(c.get("short", c["name"]))}</a> · ' if kicker else ""
        b = badge(a)
        out.append(
            f'<li><p class="meta">{k}<time datetime="{a["date"]}">{fr_date(a["date"])}</time></p>'
            f'<{h}><a href="{a["path"]}">{esc(a["court"])}</a></{h}>'
            f'<p>{esc(a["description"])}</p>{b}</li>'
        )
    return '<ul class="list">' + "".join(out) + "</ul>"


MOIS_C = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def deadlines_html(L, agenda=False):
    return '<ul class="dl">' + "".join(
        f'<li data-passe="{x["date"]}"><div class="day" aria-hidden="true"><b>{x["date"].day}</b><small>{MOIS_C[x["date"].month-1]}</small></div>'
        f'<div><a class="t" href="{x["path"]}">{esc(x["titre"])}</a>'
        f'<p><time datetime="{x["date"]}">{fr_date(x["date"])}</time><span class="left" data-deadline="{x["date"]}"></span></p>'
        + (f'<p class="nt">{esc(x["note"])}</p>' if x["note"] else "") + (f'<p>Pour : {esc(x["pour"])}</p>' if x["pour"] else "")
        + (outils.liens_agenda(item_echeance(x)) if agenda else "") + "</div></li>"
        for x in L) + "</ul>"


def cards_html(guides):
    return '<ul class="cards">' + "".join(
        f'<li><a href="{g["path"]}">{esc(g["court"])}</a><p>{esc(g.get("resume") or g["description"])}</p></li>' for g in guides) + "</ul>"


def collection_schema(name, description, path, items, *parents):
    return [{"@type": "CollectionPage", "name": name, "description": description, "url": BASE + path, "inLanguage": "fr-CA",
             "publisher": org_schema(),
             "mainEntity": {"@type": "ItemList", "itemListElement": [
                 {"@type": "ListItem", "position": i, "url": BASE + x["path"], "name": x["court"]} for i, x in enumerate(items, 1)]}},
            crumbs(*parents, (name, path))]


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "static").glob("*"):  # icônes, logo, image de partage
        shutil.copy(f, OUT / f.name)
    arts, pages = load_articles(), load_pages()
    GUIDES[:] = sorted([m for m in pages if m["guide"]], key=lambda m: (m.get("ordre", 99), m["path"]))
    today = TODAY
    newest = lambda L: max((x["updated"] for x in L), default=None)

    for a in arts:
        article_page(a, arts)
    for m in pages:
        fixed_page(m, arts)

    future = echeances(arts, GUIDES)
    past = sorted([a for a in arts if a.get("deadline") and a["deadline"] < today], key=lambda a: a["deadline"], reverse=True)

    # Accueil : dates limites d'abord, puis nouvelles, puis guides
    up_html = (deadlines_html(future[:5]) + '<a class="more" href="/calendrier/">Voir tout le calendrier →</a>'
               if future else "<p>Aucune date limite à venir pour le moment.</p>")
    home = f"""<h1 class="home">Les subventions et programmes d'aide pour les PME du Québec, avant la date limite</h1>
{outils.chips_home()}
<p class="meta" style="margin:16px 0 0;font-size:15px">{esc(CONFIG['intro'])}</p>
<h2 class="section-title">Prochaines dates limites</h2>
{up_html}
<h2 class="section-title">Outils gratuits</h2>
{cards_html(outils.OUTILS)}
<h2 class="section-title">Dernières nouvelles</h2>
{list_html(arts[:10], "h3")}
<p><a class="more" href="/nouvelles/">Toutes les nouvelles →</a></p>
<h2 class="section-title">Guides pratiques</h2>
{cards_html(GUIDES[:6])}
<a class="more" href="/guides/">Tous les guides →</a>"""
    home_schema = [{"@type": "WebSite", "@id": BASE + "/#site", "name": CONFIG["name"], "alternateName": CONFIG["autres_noms"],
                    "url": BASE + "/", "inLanguage": "fr-CA", "publisher": {"@id": BASE + "/#organisation"}}, org_schema()]
    write("/", layout(CONFIG["titre_accueil"], CONFIG["description"], "/", home, schema=home_schema))

    # Catégories (une catégorie sans article n'a pas de page)
    cats = [c for c in CONFIG["categories"] if any(a["category"] == c["slug"] for a in arts)]
    for c in cats:
        items = [a for a in arts if a["category"] == c["slug"] or c["slug"] in (a.get("aussi") or [])]  # `aussi` : autres rubriques
        gs = [g for g in GUIDES if g["category"] == c["slug"]]
        path = f"/categorie/{c['slug']}/"
        body = f"<h1>{esc(c['name'])}</h1><p class=\"lead\">{esc(c['description'])}</p>" + (
            f'<h2 class="section-title">Guides pratiques</h2>{cards_html(gs)}' if gs else "") + (
            f'<h2 class="section-title">Nouvelles</h2>{list_html(items, "h3", kicker=False)}')
        write(path, layout(c["name"], c["description"], path, body, seo_title=c.get("titre_seo"),
                           schema=collection_schema(c["name"], c["description"], path, gs + items)))

    # Guides
    gd = "Les guides de référence d'InfoPME Québec, tenus à jour : subventions par programme, calendrier fiscal, cotisations, salaire minimum, sigles et révision des aides."
    write("/guides/", layout("Guides pratiques pour les PME du Québec", gd, "/guides/",
                             f'<h1>Guides pratiques pour les PME du Québec</h1><p class="lead">{gd}</p>{cards_html(GUIDES)}',
                             schema=collection_schema("Guides", gd, "/guides/", GUIDES)))

    # Toutes les nouvelles, par mois
    nd = "Toutes les nouvelles d'InfoPME Québec sur les subventions, programmes d'aide, règles et mesures fiscales qui touchent les PME, classées par mois."
    nb, month = f'<h1>Toutes les nouvelles</h1><p class="lead">{nd}</p>', None
    for a in arts:
        k = (a["date"].year, a["date"].month)
        if k != month:
            nb += ("</ul>" if month else "") + f'<h2 class="section-title">{MOIS[k[1]-1]} {k[0]}</h2><ul class="arch">'
            month = k
        nb += f'<li><time datetime="{a["date"]}">{fr_date(a["date"]).rsplit(" ", 1)[0]}</time><a href="{a["path"]}">{esc(a["court"])}</a></li>'
    write("/nouvelles/", layout("Toutes les nouvelles pour les PME du Québec", nd, "/nouvelles/", nb + "</ul>",
                                schema=collection_schema("Toutes les nouvelles", nd, "/nouvelles/", arts)))

    # Calendrier des dates limites : aussi la page « calendrier des subventions [année] »
    year = future[0]["date"].year if future else today.year
    cd = f"Calendrier {year} des subventions et programmes d'aide pour les PME du Québec : toutes les prochaines dates limites de dépôt, de la plus proche à la plus lointaine."
    cal_upd = max([x["maj"] for x in future] + [a["updated"] for a in past], default=today)
    cal = (f"<h1>Calendrier {year} des dates limites pour les PME du Québec</h1>"
           f'<p class="meta">Mis à jour le <time datetime="{cal_upd}">{fr_date(cal_upd)}</time></p>'
           f'<p class="lead">Les prochaines dates limites des subventions, programmes d\'aide et appels de projets couverts par InfoPME Québec, '
           f"de la plus proche à la plus lointaine.</p>"
           + '<h2 class="section-title">À venir</h2>'
           + (deadlines_html(future, agenda=True) if future else "<p>Aucune date limite à venir pour le moment.</p>")
           + outils.agenda_box("dates-limites.ics", "toutes ces dates")
           + '<h2 class="section-title">Aussi utile</h2><ul>'
             '<li>Beaucoup de programmes acceptent les demandes en continu : voir le <a href="/subventions-pme-quebec/">guide des subventions pour PME</a>.</li>'
             '<li>Salons, forums et congrès : voir les <a href="/evenements-entrepreneurs-quebec/">événements pour entrepreneurs au Québec</a>.</li>'
             '<li>Échéances fiscales et administratives (T4 et relevés 1, impôt, CNESST) : voir le <a href="/calendrier-fiscal-pme-quebec/">calendrier fiscal des PME du Québec</a>.</li></ul>'
           + ('<h2 class="section-title">Dates limites passées</h2><ul class="arch">' + "".join(
               f'<li><time datetime="{a["deadline"]}">{fr_date(a["deadline"])}</time><a href="{a["path"]}">{esc(a["court"])}</a></li>' for a in past) + "</ul>" if past else ""))
    write("/calendrier/", layout(f"Calendrier {year} des dates limites", cd, "/calendrier/", cal,
                                 seo_title=f"Calendrier des subventions {year} pour PME : dates limites",
                                 schema=collection_schema("Calendrier des dates limites", cd, "/calendrier/", [dict(path=x["path"], court=x["titre"]) for x in future])))

    # Outils (outils.py, données dans data/)
    ctx = SimpleNamespace(today=today, fr_date=fr_date, mois=MOIS, mois_c=MOIS_C, tables=responsive_tables, slugify=slugify,
                          by_slug={x["path"].strip("/"): x for x in arts + GUIDES})
    tools = [outils.trouveur(ctx), outils.calculateur(ctx), outils.evenements(ctx)]
    for o in tools:
        app = {"@type": "WebApplication", "name": o["title"], "url": BASE + o["path"], "description": o["desc"], "inLanguage": "fr-CA",
               "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "isAccessibleForFree": True,
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD"}, "publisher": org_schema()}
        page = {"@type": "WebPage", "name": o["title"], "url": BASE + o["path"], "description": o["desc"], "inLanguage": "fr-CA", "publisher": org_schema()}
        write(o["path"], layout(o["title"], o["desc"], o["path"], o["body"], seo_title=o["seo"], active="/outils/", css=outils.CSS_OUTIL, js=o["js"],
                                schema=[app if o["js"] else page, crumbs(("Outils", "/outils/"), (o["court"], o["path"]))]))
    od = "Outils gratuits pour les PME du Québec : trouver une subvention, calculer le coût d'un employé en 2027 et repérer les événements pour entrepreneurs."
    write("/outils/", layout("Outils gratuits pour les PME du Québec", od, "/outils/",
                             f'<h1>Outils gratuits pour les PME du Québec</h1><p class="lead">Sans inscription. Vos réponses ne sont ni envoyées ni enregistrées.</p>{cards_html(outils.OUTILS)}'
                             f'<h2 class="section-title">Aussi utile</h2>{cards_html([dict(path="/calendrier/", court="Calendrier des dates limites", resume="Toutes les prochaines dates de dépôt, à ajouter à votre agenda.")] + [g for g in GUIDES if g["path"] in ("/calendrier-fiscal-pme-quebec/", "/cotisations-employeur-quebec/", "/subventions-pme-quebec/")])}',
                             schema=collection_schema("Outils gratuits", od, "/outils/", outils.OUTILS)))

    # Agendas à abonnement (Outlook, Apple, Google)
    ech, evs = [item_echeance(x) for x in future], [outils.item_evenement(e, ctx) for e in outils.evenements_a_venir(ctx)[0]]
    (OUT / "dates-limites.ics").write_bytes(outils.ics("InfoPME Québec : dates limites", ech))
    (OUT / "evenements.ics").write_bytes(outils.ics("InfoPME Québec : événements", evs))
    (OUT / "agenda").mkdir()
    for it in ech + evs:  # une date à la fois (iPhone, Mac, Outlook)
        (OUT / "agenda" / f"{it['uid']}.ics").write_bytes(outils.ics(it["titre"], [it]))

    write("/404.html", layout("Page introuvable", "Cette page n'existe pas ou a été déplacée.", "/404.html",
                              '<h1>Page introuvable</h1><p class="lead">Cette page n\'existe pas ou a été déplacée. Ces pages pourraient vous aider :</p>'
                              + cards_html(GUIDES[:4]) + '<p><a class="more" href="/calendrier/">Prochaines dates limites →</a><br><a class="more" href="/">Retour à l\'accueil →</a></p>', noindex=True))

    # Sitemaps : lastmod = vraie date de modification (omise si inconnue), sinon Google l'ignore partout
    urls = [("/", newest(arts + GUIDES))] + [(a["path"], a["updated"]) for a in arts] + \
           [(m["path"], m["updated"] if m["guide"] else None) for m in pages] + \
           [(o["path"], o["updated"]) for o in tools] + [("/outils/", newest(tools))] + \
           [("/calendrier/", cal_upd), ("/guides/", newest(GUIDES)), ("/nouvelles/", max(a["date"] for a in arts))] + \
           [(f"/categorie/{c['slug']}/", newest([a for a in arts if a["category"] == c["slug"]])) for c in cats]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{BASE}{u}</loc>{f'<lastmod>{d}</lastmod>' if d else ''}</url>\n" for u, d in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")

    recent = [a for a in arts if (today - a["date"]).days <= 2]
    news = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' + "".join(
                f"<url><loc>{BASE}{a['path']}</loc><news:news><news:publication><news:name>{esc(CONFIG['name'])}</news:name>"
                f"<news:language>fr</news:language></news:publication><news:publication_date>{iso(a['date'])}</news:publication_date>"
                f"<news:title>{esc(a['title'])}</news:title></news:news></url>\n" for a in recent) + "</urlset>\n")
    (OUT / "news-sitemap.xml").write_text(news, encoding="utf-8")

    # RSS
    items = "".join(
        f"<item><title>{esc(a['title'])}</title><link>{BASE}{a['path']}</link><guid>{BASE}{a['path']}</guid>"
        f"<pubDate>{format_datetime(datetime(a['date'].year, a['date'].month, a['date'].day, 8, tzinfo=TZ))}</pubDate>"
        f"<description>{esc(a['description'])}</description></item>" for a in arts[:30])
    rss = (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{esc(CONFIG["name"])}</title>'
           f"<link>{BASE}/</link><description>{esc(CONFIG['description'])}</description><language>fr-ca</language><atom:link href='{BASE}/feed.xml' rel='self' type='application/rss+xml'/>{items}</channel></rss>\n")
    (OUT / "feed.xml").write_text(rss, encoding="utf-8")

    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/news-sitemap.xml\n", encoding="utf-8")
    if CONFIG.get("indexnow_key"):  # fichier de clé IndexNow (Bing, Yandex, etc.)
        k = CONFIG["indexnow_key"]
        (OUT / f"{k}.txt").write_text(k, encoding="utf-8")
    (OUT / "CNAME").write_text(CONFIG["domain"] + "\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    for o in tools:
        if len(o["seo"]) > 67 or not 90 <= len(o["desc"]) <= 165:
            print(f"AVERTISSEMENT : {o['path']} — titre {len(o['seo'])}, description {len(o['desc'])} caractères")
    for m in arts + pages:  # avertissements SEO (n'arrêtent pas la génération)
        t = m.get("titre_seo") or m["title"]
        if len(t) > 67:
            print(f"AVERTISSEMENT : {m['path']} — titre de recherche de {len(t)} caractères (ajouter ou raccourcir titre_seo, 65 max.)")
        if not 90 <= len(m["description"]) <= 165:
            print(f"AVERTISSEMENT : {m['path']} — description de {len(m['description'])} caractères (viser 140 à 160)")
    check_links()
    print(f"OK — {len(arts)} articles, {len(pages)} pages. Site écrit dans docs/.")


def check_links():
    """Échoue si un lien, une image ou une ancre interne ne mène nulle part."""
    bad = []
    ids = {}
    for f in OUT.rglob("*.html"):
        ids[f] = set(re.findall(r'\bid="([^"]+)"', f.read_text(encoding="utf-8")))
    for f in OUT.rglob("*.html"):
        for ref in re.findall(r'(?:href|src)="((?:/|#)[^"]*)"', f.read_text(encoding="utf-8")):
            path, _, frag = ref.partition("#")
            path = path.partition("?")[0]
            t = OUT / path.lstrip("/") if path else f
            if path.endswith("/"):
                t = t / "index.html"
            if not t.exists():
                bad.append(f"{f.relative_to(OUT)} → {ref}")
            elif frag and t in ids and frag not in ids[t]:
                bad.append(f"{f.relative_to(OUT)} → ancre absente {ref}")
    if bad:
        print("ERREUR : liens internes brisés :\n  " + "\n  ".join(sorted(set(bad))))
        sys.exit(1)


if __name__ == "__main__":
    build()
