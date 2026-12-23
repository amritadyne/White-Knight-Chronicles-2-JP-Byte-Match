import sys,re,collections; sys.path.insert(0,'tools'); from beam import *; import beam
P._worker_init(); beam._W.update(P._W)
C=collections.Counter(); ex={}; nl=[]
for l in open('/tmp/claude-0/s/551377546439/scratchpad/c6'):
    if ' 6ac7a4' not in l or '= ->' in l: continue
    a=int(l.split(':')[0],16)
    vs=beam._lifted(a)[1]
    if not vs: nl.append('%x'%a); continue
    d,c,k=vs[0][1:4]
    for x in c.split('\n')[1:]:
        y=re.sub(r'g_[0-9a-f]{8}_\d+','G',x.strip()); 
        m=re.match(r'FIELD\((\w+\*?), &l, (\d+)\) = (.*);$',y)
        if m:
            o=int(m[2]); y='H%d %s = %s'%(o,m[1],m[3]) if o<16 else 'E%d %s = %s'%((o-16)%32,m[1],m[3])
        y=re.sub(r'\((\d+)\)$','(N)',y); C[y]+=1; ex.setdefault(y,'%x'%a)
print('no lift',nl)
for y,n in C.most_common(75): print(n,ex[y],y[:120])
