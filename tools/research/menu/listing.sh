bash tools/research/menu/disasm.sh "$@" | cut -c1-60 | grep -v '^$' | sed 's/  */ /g;s/ bytes.*frame/ f/;s/clrlwi/zxw/'
