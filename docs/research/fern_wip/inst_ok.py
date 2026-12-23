import os,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; L='/home/user/land/'
n=0
for f in sorted(os.listdir(S+'ok')):
    if len(f)!=12: continue
    a=f[:8]; t=open(S+'ok/'+f).read(); out=L+f'src/game/script_{a}.cpp'
    kind='// Script command: looks objects of g_resources up by the hash of their name.\n' if 'script_value* v' in t.split(f'fn_{a}(')[-1][:200] or 0x4e0000<int(a,16)<0x520000 else '// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).\n'
    if not a.startswith(('004','005')): out=L+f'src/game/cache_{a}.cpp'
    i=t.index('#include "wkc2.h"'); t=kind+t[i:]
    if not os.path.exists(out) or open(out).read()!=t: open(out,'w',newline='\n').write(t); n+=1; print(out[len(L):],end=' ')
s=L+'config/symbols.txt'; t=open(s).read()
if '__dynamic_cast' not in t: open(s,'a').write('00bc3e60 .__dynamic_cast\n')
print(n)
