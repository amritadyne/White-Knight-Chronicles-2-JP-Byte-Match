import sys,re,struct,collections,pickle; sys.argv=['x','0']; exec(open('/tmp/claude-0/s/551377546439/scratchpad/g2.py').read().split("R=sorted")[0])
R=[v for v in G.values() if len(v)>1 and 500<=F[v[0]]<=2400]
R.sort(key=lambda v:-len(v)*F[v[0]])
sym={int(l.split()[0],16):l.split()[1] for l in []}
def info(a):
    w=struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])); C=set(); toc=0; fl=0; v=0
    for i,x in enumerate(w):
        if x>>26==18 and x&1:
            d=x&0x3fffffc; d-=(d&0x2000000)<<1; C.add(a+4*i+d)
        if (x>>16)&31==2 and x>>26 in (32,48): toc+=1
        if x>>26 in (48,49,50,51,52,53,59,63): fl+=1
        if x>>26==4: v+=1
    return len(C),sum(c in m for c in C),toc,fl,v
print(len(R),sum(len(v)*F[v[0]] for v in R))
for v in R[:70]: print(len(v),F[v[0]],'%08x'%v[0],'callees %d matched %d toc %d float %d vec %d'%info(v[0]))
