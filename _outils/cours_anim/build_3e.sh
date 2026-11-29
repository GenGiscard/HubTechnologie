# reconstruit les 9 cours 3e refaits à partir des originaux (dans /tmp/orig)
cd /home/claude/hubtechnologie
while IFS=: read n a b sl sc; do cp /tmp/orig/$n.html 01_cours_$n.html; python3 /home/claude/arcade/build_c4.py 01_cours_$n.html "#$a" "#$b" $sl /home/claude/arcade/anim_${sc}_scenes.js; done <<'L'
cycle_vie:15803d:166534:eco-conception-cycle-de-vie-3e:cyclevie
energie:ca8a04:854d0e:le-reseau-electrique-intelligent-3e:energie
espace:4338ca:3730a3:espace-satellites-3e:espace
ia:7c3aed:5b21b6:intelligence-artificielle-donnees-3e:ia
internet:0369a1:075985:internet-cybersecurite-3e:internet
objets_connectes:0891b2:155e75:les-objets-connectes-3e:objco
robotique:0f766e:115e59:la-robotique-3e:robotique
sante:e11d48:9f1239:sante-technologie-3e:sante
simulation:0369a1:075985:modelisation-simulation-3e:simulation
L
