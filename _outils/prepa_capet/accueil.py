"""Page de départ : le parcours dans l'ordre, l'épreuve, le planning."""
TAUX = {'a': 14.9, 'b': 27.3, 'c': 5.6, 'd': 24.4, 'e': 28.3}
CSS = '''<style>
.go{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:16px;margin:0 0 34px}
.go .b{background:#fff;border:1px solid var(--ligne);border-radius:20px;padding:20px 22px;box-shadow:var(--ombre)}.go .b h3{font-size:18px;font-weight:850;margin:0 0 8px}.go .b.new{border:2px solid var(--c)}
.go dl{display:grid;grid-template-columns:auto 1fr;gap:5px 14px;margin:0;font-size:15px}.go dt{color:var(--gris);font-weight:650}.go dd{margin:0;font-weight:750}
.chemin{display:grid;gap:14px;margin:0 0 34px}
.et1{display:grid;grid-template-columns:60px minmax(0,1fr) minmax(auto,300px);gap:18px;align-items:center;background:#fff;border:1px solid var(--ligne);border-left:6px solid var(--k);border-radius:18px;padding:18px 20px;box-shadow:var(--ombre)}
.et1 .l{display:grid;place-items:center;width:56px;height:56px;border-radius:16px;background:var(--k);color:#fff;font-size:23px;font-weight:900}
.et1 h3{font-size:19px;font-weight:850;margin:0 0 3px}.et1 p{margin:0;color:var(--ink2);font-size:15px}.et1 small{font-weight:750;color:var(--gris);font-size:13.5px}
.et1 .bs{display:flex;gap:8px;flex-wrap:wrap}.et1 .bs a{min-height:44px}.et1 .bs .p{background:var(--k);box-shadow:none}
.et1 .jg{height:7px;border-radius:7px;background:var(--ligne);overflow:hidden;margin-top:9px;max-width:340px}.et1 .jg i{display:block;height:100%;width:0;background:#f59e0b}
.h2z{font-size:25px;font-weight:900;margin:0 0 4px}.p2z{color:var(--gris);font-weight:600;margin:0 0 16px}
.copie5{counter-reset:q;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:12px;margin:0 0 34px;padding:0;list-style:none}
.copie5 li{counter-increment:q;background:#fff;border:1px solid var(--ligne);border-radius:16px;padding:15px 16px;font-size:15px;color:var(--ink2)}.copie5 li b{display:block;color:var(--ink);font-size:16px}.copie5 li::before{content:counter(q);display:grid;place-items:center;width:28px;height:28px;border-radius:9px;background:var(--c);color:#fff;font-weight:900;margin-bottom:8px}
@media(max-width:760px){.et1{grid-template-columns:48px minmax(0,1fr);gap:12px;padding:16px}.et1 .l{width:46px;height:46px;font-size:19px}.et1 .bs{grid-column:1/-1}.et1 .bs a{flex:1}}
</style>'''
QUOI = {'0': 'Conversions, isoler une lettre, pentes, projections.', 'a': 'Isoler, écrire la loi, remonter au moteur, choisir.', 'b': 'Inertie, énergie cinétique, vérins.', 'c': 'Contraintes, torsion, flexion, rigidité.', 'd': 'Codeur, roulement sans glissement, boucle.', 'e': 'Montage, ajustements, procédés, cotation GPS.'}
SEM = [('1', 'Boîte à outils', 'Bases, cours et TP. À refaire dès qu’une conversion te bloque.'), ('2 et 3', 'Partie A', 'La plus rentable : elle sert dans toutes les autres.'), ('4', 'Partie B', 'Puis la vraie partie B de 2026.'), ('5', 'Partie C', 'La moins réussie en 2026 : c’est là que tu prends de l’avance.'), ('6', 'Partie D', 'Puis la vraie partie D de 2026.'), ('7', 'Partie E', 'Apprends par cœur la phrase de lecture GPS.'), ('8', 'Sujet 2026 complet', 'En 5 h, sur papier, sans aide.'), ('9', 'Sujet blanc de 4 h', 'Nouveau support. Puis refais les TP des questions ratées.'), ('10', 'Révisions légères', 'Un exercice « comme au concours » par partie, et la méthode de copie.')]

def page_hub(ecrit, page, META, BASES, base, KS, COUL, cours, tp, S26, SBL, FOR, NF, HUB, nom, svg, note, n26):
    et = ''
    for k in KS:
        M = META[k]; t = f' · {str(TAUX[k]).replace(".", ",")} % de réussite en 2026' if k in TAUX else ''
        et += f'''<article class="et1" style="--k:{COUL[k][0]}" data-k="{k}" data-n="{M['n']*3}"><div class="l">{k.upper()}</div><div><h3>{M['titre']}</h3><p>{QUOI[k]}</p><small>{len(BASES[k]['n'])} notions de base · {len(M['lecons'])} leçons · {M['n']} exercices{t}</small><div class="jg"><i></i></div><small class="st"></small></div><div class="bs"><a class="btn p" href="{base(k)}">1. Bases</a><a class="btn s" href="{cours(k)}">2. Cours</a><a class="btn s" href="{tp(k)}">3. TP</a>{f'<a class="btn s" href="{S26}#partie-{k}">4. Sujet</a>' if k != '0' else ''}</div></article>'''
    corps = CSS + f'''
<article class="et1" style="--k:#db2777;margin:0 0 30px"><div class="l">f</div><div><h3>Les formules par cœur</h3><p>Tous les jours, dix minutes : révisions espacées, chanson, jeu, et « quelle formule choisir ? ».</p><small>{NF} formules, une astuce de mémoire pour chacune</small></div><div class="bs"><a class="btn p" href="{FOR}">Séance du jour</a></div></article>
<h2 class="h2z">Avance dans cet ordre</h2><p class="p2z">Pour chaque partie : les bases, le cours, le TP, puis la vraie partie du sujet 2026. Les bases partent de zéro : ne les saute pas.</p>
<div class="chemin">{et}
<article class="et1" style="--k:#4f46e5" data-s="c3:sujet26"><div class="l">26</div><div><h3>Le sujet 2026 en entier</h3><p>{n26} questions en 5 h, à rédiger sur papier.</p><small class="st">Barème à cocher, corrigé et copie modèle.</small></div><div class="bs"><a class="btn p" href="{S26}">Commencer</a></div></article>
<article class="et1" style="--k:#4f46e5" data-s="c3:blanc"><div class="l">4 h</div><div><h3>Un sujet blanc inédit</h3><p>Nouveau support, durée de 2027, une partie au choix.</p><small class="st">À garder pour la fin.</small></div><div class="bs"><a class="btn p" href="{SBL}">Commencer</a></div></article></div>
<h2 class="h2z">L’épreuve écrite</h2><p class="p2z">La session 2026 est passée, et l’épreuve change pour la suivante.</p>
<div class="go"><div class="b"><h3>Session 2026</h3><dl><dt>Durée</dt><dd>5 h</dd><dt>Coefficient</dt><dd>4</dd><dt>Support</dt><dd>scie d’une ligne de pultrusion</dd><dt>Dernier admissible</dt><dd>5,01 (public) · 7,13 (privé)</dd></dl></div>
<div class="b new"><h3>À partir de la session 2027</h3><dl><dt>Durée</dt><dd>4 h</dd><dt>Coefficient</dt><dd>5</dd><dt>Contenu</dt><dd>étude de la modélisation d’un produit</dd><dt>Forme</dt><dd>parties obligatoires et parties au choix</dd><dt>Éliminatoire</dt><dd>5 ou moins</dd></dl></div>
<div class="b"><h3>À vérifier toi-même</h3><p style="font-size:15px;color:var(--ink2);margin:0">Écrits annoncés les 9 et 10 mars 2027 et inscriptions closes fin novembre 2026, d’après un site non officiel. Confirme sur <a href="https://www.devenirenseignant.gouv.fr/les-epreuves-du-troisieme-concours-du-capet-et-du-troisieme-cafep-capet-section-sciences-835" target="_blank" rel="noopener">Devenir enseignant</a> et sur Cyclades. En établissement privé sous contrat, ton concours s’appelle le troisième CAFEP.</p></div></div>
<h2 class="h2z">Une réponse complète, en cinq lignes</h2><p class="p2z">La même structure à chaque question de calcul.</p>
<ol class="copie5"><li><b>J’isole</b>Quel solide, quel axe, quelles hypothèses.</li><li><b>Je cite</b>Le nom du théorème ou de la formule.</li><li><b>J’exprime</b>Avec les lettres, l’inconnue isolée.</li><li><b>Je calcule</b>Les nombres remplacés, puis le résultat et son unité.</li><li><b>Je conclus</b>Une phrase qui répond à l’exigence.</li></ol>
<h2 class="h2z">Un plan de dix semaines</h2><p class="p2z">Environ 6 heures par semaine, plus dix minutes de formules chaque jour. Décale selon tes copies à corriger.</p>
<div class="tabwrap"><table class="t"><tr><th>Semaine</th><th>Travail</th><th>Conseil</th></tr>{''.join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td></tr>' for a, b, c in SEM)}</table></div>
{note('astuce', 'une partie est acquise quand tous ses exercices ont trois étoiles. Une seule étoile veut dire : je sais suivre, pas encore refaire.')}
<div class="suite"><a class="btn s" href="01_cours_capet26_copie.html">Méthode de la copie</a><a class="btn s" href="01_cours_capet26_jury.html">Ce que dit le jury 2026</a><a class="btn s" href="00_hub_capet2026.html">Séquences détaillées 2026</a><a class="btn s" href="00_hub_capet2025.html">Sujet 2025</a></div>'''
    js = '''document.querySelectorAll('.et1[data-k]').forEach(a=>{const e=K.get('c3:tp-'+a.dataset.k,{}),n=+a.dataset.n,s=Object.values(e).reduce((x,y)=>x+y,0);a.querySelector('.jg i').style.width=100*s/n+'%';if(s)a.querySelector('.st').textContent=s+' / '+n+' étoiles';});
document.querySelectorAll('.et1[data-s]').forEach(a=>{const e=K.get(a.dataset.s,{});if(e.max)a.querySelector('.st').textContent='Meilleure note : '+String(e.max).replace('.',',')+' / 20';});'''
    ecrit(HUB, page('Réussir le CAPET 3e concours — parcours complet', COUL['s'], 'CAPET SII · ingénierie mécanique · 3e concours', 'Réussir le 3e concours, pas à pas', 'Tout reprendre depuis le début, s’entraîner avec de moins en moins d’aide, puis composer sur de vrais sujets.', corps, js, 'hub', ('Cours', 'TP à trois niveaux d’aide', 'Deux sujets corrigés')))
