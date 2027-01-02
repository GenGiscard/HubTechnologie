# Chansons « une idée à la fois » (Suno, compte de Mat). (id, titre, idée, à retenir, style, [version 1, version 2])
NM, GH, JZ = 'Nu metal', 'Glitch hop', 'Jazz'
STATIQUE = [
('bulle', 'La bulle', 'Isoler un objet et trouver les forces', 'Ce qui vient de dehors compte. Ce qui reste dedans, on l’oublie.', GH, ['1deb80d9-88b2-4e4d-8dde-657128c4371f', '0287798a-6fbf-4e06-aec8-d8242c332638']),
('porte', 'La porte', 'Le moment d’une force', 'Moment = force × bras de levier, en N·m.', JZ, ['456fc0f8-8d48-473b-937d-e0920b71c70a', 'c834d16a-db84-4453-85c3-cafaca3ca42f']),
('balancoire', 'La balançoire', 'L’équilibre des moments', 'Ce qui fait tourner à gauche = ce qui fait tourner à droite.', JZ, ['0844db79-2692-42f9-ad8e-ca6bffefa771', '4d7862d4-1706-4547-9873-e1b86e781d99']),
('forces', 'Deux forces, trois forces', 'Trouver une direction sans calcul', 'Deux forces : la même droite. Trois forces non parallèles : le même point, et un triangle fermé.', NM, ['d2dce18e-acf9-42b9-b7d1-6a5bf3955e75', '477bbd1e-3e4a-4b2e-986b-6b3584993b6e'])]
RDM = [
('tirer', 'Tirer, couper, plier, tordre', 'Reconnaître la sollicitation', 'Je regarde d’abord, je calcule ensuite.', GH, ['67e685b7-4403-4281-83b3-c6b0db65db0d', 'fd99c7cd-b38d-4537-98d4-cfdf78c14a84']),
('talon', 'Le talon aiguille', 'La contrainte', 'σ = F ÷ S, en N et en mm² : résultat en MPa.', JZ, ['6497d6ac-9f9f-4f29-bd13-2ece8971fb76', '409692f9-86f9-4a6d-a309-2b3feba5fa56']),
('tient', 'Ça tient ou ça casse ?', 'La limite et la sécurité', 'σ ≤ Re ÷ s. En cisaillement et en torsion : la moitié, 0,5 × Re ÷ s.', NM, ['aa90d37b-8cbd-4097-8bd3-d3014728cadf', 'b84ef312-03dd-4926-ab36-26c4e2d71a01']),
('regle', 'La règle', 'La flexion', 'Un côté s’étire, l’autre se comprime, le milieu se repose.', GH, ['32c78404-c298-409f-ae4c-91615f7a8f8b', '27c65bff-25a2-47ca-a21f-7e7b6553c173'])]
GPS = [
('questions', 'Les quatre questions', 'Lire un cadre de tolérance', 'Qui ? Par rapport à quoi ? Dans quelle zone ? L’élément réel reste dedans.', NM, ['c98c7019-a9c1-490c-a2d2-c4d4dbeba23b', 'a739ea17-1772-4e6a-8083-a92ab0b9cfcc']),
('fleche', 'Suis la flèche', 'Surface ou axe ?', 'Flèche alignée avec la cote : l’axe. Pas alignée : la surface.', GH, ['5a276db1-7928-48cd-bb30-96acd195a2ca', '300aa073-a536-4688-8179-ef246aff0086']),
('reference', 'Par rapport à quoi ?', 'La référence', 'La lettre A désigne le point de départ. L’ordre des lettres compte.', JZ, ['f478f3de-3de5-4440-b7fa-57ac5d516ced', '15915750-0518-4c2c-995f-998c816231cf']),
('familles', 'Forme, orientation, position', 'Les trois familles', 'La forme : sans référence. L’orientation et la position : avec une référence.', NM, ['b2bc0caf-0025-47c4-93a6-79d7b485c809', '4e6201df-a7a9-40c3-809a-8cc24a889046']),
('plans', 'Entre deux plans', 'La planéité', 'La surface réelle tient entre deux plans parallèles. Aucune référence.', NM, ['884239be-2b13-43d0-bd74-914038b979d9', 'dfc21565-75b1-4fe0-92de-30aa10ec0ab3']),
('tuyau', 'Le tuyau', 'La perpendicularité', 'Signe Ø : la zone est un cylindre. Sans Ø : deux plans.', GH, ['c9948b09-e047-4672-9782-5278f55c125b', 'b8a61c6c-6709-435e-a238-7068696b8b93']),
('cible', 'La cible', 'La localisation', 'On compare le décalage au rayon de la zone, pas à son diamètre.', NM, ['fa969591-bbd0-4795-b42f-3f9500636f6b', '0850c6f0-6c76-4e5c-96a8-23f6d69175cc'])]
MOUVEMENT = [
('caddie', 'Le caddie', 'Force, masse, accélération', 'F = M × a, quand la vitesse change en ligne droite.', NM, ['eb3b7167-1359-422a-a119-1445fb2863c7', '8be718fd-f9c4-48dd-aae5-53e9292dcdd8']),
('roue', 'La roue du vélo', 'Des tours par minute aux radians par seconde', 'ω = 2π × N ÷ 60. Contrôle : environ N ÷ 10.', GH, ['cc714db4-8b37-429f-8440-ccd6fdf814f6', '6b36f409-eefd-46d2-b40a-25fe0d311343'])]
COUL = {NM: '#b91c1c', GH: '#7c3aed', JZ: '#b45309'}
def cartes(L):
    return '<div class="sons">' + ''.join(f'<article class="son" id="son-{i}" style="--g:{COUL[s]}"><small>{s}</small><h3>{t}</h3><p class="id">{d}</p><p class="ret">{r}</p><div class="ec"><a class="v1" href="https://suno.com/song/{v[0]}" target="_blank" rel="noopener">Écouter</a><a href="https://suno.com/song/{v[1]}" target="_blank" rel="noopener">Autre version</a></div></article>' for i, t, d, r, s, v in L) + '</div>'
CSS = '''.sons{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(290px,100%),1fr));gap:14px;margin:0 0 30px}.son{display:flex;flex-direction:column;background:#fff;border:1px solid #e2e8f0;border-top:6px solid var(--g);border-radius:18px;padding:16px 18px;box-shadow:0 12px 28px -18px rgba(15,23,42,.35)}.son small{color:var(--g);font-weight:800}.son h3{font-size:20px;font-weight:850;margin:2px 0 0;color:#0f172a}.son p{margin:4px 0 0!important;line-height:1.5}.son .id{color:#475569;font-weight:650}.son .ret{background:#f8fafc;border-radius:12px;padding:10px 13px;margin:12px 0 0!important;color:#0f172a;font-weight:650;flex:1}.son .ec{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.son .ec a{display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border-radius:12px;font-weight:800;text-decoration:none;border:2px solid var(--g);color:var(--g);background:#fff}.son .ec .v1{background:var(--g);color:#fff}'''
