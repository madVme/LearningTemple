"""Reconstruit les index de matières à partir de matieres.json."""
import json
from html import escape
from pathlib import Path

racine = Path(__file__).resolve().parent
docs = racine / 'docs'
matieres = json.loads((racine / 'matieres.json').read_text())

def page(titre, prefixe, corps):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(titre)} · LearningTemple</title><link rel="stylesheet" href="{prefixe}cahier.css"></head><body><header><b>PTSI</b><a href="{prefixe}index.html">LearningTemple</a></header><main class="wrap">{corps}</main></body></html>'''

def rubrique(lien, titre, detail):
    return f'<a class="shelf" href="{escape(lien)}"><strong>{escape(titre)}</strong>{escape(detail)}</a>'

cartes = []
for matiere in matieres:
    nom, dossier, chapitres = (matiere[k] for k in ('nom','dossier','chapitres'))
    count = len(chapitres)
    nombre = f'{count} chapitre' + ('s' if count > 1 else '')
    cartes.append(rubrique(dossier+'/', nom, nombre if count else 'À compléter'))
    repertoire = docs / dossier
    repertoire.mkdir(exist_ok=True)
    contenu = ''.join(rubrique(c.get('url') or c['dossier']+'/',c['titre'],c['description']) for c in chapitres)
    corps = f'<a href="../">Bibliothèque</a><div class="hero"><h1>{escape(nom)}</h1></div>'
    (repertoire / 'index.html').write_text(page(nom,'../',corps+(contenu or '<p>Aucun chapitre publié pour le moment.</p>')))
accueil = '<div class="hero"><span class="kicker">Prépa scientifique</span><h1>Bibliothèque de cours</h1><p>Choisis une matière pour retrouver ses cours et ses paquets Anki.</p></div><div class="matieres">'+''.join(cartes)+'</div>'
(docs/'index.html').write_text(page('Bibliothèque','',accueil))
