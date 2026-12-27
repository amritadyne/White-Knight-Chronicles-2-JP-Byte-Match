# undone copy pairs
awk '{print $2,$3,$1}' $S/copies.txt | sort -u | while read a b n; do for x in $a $b; do [ -f $S/hkok/$x.cpp ] && echo -n; done; ga=$(grep -c "^$a" $S/m_land10.txt); gb=$(grep -c "^$b" $S/m_land10.txt); [ -f $S/hkok/$a.cpp ] && ga=1; [ -f $S/hkok/$b.cpp ] && gb=1; [ "$ga$gb" != 11 ] && echo "$n $a:$ga $b:$gb"; done
