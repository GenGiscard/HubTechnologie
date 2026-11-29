# reconstruit les pages de séquence modernisées à partir des originaux (dans /tmp/orig_hub)
cd /home/claude/hubtechnologie
while IFS=: read f a b c; do [ -f /tmp/orig_hub/$f ] || continue
  if grep -q 'header class="seq"' /tmp/orig_hub/$f; then cp /tmp/orig_hub/$f $f; else python3 /home/claude/arcade/hub_standard.py /tmp/orig_hub/$f $f >/dev/null; fi
  python3 /home/claude/arcade/theme_hub.py $f $a "$b" "$c" >/dev/null || echo "ECHEC $f"
done < /home/claude/arcade/liste_hub.txt
