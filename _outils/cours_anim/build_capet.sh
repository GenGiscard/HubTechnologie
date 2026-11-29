# reconstruit les cours CAPET + serrure + roue de tramway (originaux dans /tmp/orig)
cd /home/claude/hubtechnologie
for n in capet_axe capet_cinematique capet_cotation capet_dynamique capet_energetique capet_frottement capet_gps capet_hydraulique capet_liaisons capet_materiaux capet_rdm capet_roulements capet_statique capet_trains; do cp /tmp/orig/$n.html 01_cours_$n.html; python3 /home/claude/arcade/build_bloc.py 01_cours_$n.html "#1e40af" "#1e3a8a" sujets-type-cafep-capet-sii-si hidpi; done
cp /tmp/orig/serrure.html 01_cours_serrure.html; python3 /home/claude/arcade/build_bloc.py 01_cours_serrure.html "#b45309" "#92400e" cm-serrure hidpi
cp /tmp/orig/roue_tramway.html 01_cours_roue_tramway.html; python3 /home/claude/arcade/build_bloc.py 01_cours_roue_tramway.html "#b45309" "#92400e" la-roue-de-tramway-cm hidpi
cp /tmp/orig/lecture_plan.html 01_cours_lecture_plan.html; python3 /home/claude/arcade/build_bloc.py 01_cours_lecture_plan.html "#1d4ed8" "#1e3a8a" lire-un-plan-d-ensemble-si hidpi
