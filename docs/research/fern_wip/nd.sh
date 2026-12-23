# nd.sh FILE flags: lines around nop differences
f=$1; shift; python3 tools/try.py $f -d "$@" | awk '{l[NR]=$0} /nop/ {split($0,a,"|"); x=(a[1]~/nop/); y=(a[2]~/nop/); if (x!=y) for(i=NR-2;i<=NR+1;i++) p[i]=1} END {for(i=1;i<=NR;i++) if(p[i]) print i": "substr(l[i],1,110)}'
