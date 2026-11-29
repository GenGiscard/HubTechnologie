# reconstruit les évaluations refaites à partir des originaux (dans /tmp/orig_ev)
cd /home/claude/hubtechnologie
while IFS=: read f a b sl; do cp /tmp/orig_ev/$f $f; python3 /home/claude/arcade/theme_eval.py $f "#$a" "#$b" $sl >/dev/null; done < /home/claude/arcade/liste_eval.txt
