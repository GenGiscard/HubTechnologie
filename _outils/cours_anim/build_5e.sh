# reconstruit les 8 cours 5e refaits à partir des originaux (dans /tmp/orig)
cd /home/claude/hubtechnologie
while IFS=: read n a b sl sc; do cp /tmp/orig/$n.html 01_cours_$n.html; python3 /home/claude/arcade/build_c4.py 01_cours_$n.html "#$a" "#$b" $sl /home/claude/arcade/anim_${sc}_scenes.js; done <<'L'
besoin:0e7490:155e75:le-besoin-le-cahier-des-charges-5e:besoin
design:be185d:9d174d:design-ergonomie-5e:design
eau:0369a1:075985:leau-dans-la-ville-5e:eau
environnement_num:4f46e5:3730a3:l-environnement-numerique-5e:envnum
evolution:b45309:92400e:l-evolution-des-objets-techniques-5e:evolution
meteo:0284c7:075985:meteo-instruments-de-mesure-5e:meteo
transports:15803d:166534:transports-mobilite-5e:transports
velo:0e7490:155e75:le-velo-objet-technique-5e:velo
L
