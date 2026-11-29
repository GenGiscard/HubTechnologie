# reconstruit les 8 cours 4e refaits à partir des originaux (dans /tmp/orig)
cd /home/claude/hubtechnologie
while IFS=: read n a b sl sc; do cp /tmp/orig/$n.html 01_cours_$n.html; python3 /home/claude/arcade/build_c4.py 01_cours_$n.html "#$a" "#$b" $sl /home/claude/arcade/anim_${sc}_scenes.js; done <<'L'
aero:0369a1:075985:aeronautique-4e:aero
ascenseur:7c3aed:5b21b6:lascenseur-4e:ascenseur
auto:dc2626:991b1b:automobile-securite-routiere-4e:auto
dessin:1d4ed8:1e3a8a:dessin-technique-representation-4e:dessin
domotique:0d9488:115e59:la-domotique-4e:domotique
impression3d:c2410c:9a3412:modelisation-impression-3d-4e:impression3d
reseaux:4f46e5:3730a3:les-reseaux-informatiques-4e:reseaux
smartphone:7c3aed:5b21b6:le-smartphone-decortique-4e:smartphone
L
