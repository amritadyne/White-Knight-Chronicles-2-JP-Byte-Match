import re,collections
rd=lambda p:{int(m[1],16):float(m[2]) for m in re.finditer(r'^([0-9a-f]{8}) +([\d.]+)%',open(p,errors='replace').read(),re.M)}
B=rd('build/check_unpruned.log'); A=rd('build/check_unpruned_o2.log')
N=[l.split() for l in open('/tmp/claude-0/s/551377546439/scratchpad/nopf.txt')]
C=collections.Counter(); T=[]
for a,n in N:
    x=int(a,16); s=B.get(x); C['none' if s is None else int(s//10)*10]+=1
    if s: T.append((s,A.get(x,0),a,n))
print(C); T.sort(reverse=True); print('\n'.join('%s %5.1f %5.1f %s'%(a,s,o,n) for s,o,a,n in T[:45]))
