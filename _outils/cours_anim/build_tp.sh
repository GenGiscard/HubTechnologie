# reconstruit les TP « missions » refaits à partir des originaux (dans /tmp/orig_tp)
cd /home/claude/hubtechnologie
while IFS=: read f a b sl; do cp /tmp/orig_tp/$f $f; python3 /home/claude/arcade/theme_tp.py $f "#$a" "#$b" $sl >/dev/null; done < /home/claude/arcade/liste_tp.txt
