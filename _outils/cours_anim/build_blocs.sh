# reconstruit les cours « bloc » refaits à partir des originaux (dans /tmp/orig)
cd /home/claude/hubtechnologie
while IFS=: read n a b sl hd; do cp /tmp/orig/$n.html 01_cours_$n.html; case $sl in cm-*) true;; *) false;; esac && python3 /home/claude/arcade/cm_patch.py 01_cours_$n.html >/dev/null; python3 /home/claude/arcade/build_bloc.py 01_cours_$n.html "#$a" "#$b" $sl $hd; done <<'L'
binaire:4f46e5:3730a3:le-binaire-le-langage-des-machines-4e:hidpi
chasse_eau:b45309:92400e:cm-chasse-eau:hidpi
thermostat:b45309:92400e:cm-thermostat:hidpi
epingle_linge:b45309:92400e:cm-epingle-linge:hidpi
fermeture_eclair:b45309:92400e:cm-fermeture-eclair:hidpi
domespace:b45309:92400e:cm-domespace:hidpi
differentiel:b45309:92400e:cm-differentiel:hidpi
arcade_5e:be123c:9f1239:programmer-un-jeu-video-5e:no
arcade_4e:be123c:9f1239:variables-conditions-et-boucles-4e:no
cao_4e:0369a1:075985:la-cao-lire-modeliser-calculer-4e:no
cao_3e:0369a1:075985:la-cao-simuler-et-assembler-3e:no
calcul_litteral:0d9488:115e59:calcul-litteral-m:no
L
