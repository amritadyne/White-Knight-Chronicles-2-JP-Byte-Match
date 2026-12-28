cd $S/dmp/$1; for p in vrp dom1 ch; do F=$(ls | grep "\.$p$"); [ -n "$F" ] && { echo "== $p"; grep -n -B4 -A3 ">> 1;" $F | cut -c1-110 | head -9; }; done
