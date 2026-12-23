# nm.sh ADDR...: best state, code lines and only the differing asm lines (one of context)
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
python3 tools/beam.py --show build/beam/m/all.txt "$@" 2>/dev/null | python3 -c "
import sys,re
L=sys.stdin.read().split('\n'); asm=[bool(re.match(r'  [ *] .{32}\|',l)) for l in L]
for i,l in enumerate(L):
    if not asm[i]:
        if not l.startswith('struct') and not l.startswith('extern') and l.strip(): print(l[:170])
    elif l[2]=='*' or any(0<=j<len(L) and asm[j] and L[j][2]=='*' for j in (i-1,i+1)): print(re.sub(' +',' ',l[2:36])+' |'+l[37:80])
"
